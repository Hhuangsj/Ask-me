"""Exercise independent installs and the entry's complete package, using Python 3.9+."""
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MODES = set("""
in-your-own-words sharpen reframe how why architect arena swarm interrogate
correct reflect automate-me no-prose show-me-your-work
""".split())


def install(folder, *names):
    return subprocess.run(
        [sys.executable, str(ROOT / "install.py"), str(folder), *names],
        capture_output=True,
    )


def read(path):
    return path.read_text(encoding="utf-8")


class Packages(unittest.TestCase):
    def setUp(self):
        demo = tempfile.TemporaryDirectory()
        self.addCleanup(demo.cleanup)
        self.root = Path(demo.name)

    def test_entry_alone(self):
        result = install(self.root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(list(self.root.iterdir()), [self.root / "ask-me"])
        entry = self.root / "ask-me"
        routes = re.findall(r"\[([\w-]+)\]\(([^)]+)\)", read(entry / "SKILL.md"))
        self.assertEqual(len(routes), len(MODES))
        self.assertEqual({name for name, _ in routes}, MODES)
        for name, path in routes:
            self.assertEqual(path, f"references/{name}.md")
            standalone = read(ROOT / "skills" / name / "SKILL.md")
            self.assertEqual(read(entry / path).strip(), standalone.split("---\n", 2)[2].strip())
        ui = read(entry / "agents" / "openai.yaml")
        self.assertIn('display_name: "$Ask-me"', ui)
        self.assertIn("$ask-me ", ui)

    def test_individual_and_full_install(self):
        for name in sorted(MODES):
            dest = self.root / name
            result = install(dest, name)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(list(dest.iterdir()), [dest / name])
            self.assertTrue((dest / name / "SKILL.md").is_file())
        dest = self.root / "full"
        result = install(dest, "all")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual({p.name for p in dest.iterdir()}, MODES | {"ask-me"})
        for folder in dest.iterdir():
            skill = read(folder / "SKILL.md")
            self.assertEqual(skill.splitlines()[1], f"name: {folder.name}")
            self.assertRegex(folder.name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
            self.assertTrue(skill.split("---\n", 2)[2].strip())

    def test_conflict_and_bad_name(self):
        old = self.root / "how" / "SKILL.md"
        old.parent.mkdir()
        old.write_bytes(b"existing")
        for args in [("all",), ("ask-me", "../outside"), ("Ask-me",)]:
            self.assertNotEqual(install(self.root, *args).returncode, 0)
            self.assertEqual(old.read_bytes(), b"existing")
            self.assertEqual(list(self.root.iterdir()), [old.parent])
        self.assertEqual(install(self.root).returncode, 0)
        self.assertEqual(old.read_bytes(), b"existing")


if __name__ == "__main__":
    unittest.main()
