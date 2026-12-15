"""Offline checks for team skill packaging, gates and Smart-specific contracts."""
import contextlib
import io
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/team-skills"
SKILLS = PLUGIN / "skills"
FRONT = "smart-frontend-standards"
BACK = "smart-backend-standards"
EXPLICIT = {"init-smart-plugin"}
NAMES = EXPLICIT | {FRONT, BACK, "smart-token-login", "smart-customer-customization",
                    "smart-platform", "prompt-optimizer",
                    "smart-project-management"}


def run(*cmd, **options):
    return subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL, **options)


class TeamSkills(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(dir=ROOT)
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)

    def check_links(self, skill):
        for path in [skill / "SKILL.md", *skill.glob("references/*.md")]:
            text = path.read_text()
            self.assertNotIn("smart-project-workflow", text)
            for dependency in re.findall(r"\$([a-z]+(?:-[a-z]+)+)", text):
                self.assertIn(dependency, NAMES, path)
            for link in re.findall(r"(?:references|scripts|assets)/[\w./-]+\.(?:md|py|sh)\b", text):
                target = (skill / link).resolve()
                self.assertIn(skill, target.parents)
                self.assertTrue(target.is_file(), (path, link))

    def test_distribution(self):
        subprocess.run([sys.executable, ROOT / "scripts/sync-standards.py"], check=True)
        subprocess.run([sys.executable, ROOT / "scripts/sync-manifests.py", "--check"], check=True)
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        entry, = market["plugins"]
        self.assertEqual(market["name"], "skill-manager")
        self.assertEqual(entry["name"], "team-skills")
        self.assertEqual(ROOT / entry["source"], PLUGIN)
        canonical = json.loads((PLUGIN / "plugin.json").read_text())
        self.assertIn("interface", canonical["extensions"]["com.openai"])
        self.assertNotIn("skills", canonical)
        for file in [PLUGIN / ".claude-plugin/plugin.json", ROOT / "package.json"]:
            data = json.loads(file.read_text())
            for key in ("name", "version", "description", "author"):
                self.assertEqual(data[key], canonical[key], file)
                self.assertEqual(entry[key], canonical[key])
        self.assertEqual({p.parent.name for p in SKILLS.glob("*/SKILL.md")}, NAMES)
        self.assertEqual({p.name for p in SKILLS.iterdir() if p.is_dir()},
                         NAMES | {"smart-info", "smart-cicd"})
        for name in NAMES:
            standalone = shutil.copytree(SKILLS / name, self.tmp / name, symlinks=True)
            self.check_links(standalone)
        self.assertTrue((self.tmp / "init-smart-plugin/assets/templates/smart-mixed-plugin").is_dir())
        broken = self.tmp / FRONT
        (broken / "references/frontend-table-list.md").unlink()
        with self.assertRaises(AssertionError):
            self.check_links(broken)

    def test_manifest_sync(self):
        plugin = self.tmp / "plugins/team-skills"
        (plugin / "skills").mkdir(parents=True)
        shutil.copy(PLUGIN / "plugin.json", plugin)
        cmd = [sys.executable, ROOT / "scripts/sync-manifests.py", "--repo-root", self.tmp]
        self.assertEqual(run(*cmd).returncode, 0)
        package = self.tmp / "package.json"
        package.write_text("{}")
        self.assertNotEqual(run(*cmd, "--check").returncode, 0)
        self.assertEqual(package.read_text(), "{}")
        self.assertEqual(run(*cmd).returncode, 0)
        self.assertEqual(run(*cmd, "--check").returncode, 0)

    def test_trigger_boundaries(self):
        for name in NAMES:
            agent = (SKILLS / name / "agents/openai.yaml").read_text()
            self.assertIn("$" + name, agent)
            self.assertEqual("allow_implicit_invocation: false" in agent, name in EXPLICIT)
            header = (SKILLS / name / "SKILL.md").read_text().split("---")[1]
            self.assertEqual("disable-model-invocation: true" in header, name in EXPLICIT)
            if name in EXPLICIT:
                self.assertIn("仅显式调用 $" + name, (SKILLS / name / "SKILL.md").read_text())
        for name, required, broad in [
            ("prompt-optimizer", "仅优化提示词", "refine requirements"),
            ("smart-platform", "smart-cicd MCP", "smart plugins, repositories"),
            ("smart-token-login", "非生产联调", "绕过验证码")]:
            desc = (SKILLS / name / "SKILL.md").read_text().splitlines()[2]
            self.assertIn(required, desc)
            self.assertNotIn(broad, desc)

    def test_rules(self):
        checks = {
            BACK: ["AutowiredType.Type.MAIN", "TimeManager", "Model.update()", "api_path"],
            BACK + "/references/backend-plugin-resource-configuration.md":
                ["POST:/api/meeting/meeting/page", "禁止绑定", "parent_code", "data_type"],
            FRONT: ["qiankun", "AntdConfig", "useEffectEvent"],
            FRONT + "/references/frontend-table-list.md":
                ["current 转 pageNum", "pageSize", "total ?? totalRow", "避免额外 reload"],
            FRONT + "/references/frontend-h5-development.md":
                ["syncSettings()", "--adm-color-primary", "web/h5/"],
            "smart-customer-customization": ["显式调用", "确认预览", "停用恢复"],
            "smart-customer-customization/references/boundary-and-contract.md":
                ["拒绝外部直连", "才改目标 H5 path", "停用注销"],
            "smart-project-management": ["hotfix/", "FFPP", "新基座＋旧插件", "develop"],
            "smart-platform": ["build_preview", "deploy_preview", "用户确认", "confirmToken"],
        }
        for name, required in checks.items():
            path = SKILLS / name
            text = (path if path.is_file() else path / "SKILL.md").read_text()
            for term in required:
                self.assertIn(term, text, name)

    def test_legacy_assets(self):
        cicd = SKILLS / "smart-cicd/scripts"
        for name in ["download-smart-master-packages", "deploy-smart-package", "package-smart-project"]:
            path = cicd / (name + ".py")
            compile(path.read_text(), str(path), "exec")
        self.assertIn("deploy-smart-package.py", (cicd / "download-smart-master-packages.py").read_text())
        config = self.tmp / "smart-meeting-mixed/frontend/public/config.json"
        config.parent.mkdir(parents=True)
        for app, expected in [("meeting", 0), ("wrong", 1)]:
            config.write_text(json.dumps({"app": app, "appName": "会议管理"}))
            result = run(sys.executable, SKILLS / "smart-info/scripts/check-project-map.py",
                         "--workspace", self.tmp)
            self.assertEqual(result.returncode, expected)

    @unittest.skipUnless(shutil.which("npm"), "npm is required to check the OpenCode archive")
    def test_opencode_package(self):
        result = run("npm", "pack", "--dry-run", "--json", "--ignore-scripts", "--offline", cwd=ROOT)
        self.assertEqual(result.returncode, 0, result.stderr)
        packed = {f["path"] for f in json.loads(result.stdout)[0]["files"]}
        self.assertFalse(any("/.gradle/" in f or "/__pycache__/" in f for f in packed))
        required = run("git", "ls-files", "plugins/team-skills/skills", cwd=ROOT)
        self.assertEqual(required.returncode, 0, required.stderr)
        self.assertFalse((set(required.stdout.splitlines()) | {"index.js", "package.json"}) - packed)

    def test_scaffold(self):
        skill = shutil.copytree(SKILLS / "init-smart-plugin", self.tmp / "skill")
        template = skill / "assets/templates/smart-mixed-plugin"
        for name in [".gradle", "node_modules", "dist", "build", ".git", "__pycache__"]:
            cache = template / "frontend" / name / "nested"
            cache.mkdir(parents=True, exist_ok=True)
            (cache / "sentinel").touch()
        (template / "link").symlink_to(template)
        (template / "backend/gradlew").chmod(0o644)
        cmd = [sys.executable, skill / "scripts/init-smart-plugin.py", "--plugin-name", "sample-app",
               "--display-name", "示例", "--base-version", "5.1.1005", "--output-dir", self.tmp]
        out = self.tmp / "smart-sample-app-mixed"
        self.assertEqual(run(*cmd, "--dry-run").returncode, 0)
        self.assertNotEqual(run(*cmd).returncode, 0)
        self.assertFalse(out.exists())
        self.assertNotEqual(run(*cmd, "--output-dir", template, "--yes").returncode, 0)
        self.assertEqual(run(*cmd, "--yes").returncode, 0)
        self.assertNotEqual(run(*cmd, "--yes").returncode, 0)
        self.assertFalse(list(out.rglob("sentinel")))
        self.assertFalse((out / "link").is_symlink())
        for file in ["frontend/pnpm-lock.yaml", "frontend/src/h5.tsx", "frontend/index.html",
                     "backend/gradle/wrapper/gradle-wrapper.jar"]:
            self.assertTrue((out / file).is_file(), file)
        for name in [".gitignore", "frontend/.gitignore", "frontend/.npmrc"]:
            self.assertEqual((out / name).read_bytes(), (template / (name + ".template")).read_bytes())
            self.assertFalse((out / (name + ".template")).exists())
        self.assertTrue(os.access(out / "backend/gradlew", os.X_OK))
        gradle = (out / "backend/build.gradle").read_text()
        self.assertNotRegex(gradle, r"['\"](?:-u|--user)['\"]")
        self.assertIn("SMART_UPLOAD_NETRC", gradle)
        self.assertIn("into 'web'", gradle)
        self.assertIn('id "sample-app"', gradle)
        self.assertIn("5.1.1005", (out / "backend/gradle/libs.versions.toml").read_text())

    def test_login_no_network(self):
        script = SKILLS / "smart-token-login/scripts/get_smart_token.py"
        module = runpy.run_path(str(script))
        secret = "fixture/only+encoded"
        for valid in [True, False]:
            payload = {"code": 0, "data": {"token": secret, "violations": {"valid": valid}}}
            for frontend in [[], ["--frontend-url", "http://example.invalid"]]:
                output = io.StringIO()
                with patch.dict(os.environ, {"SMART_PASSWORD": "dummy"}), \
                        patch.dict(module["main"].__globals__, {"post_json": lambda *a: payload}), \
                        contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
                    code = module["main"](["--backend-url", "http://example.invalid", "--username",
                                           "fixture", "--json", *frontend])
                self.assertEqual(code, int(not valid))
                self.assertNotIn("fixture/only", output.getvalue())
                self.assertNotIn("fixture%2Fonly", output.getvalue())
            curl = self.tmp / "curl"
            curl.write_text("#!/bin/sh\ncat >/dev/null\nprintf %s \"$MOCK_RESPONSE\"\n")
            curl.chmod(0o755)
            for name in [FRONT, BACK]:
                result = run(SKILLS / name / "scripts/get-smart-core-token.sh", "http://example.invalid",
                             env={"PATH": str(self.tmp) + ":" + os.environ["PATH"],
                                  "SMART_CORE_PASSWORD": "dummy", "MOCK_RESPONSE": json.dumps(payload)})
                self.assertEqual(result.returncode, int(not valid))
                self.assertEqual(result.stdout.strip(), secret if valid else "")
                self.assertNotIn(secret, result.stderr)


if __name__ == "__main__":
    unittest.main()
