"""QA measure M4 (QA-13): Python code imports only the standard library.

See aims-development/doc/qameasures.md and aims-development/doc/architecture.md, topic 5.
"""

import ast
import sys
import tempfile
import unittest
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent.parent
# setup/scripts/ exists only until the end of the setup.
CHECKED_DIRS = ["scripts", "setup/scripts", "aims-development/scripts", "aims-development/tests"]
# The scripts (e.g. frontmatter, reports, init_aims) and the helpers of the tests may be imported
# everywhere.
OWN_MODULES = {path.stem for d in CHECKED_DIRS[:3] for path in (REPO_DIR / d).glob("*.py")} | {
    "tests"
}


def non_stdlib_imports(path: Path, own: set[str] = OWN_MODULES) -> list[str]:
    """Return the top-level modules imported by PATH that are neither stdlib nor in OWN."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    modules = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            modules.extend(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            modules.append(node.module)
    allowed = sys.stdlib_module_names | own
    return sorted({m for m in modules if m.split(".")[0] not in allowed})


def python_files() -> list[Path]:
    return sorted(f for d in CHECKED_DIRS for f in (REPO_DIR / d).rglob("*.py"))


class StdlibOnlyTest(unittest.TestCase):
    def test_project_imports_only_the_standard_library(self):
        files = python_files()
        self.assertIn(REPO_DIR / "aims-development" / "scripts" / "check_diagrams.py", files)
        if (REPO_DIR / "setup").is_dir():
            self.assertIn(REPO_DIR / "setup" / "scripts" / "init_aims.py", files)
        for path in files:
            with self.subTest(file=str(path.relative_to(REPO_DIR))):
                self.assertEqual(non_stdlib_imports(path), [])

    def test_reports_a_non_standard_import(self):
        source = (
            "import os\n"
            "import yaml\n"
            "import frontmatter\n"
            "from requests.adapters import HTTPAdapter\n"
            "from . import sibling\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "example.py"
            path.write_text(source, encoding="utf-8")
            self.assertEqual(non_stdlib_imports(path), ["requests.adapters", "yaml"])


if __name__ == "__main__":
    unittest.main()
