# 存算一体与AI记忆架构高附加值产业战略白皮书（2026–2035）— 交付包

本目录为独立自包含交付包，包含最终 16 页 A4 出版级 PDF、量化基线数据、9 张纯矢量 SVG 图表源码、HTML/PDF 构建管线及逐页 PNG 视觉预览图。

## 目录结构

- `存算一体与AI记忆架构高附加值产业战略白皮书_2026.pdf`：最终交付成稿（16 页 A4，零溢出，已通过逐页视觉质检）。
- `data_cim_memory_2026.json`：2026.11 实证量化基线（HBM4 份额与定制 Base Die 溢价、6 大高附加值赛道 TAM/护城河、SRAM/3D-DRAM/ReRAM/MRAM 存算对比、CXL 3.1/Mooncake/3FS 指标、中美韩薪酬与全球十大实验室评分）。
- `scripts/`：完整可复现构建脚本与样式表：
  - `build_cim_memory_pdf.py`：16 页 HTML 组装器 + Headless Chrome DOM 溢出审计与 PDF 导出 + PyMuPDF PNG 预览渲染。
  - `cim_memory_charts.py`：9 张纯矢量 SVG 战略与工程架构图生成器。
  - `styles.py`：A4 零溢出排版 CSS 设计系统（Obsidian Titanium & Forge Amber）。
  - `report_cim_memory.html`：编译生成的中间 HTML 源码。
- `preview_pages/`：第 1–16 页 150 DPI 渲染预览图（`page_01.png` – `page_16.png`）。

## 如何增量更新与重编译

在本目录根路径下执行：

```bash
python scripts/build_cim_memory_pdf.py
```

脚本将自动审计所有 16 页的 DOM 高度（要求 `scrollHeight - clientHeight <= 1px`），重新生成 PDF 并刷新 `preview_pages/` 预览图。如需仅导出 PDF 跳过 PNG 渲染，可加 `--no-preview`。
