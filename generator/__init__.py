"""aica-ai-ms generator: creates an AI management system (AIMS) repository."""

import sys
from pathlib import Path

__version__ = "0.1.0"

# The AIMS scripts in aims-template/scripts/ (e.g. the front matter reader `frontmatter`) are
# the single implementation used by the generated AIMS and by the generator. The directory
# name aims-template is not a valid package name, so its scripts directory is put on the
# module search path; afterwards `import frontmatter` works (doc/architecture.md, topic 5).
AIMS_SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "aims-template" / "scripts"
if str(AIMS_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(AIMS_SCRIPTS_DIR))
