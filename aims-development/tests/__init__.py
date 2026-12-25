"""Tests of aica-ai-ms.

Puts scripts/ and setup/scripts/ on the module search path, so that the tests can import the
AIMS scripts (e.g. `frontmatter`, `reports`) and the setup scripts directly. setup/ no longer
exists after the setup.
"""

import sys
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent.parent
for scripts_dir in (str(REPO_DIR / "setup" / "scripts"), str(REPO_DIR / "scripts")):
    if scripts_dir not in sys.path:
        sys.path.insert(0, scripts_dir)
