# -*- coding: utf-8 -*-
"""
CSS Design System for the 2026-2035 AI4DESE & SUSTech Automation Strategy Whitepaper.
Aesthetic: "Obsidian Titanium & Forge Amber" — Strict A4 pagination (210mm x 297mm).
"""

from pathlib import Path
import sys

ROOT_STYLES = Path(__file__).resolve().parents[2] / "scripts" / "styles.py"
if ROOT_STYLES.exists():
    CSS = ROOT_STYLES.read_text(encoding="utf-8").split('CSS = """', 1)[1].rsplit('"""', 1)[0]
else:
    raise FileNotFoundError(f"Missing calibrated styles.py at {ROOT_STYLES}")
