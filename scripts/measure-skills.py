"""Measure actual UTF-8 bytes; only token counts and read routes are estimates."""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
BASE = "8d61803"
SKILLS = Path("plugins/team-skills/skills")
F = "smart-frontend-standards"
B = "smart-backend-standards"
C = "smart-customer-customization"
# Compare the same retained directories on both sides, including legacy assets.
SCOPE = {p.name for p in (ROOT / SKILLS).iterdir() if p.is_dir() and not p.name.startswith(".")}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def measure(old):
    names = (git("ls-tree", "-r", "--name-only", BASE, str(SKILLS)).decode().splitlines()
             if old else [str(p.relative_to(ROOT)) for p in (ROOT / SKILLS).rglob("*.md")])
    metadata = bodies = refs = 0
    sizes = {}
    for name in names:
        path = Path(name).relative_to(SKILLS)
        if path.parts[0] not in SCOPE:
            continue
        if not (path.match("*/references/*.md") or path.match("*/SKILL.md")):
            continue
        data = git("show", f"{BASE}:{name}") if old else (ROOT / name).read_bytes()
        if path.name == "SKILL.md":
            header, body = data.split(b"\n---\n", 1)
            metadata += len(header) + 5
            bodies += len(body)
            sizes[path.parts[0]] = len(body)
        else:
            refs += len(data)
            sizes[path.parts[0], path.stem] = len(data)

    def route(skill, *topics):
        return sizes[skill] + sum(sizes[skill, topic] for topic in topics)

    common = ["architecture-boundary", "coding-style", "review-checklist"] if old else []
    front = route(F, "frontend-table-list", *common)
    back = route(B, "backend-api-response", "backend-data-access", *common)
    full = front + back + route(C, "boundary-and-contract", "verification-matrix")
    full += sizes[B, "integration-build-packaging"]
    if old:
        full += sizes[F, "integration-build-packaging"]
    return metadata, bodies, refs, metadata+bodies+refs, front, back, full


if __name__ == "__main__":
    labels = "元数据 正文 参考资料 全文 前端列表 后端分页 客户全栈".split()
    before = measure(True)
    assert before == (3356, 35327, 171545, 210228, 21652, 38563, 92319)
    for label, a, b in zip(labels, before, measure(False)):
        print(f"| {label} | {a} | {b} | {a/3:.0f} → {b/3:.0f} | {1-b/a:.1%} |")
