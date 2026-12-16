"""QA measure M4 (QA-13): Python code imports only the standard library.

See doc/qameasures.md and doc/architecture.md, topic 5.
"""

import ast
import sys
import tempfile
import unittest
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent
CHECKED_DIRS = ["generator", "aims-template", "tests"]
TEMPLATE_DIR = REPO_DIR / "aims-template"
# The AIMS scripts (e.g. frontmatter, reports) may be imported everywhere. The generator
# package may not be imported in aims-template/, because the generated AIMS does not contain it.
AIMS_SCRIPTS = {path.stem for path in (TEMPLATE_DIR / "scripts").glob("*.py")}
OWN_PACKAGES = {"generator"} | AIMS_SCRIPTS


def allowed_modules(path: Path) -> set[str]:
    """Return the non-standard top-level modules that PATH may import."""
    if path.resolve().is_relative_to(TEMPLATE_DIR):
        return AIMS_SCRIPTS
    return OWN_PACKAGES


def non_stdlib_imports(path: Path, own: set[str] = OWN_PACKAGES) -> list[str]:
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
        self.assertTrue(files)
        for path in files:
            with self.subTest(file=str(path.relative_to(REPO_DIR))):
                self.assertEqual(non_stdlib_imports(path, allowed_modules(path)), [])

    def test_reports_a_non_standard_import(self):
        source = (
            "import os\n"
            "import yaml\n"
            "from requests.adapters import HTTPAdapter\n"
            "from . import sibling\n"
            "from generator import frontmatter\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "example.py"
            path.write_text(source, encoding="utf-8")
            self.assertEqual(non_stdlib_imports(path), ["requests.adapters", "yaml"])

    def test_reports_an_import_of_the_generator_in_the_aims_template(self):
        source = "import frontmatter\nfrom generator import __version__\n"
        with tempfile.TemporaryDirectory(dir=TEMPLATE_DIR / "scripts") as tmp:
            path = Path(tmp) / "example.py"
            path.write_text(source, encoding="utf-8")
            self.assertEqual(non_stdlib_imports(path, allowed_modules(path)), ["generator"])


if __name__ == "__main__":
    unittest.main()
