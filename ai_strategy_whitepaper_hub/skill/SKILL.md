---
name: sustech-ai-strategy-pdf-updater
description: Fast incremental updater and persistent strategic memory for the 16-page multi-chart PDF whitepaper "AI时代大国竞合与个体跃迁：中美韩前沿产业、顶级深造与南科大自动化成长战略白皮书 (2026–2035)". Use this skill whenever the user wants to update, revise, expand, or regenerate the US-China-Korea AI industry/salary/university/SUSTech Automation roadmap PDF report in future years.
---

# SUSTech AI Strategy Whitepaper — Fast Incremental Update Skill

This skill preserves the complete strategic reasoning framework, 2026 baseline datasets, 9 custom vector SVG chart generators, and the zero-overflow 16-page A4 Playwright PDF build pipeline so future updates (even 1–5 years later) execute in minutes without redundant research or layout debugging.

## 1. Persistent Asset Locations

All persistent files live in `/home/antigravity/ai_strategy_whitepaper_hub/` (or the user's local archive):

- **Strategic Memory & Analytical Framework**: `STRATEGIC_MEMORY_AND_UPDATE_SOP.md`
- **Structured 2026 Quantitative Baseline**: `data_baseline_2026.json`
- **9 Vector SVG Chart Generators**: `scripts/charts.py`
- **Calibrated A4 Executive CSS (`Obsidian Titanium & Forge Amber`)**: `scripts/styles.py`
- **16-Page HTML Assembler, Overflow Auditor & PDF Compiler**: `scripts/build_pdf.py`
- **Output PDF Path**: `AI前沿产业调研与南科大自动化成长战略白皮书_2026.pdf`

## 2. Fast Multi-Year Update Workflow (Zero-Waste Protocol)

1. **Load Existing Memory First**: Read `STRATEGIC_MEMORY_AND_UPDATE_SOP.md` and `data_baseline_2026.json`.
2. **Run Targeted Delta Searches Only**: Query only changed metrics (HBM share, Physical AI/World Models, LLM/Agent protocols, Levels.fyi / SK Hynix salaries, SUSTech/US/KR program updates).
3. **Update Data, Charts, and Narrative**: Update JSON, `charts.py`, and `build_pdf.py` (use HTML Unicode/tags like `π<sub>0</sub>`, never raw `$...$` LaTeX in HTML).
4. **Compile & Verify Zero Overflow**: Run `python3 scripts/build_pdf.py`, verify all 16 pages pass `scroll=1123 / client=1123 -> OK`, and inspect modified PNGs in `scripts/preview_pages/`.
