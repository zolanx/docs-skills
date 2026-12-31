import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

BASE = Path(__file__).resolve().parents[1]


class DocumentTools(unittest.TestCase):
    def setUp(self):
        workspace = TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.project = Path(workspace.name) / "中文 项目"
        self.project.mkdir()

    def cli(self, name, *args, code=0):
        result = subprocess.run(
            [sys.executable, "-X", "utf8", BASE / "skills/docs-manager/scripts" / name, self.project, *args],
            capture_output=True, encoding="utf8"
        )
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout

    def test_completed_project_passes_audit(self):
        self.cli("init.py")
        for page in self.project.rglob("*.md"):
            body = page.read_text(encoding="utf8")
            page.write_text(body.replace("待填写", "测试内容"), encoding="utf8")
        self.cli("audit.py")

    def test_standard_layout(self):
        self.cli("init.py")
        templates = BASE / "skills/docs-manager/templates/project"
        expected = {path.relative_to(templates) for path in templates.rglob("*.md")}
        self.assertEqual(len(expected), 14)
        self.assertNotIn(Path("docs/governance.md"), expected)
        self.assertEqual({path.relative_to(self.project) for path in self.project.rglob("*") if path.is_file()}, expected)
        index = self.project / "docs/adr/README.md"
        links = (self.project / "docs/README.md").read_text(encoding="utf8")
        self.assertEqual(links.count("(adr/README.md)"), 1)
        self.assertEqual(list(index.parent.iterdir()), [index])
        index.rename(index.with_suffix(".bak"))
        self.assertIn(f"缺少 {index.relative_to(self.project)}", self.cli("audit.py", code=1))

    def test_matt_layout(self):
        agents = self.project / "docs/agents"
        agents.mkdir(parents=True)
        tracker = agents / "issue-tracker.md"
        tracker.write_text("GitHub Issues", encoding="utf8")
        (agents / "domain.md").write_text("Use docs/adr/", encoding="utf8")
        (self.project / "CLAUDE.md").write_text("[Docs](docs/README.md)", encoding="utf8")
        (self.project / "GLOSSARY-MAP.md").write_text("# Map", encoding="utf8")
        self.cli("init.py")
        self.cli("init.py")
        self.assertEqual(tracker.read_text(encoding="utf8"), "GitHub Issues")
        for name in ("AGENTS.md", "docs/decisions"):
            self.assertFalse((self.project / name).exists())
        index = (self.project / "docs/README.md").read_text(encoding="utf8")
        for target in ("../CLAUDE.md", "../GLOSSARY.md", "adr/README.md"):
            self.assertIn(f"({target})", index)
        report = self.cli("audit.py", code=1)
        self.assertNotIn("缺少", report)
        self.assertNotIn("断链", report)
        self.assertNotIn("索引不可达", report)

    def test_adr_overview_registration(self):
        adr = self.project / "docs/adr"
        adr.mkdir(parents=True)
        record = adr / "0001-storage.md"
        record.write_text("# 存储", encoding="utf8")
        self.cli("init.py")
        overview = adr / "README.md"
        body = overview.read_text(encoding="utf8")
        self.assertIn("架构决策总览", body)
        self.assertNotIn("暂无生效", body)
        self.assertIn("总览未登记", self.cli("audit.py", code=1))
        overview.write_text(body + "[存储](0001-storage.md)\n", encoding="utf8")
        self.cli("init.py")
        self.assertNotIn("总览未登记", self.cli("audit.py", code=1))

    def test_preview(self):
        self.cli("init.py", "--dry-run")
        self.assertFalse(list(self.project.iterdir()))

    def test_preserve_and_retry(self):
        agents = self.project / "AGENTS.md"
        agents.write_bytes(b"original")
        self.cli("init.py")
        self.cli("init.py")
        self.assertEqual(agents.read_bytes(), b"original")
        self.assertTrue((self.project / "docs/operations/runbook.md").exists())
        report = self.cli("audit.py", code=1)
        self.assertIn("AGENTS.md", report)
        self.assertIn("内容待补全", report)

    def test_links_and_navigation(self):
        self.cli("init.py")
        page = self.project / "docs/Bad_Name.md"
        page.write_text("[丢失](missing.md)\n~~~\n[示例](ignore.md)\n~~~", encoding="utf8")
        report = self.cli("audit.py", code=1)
        for token in ("missing.md", "命名", "索引不可达"):
            self.assertIn(token, report)
        self.assertNotIn("ignore.md", report)

    def test_empty_project_audit(self):
        report = self.cli("audit.py", code=1)
        for name in ("CHANGELOG.md", "testing.md", "runbook.md", "GLOSSARY.md"):
            self.assertIn(name, report)
        self.assertNotIn("governance.md", report)

    def test_ignore_legacy_config(self):
        config = self.project / ".docs-standard.json"
        config.write_bytes(b"legacy")
        self.cli("init.py")
        self.assertNotIn("缺少", self.cli("audit.py", code=1))
        self.assertEqual(config.read_bytes(), b"legacy")


if __name__ == "__main__":
    unittest.main()
