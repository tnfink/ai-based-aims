"""Tests of aica-ai-ms.

Puts scripts/, setup/scripts/ and aims-development/scripts/ on the module search path, so that the
tests can import the AIMS scripts (e.g. `frontmatter`, `reports`), the setup scripts and the
development scripts directly. setup/ no longer exists after the setup.
"""

import sys
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent.parent
for name in ("aims-development/scripts", "setup/scripts", "scripts"):
    scripts_dir = str(REPO_DIR / name)
    if scripts_dir not in sys.path:
        sys.path.insert(0, scripts_dir)
