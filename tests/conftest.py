"""Tests for zhihu-fetch-skill.

Puts ``scripts/`` and ``tests/`` on sys.path so tests import ``zhihu_fetch.*``
the same way the CLI does, and ``live_profile`` from ``tests/``. Stub Playwright
when it is not installed so import-time sys.exit is skipped.
Live tests use the default workspace under the skill root: ``zhihu-fetch-workspace/``.
"""

import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
TESTS = ROOT / "tests"
for path in (SCRIPTS, TESTS):
    text = str(path)
    if text not in sys.path:
        sys.path.insert(0, text)

try:
    import playwright
except ImportError:
    playwright = types.ModuleType("playwright")
    async_api = types.ModuleType("playwright.async_api")
    async_api.async_playwright = None
    sys.modules["playwright"] = playwright
    sys.modules["playwright.async_api"] = async_api
