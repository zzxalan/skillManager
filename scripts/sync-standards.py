"""Keep standalone distributions self-contained. Backend is the editable source."""
import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "plugins/team-skills/skills"
SHARED = ("references/coding-style.md", "references/integration-build-packaging.md",
          "scripts/get-smart-core-token.sh")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Refresh frontend copies")
    args = parser.parse_args()
    for name in SHARED:
        source = ROOT / "smart-backend-standards" / name
        target = ROOT / "smart-frontend-standards" / name
        if args.write:
            shutil.copy(source, target)
        if target.is_symlink() or target.read_bytes() != source.read_bytes():
            raise SystemExit(f"分发副本不一致，请运行 scripts/sync-standards.py --write 同步 {name}")


if __name__ == "__main__":
    main()
