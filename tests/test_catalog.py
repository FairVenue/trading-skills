"""Check the published catalog and run the test suites included with each skill."""

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


class Catalog(unittest.TestCase):
    def test_readme(self):
        names = sorted(p.parent.name for p in SKILLS.glob("*/SKILL.md"))
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(f"**{len(names)} skills ", readme)
        for name in names:
            with self.subTest(skill=name):
                self.assertIn(f"](https://github.com/FairVenue/{name})", readme)
                self.assertIn(f"](skills/{name}/SKILL.md)", readme)


def load_tests(loader, tests, pattern):
    for path in sorted(SKILLS.glob("*/tests/test_example.py")):
        name = path.parents[1].name.replace("-", "_")
        spec = importlib.util.spec_from_file_location(f"test_{name}", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        tests.addTests(loader.loadTestsFromModule(module))
    return tests
