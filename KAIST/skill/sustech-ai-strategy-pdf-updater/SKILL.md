---
name: sustech-ai-strategy-pdf-updater
description: Fast incremental updater and persistent strategic memory for the 16-page multi-chart PDF whitepaper "AI时代大国竞合与个体跃迁：中美韩前沿产业、顶级深造与南科大自动化成长战略白皮书 (2026–2035)". Use this skill whenever the user wants to update, revise, expand, or regenerate the US-China-Korea AI industry/salary/university/SUSTech Automation roadmap PDF report in future years.
---
# SUSTech AI Strategy Whitepaper — Fast Incremental Update Skill

This skill preserves the complete strategic reasoning framework, 2026 baseline datasets, 9 custom vector SVG chart generators, and the zero-overflow 16-page A4 Playwright PDF build pipeline so future updates (even 1–5 years later) execute in minutes without redundant research or layout debugging.

## 1. Persistent Asset Locations

All persistent files live in `/home/antigravity/ai_strategy_whitepaper_hub/`:

- **Strategic Memory & Analytical Framework**: `/home/antigravity/ai_strategy_whitepaper_hub/STRATEGIC_MEMORY_AND_UPDATE_SOP.md`
- **Structured 2026 Quantitative Baseline**: `/home/antigravity/ai_strategy_whitepaper_hub/data_baseline_2026.json`
- **9 Vector SVG Chart Generators**: `/home/antigravity/ai_strategy_whitepaper_hub/scripts/charts.py`
- **Calibrated A4 Executive CSS (`Obsidian Titanium & Forge Amber`)**: `/home/antigravity/ai_strategy_whitepaper_hub/scripts/styles.py`
- **16-Page HTML Assembler, Overflow Auditor & PDF Compiler**: `/home/antigravity/ai_strategy_whitepaper_hub/scripts/build_pdf.py`
- **Output PDF Path**: `/home/antigravity/AI前沿产业调研与南科大自动化成长战略白皮书_2026.pdf`

## 2. Fast Multi-Year Update Workflow (Zero-Waste Protocol)

When the user asks to update the whitepaper (e.g., for 2027, 2028, or a new grade level):

1. **Load Existing Memory First (Do NOT start from scratch)**
   - View `/home/antigravity/ai_strategy_whitepaper_hub/STRATEGIC_MEMORY_AND_UPDATE_SOP.md` and `/home/antigravity/ai_strategy_whitepaper_hub/data_baseline_2026.json`.
2. **Run Targeted Delta Searches Only**
   - Query only the specific metrics that changed since the baseline:
     - HBM / AI memory market share (SK Hynix vs. Samsung vs. Micron vs. CXMT) and newest memory node (HBM4E/HBM5/CXL).
     - Physical AI / World Foundation Models / VLA flagship releases and humanoid mass-production leaders in US, China, and South Korea.
     - Frontier LLM & Multi-Agent protocol standards and Korean Sovereign AI tournament survivors.
     - Updated Levels.fyi / industry total compensation benchmarks across US, China, and South Korea (including SK Hynix/Samsung bonus pools).
3. **Update Data, Charts, and Narrative**
   - Update `data_baseline_2026.json` (or save a new dated snapshot) and modify the corresponding arrays in `/home/antigravity/ai_strategy_whitepaper_hub/scripts/charts.py`.
   - Edit `/home/antigravity/ai_strategy_whitepaper_hub/scripts/build_pdf.py`.
   - **Typography Rule**: Never put raw `$...$` LaTeX syntax inside the HTML template; always use clean HTML Unicode and tags (`π<sub>0</sub>`, `e(t) = r(t) − y(t)`).
4. **Compile & Verify Zero Overflow**
   - Run `python3 /home/antigravity/ai_strategy_whitepaper_hub/scripts/build_pdf.py`.
   - Check the printed `=== PAGE OVERFLOW AUDIT ===` table and ensure every page reports `scroll=1123 / client=1123 -> OK`.
   - Visually inspect modified page PNGs in `/home/antigravity/ai_strategy_whitepaper_hub/scripts/preview_pages/` using `view_file`.