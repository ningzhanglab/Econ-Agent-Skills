"""check_all lists generated files left out of the last commit (2026-12-07: efcdf11 shipped
a generator change without the regenerated link/ pages, and CI's --check failed on main)."""
import importlib.util
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("check_all", ROOT / "tools" / "check_all.py")
ca = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ca)


def git(root: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)


class CheckAllTests(unittest.TestCase):
    def test_generated_paths_cover_link_pages_and_shared_copies_only(self):
        rel = {p.relative_to(ROOT).as_posix() for p in ca.generated_paths()}
        self.assertIn("link/route/check.md", rel)
        self.assertIn("skills/econ-learn/tasks/deliver-file.md", rel)
        self.assertIn("skills/econ-present/scripts/check_tex_bundle.py", rel)
        self.assertNotIn("README.md", rel)
        self.assertFalse(any(r.endswith("SKILL.md") and r.startswith("skills/") for r in rel))

    def test_uncommitted_reports_changed_and_new_files_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            git(root, "init", "-q")
            git(root, "config", "user.email", "test@example.invalid")
            git(root, "config", "user.name", "test")
            for name in ("kept.md", "changed.md"):
                (root / name).write_text("a\n")
            git(root, "add", ".")
            git(root, "commit", "-qm", "init")
            (root / "changed.md").write_text("b\n")
            (root / "new.md").write_text("c\n")
            paths = [root / n for n in ("kept.md", "changed.md", "new.md")]
            self.assertEqual(ca.uncommitted(paths, root), ["changed.md", "new.md"])


if __name__ == "__main__":
    unittest.main()
