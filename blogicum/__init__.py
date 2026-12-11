"""Support loading the Django project from the repository root."""

import sys
from pathlib import Path

project_dir = Path(__file__).resolve().parent
__path__.append(str(project_dir / 'blogicum'))

# Django imports the blog and pages apps as top-level modules.
if str(project_dir) not in sys.path:
    sys.path.insert(0, str(project_dir))
