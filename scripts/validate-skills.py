#!/usr/bin/env python3
"""Validate local Agent Skills and the repo-local plugin manifest."""

from __future__ import annotations

import argparse
import subprocess
import re
import sys
from pathlib import Path


NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


class Reporter:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warning(self, message: str) -> None:
        self.warnings.append(message)


def parse_frontmatter(path: Path, reporter: Reporter) -> dict[str, str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        reporter.error(f"{path}: SKILL.md 必须以 YAML frontmatter 开头")
        return {}

    try:
        end = lines.index("---", 1)
    except ValueError:
        reporter.error(f"{path}: YAML frontmatter 缺少结束分隔符 ---")
        return {}

    data: dict[str, str] = {}
    current_key: str | None = None
    for raw_line in lines[1:end]:
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue

        if raw_line.startswith((" ", "\t")):
            if current_key and current_key in data:
                data[current_key] = f"{data[current_key]} {raw_line.strip()}".strip()
            continue

        if ":" not in raw_line:
            reporter.error(f"{path}: frontmatter 行格式无效: {raw_line}")
            continue

        key, value = raw_line.split(":", 1)
        current_key = key.strip()
        data[current_key] = value.strip().strip("'\"")

    return data


def skill_dirs(skills_root: Path) -> list[Path]:
    if not skills_root.exists():
        return []
    return sorted(
        path
        for path in skills_root.iterdir()
        if path.is_dir() and not path.name.startswith(".")
    )


def validate_skill(skill_dir: Path, reporter: Reporter) -> None:
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        reporter.warning(f"{skill_dir}: 缺少 SKILL.md，已跳过")
        return

    data = parse_frontmatter(skill_md, reporter)
    name = data.get("name", "")
    description = data.get("description", "")

    if not name:
        reporter.error(f"{skill_md}: 缺少 name")
    elif not NAME_RE.match(name):
        reporter.error(f"{skill_md}: name 必须是小写字母、数字和连字符，且不能以连字符开头或结尾")
    elif len(name) > 64:
        reporter.error(f"{skill_md}: name 长度不能超过 64")
    elif name != skill_dir.name:
        reporter.error(f"{skill_md}: name `{name}` 必须和目录名 `{skill_dir.name}` 一致")

    if not description:
        reporter.error(f"{skill_md}: 缺少 description")
    elif len(description) > 1024:
        reporter.error(f"{skill_md}: description 长度不能超过 1024")
    elif len(description.split()) < 8 and len(re.findall(r"[\u4e00-\u9fff]", description)) < 16:
        reporter.warning(f"{skill_md}: description 过短，可能影响自动触发")

    line_count = len(skill_md.read_text(encoding="utf-8").splitlines())
    if line_count > 500:
        reporter.warning(f"{skill_md}: 超过 500 行，建议拆分到 references/")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Agent Skills in this repository.")
    parser.add_argument(
        "--repo-root",
        default=".",
        help="Repository root. Defaults to current directory.",
    )
    args = parser.parse_args()

    repo_root = Path(args.repo_root).resolve()
    reporter = Reporter()
    check = subprocess.run(
        [sys.executable, Path(__file__).with_name("sync-manifests.py"),
         "--repo-root", repo_root, "--check"],
        capture_output=True, text=True,
    )
    if check.returncode:
        reporter.error(check.stderr.strip())
    if not (repo_root / "index.js").is_file():
        reporter.error("缺少 OpenCode 入口 index.js")

    skills_roots = sorted((repo_root / "plugins").glob("*/skills"))
    checked = 0
    for skills_root in skills_roots:
        for skill_dir in skill_dirs(skills_root):
            # 兼容目录随包分发，但不注册成可触发技能。
            if (skills_root.parent.name == "team-skills"
                    and skill_dir.name in {"smart-info", "smart-cicd"}
                    and not (skill_dir / "SKILL.md").exists()):
                continue
            checked += (skill_dir / "SKILL.md").is_file()
            validate_skill(skill_dir, reporter)

    if not checked:
        reporter.error("没有找到可分发的技能")

    if reporter.warnings:
        print("Warnings:")
        for item in reporter.warnings:
            print(f"  - {item}")

    if reporter.errors:
        print("Errors:")
        for item in reporter.errors:
            print(f"  - {item}")
        return 1

    print(f"OK: plugin manifest 和 {checked} 个 skill 校验通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
