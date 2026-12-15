#!/usr/bin/env python3
"""Render distribution files from the portable team-skills manifest."""

import argparse
import json
from pathlib import Path

SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
SHARED = {"name", "version", "description", "author", "homepage", "repository", "license", "keywords"}


def manifests(root):
    plugin = Path("plugins/team-skills")
    source = plugin / "plugin.json"
    data = json.loads((root / source).read_text(encoding="utf-8"))
    extra = set(data) - SHARED - {"$schema", "extensions"}
    if data.get("$schema") != SCHEMA or extra:
        raise ValueError(f"{source}: 需要 Agent Plugins 1.0.0 格式，多余字段 {sorted(extra)}")
    if data.get("name") != plugin.name or not (root / plugin / "skills").is_dir():
        raise ValueError(f"{source}: 插件名称或技能目录不匹配")
    for key in ("version", "description"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f"{source}: 缺少 {key}")
    if not data.get("author", {}).get("name"):
        raise ValueError(f"{source}: 缺少 author.name")

    common = {k: data[k] for k in ("name", "version", "description", "author")}
    yield plugin / ".claude-plugin/plugin.json", {k: v for k, v in data.items() if k in SHARED}
    yield Path(".claude-plugin/marketplace.json"), {
        "name": "skill-manager",
        "description": data["description"],
        "owner": data["author"],
        "plugins": [{**common, "source": f"./{plugin.as_posix()}", "category": "productivity"}],
    }
    yield Path("package.json"), {
        **common,
        "private": True,
        "type": "module",
        "main": "./index.js",
        "files": [
            "index.js", f"{plugin.as_posix()}/skills",
            "!**/{.gradle,.idea,__pycache__,build,dist}/**",
            "!**/{.env,.env.local,application-dev.yml,*.pyc}",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    stale = []
    try:
        for path, data in manifests(args.repo_root):
            target = args.repo_root / path
            expected = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
            if target.is_file() and target.read_text(encoding="utf-8") == expected:
                continue
            if args.check:
                stale.append(str(path))
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(expected, encoding="utf-8")
                print(f"已生成 {path}")
    except (OSError, ValueError, AttributeError, TypeError) as exc:
        parser.error(str(exc))
    if stale:
        parser.error(f"{', '.join(stale)} 未同步，请执行 python3 scripts/sync-manifests.py")


if __name__ == "__main__":
    main()
