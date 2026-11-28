# AI内存系统领域全景战略白皮书（2026–2035）— 交付包

本目录为独立自包含交付包，聚焦 **AI内存系统领域（产业格局、薪酬实证、全球顶尖学校与实验室、硬核自学资源与实战路线）**，包含最终 16 页 A4 出版级 PDF、量化基线 JSON、9 张纯矢量 SVG 图表源码、HTML/PDF 编译管线及逐页 150 DPI PNG 预览图。

## 目录结构

- `AI内存系统领域产业薪资名校与自学全景白皮书_2026.pdf`：最终交付成稿（16 页 A4，严格零溢出，已通过 DOM 高度审计与逐页视觉质检）。
- `data_ai_memory_systems_2026.json`：2026.11 实证量化基线（HBM4 份额与代际溢价、5 大 AI 内存细分赛道 2035 TAM/CAGR、中美韩 3 大岗位族薪酬、Levels.fyi 企业锚点、全球 12 大内存系统实验室 5 维评分）。
- `scripts/`：完整可复现构建脚本与样式表：
  - `build_ai_memory_pdf.py`：16 页 HTML 组装器 + Headless Chrome DOM 溢出审计与 PDF 导出 + PyMuPDF 150 DPI PNG 预览渲染。
  - `ai_memory_charts.py`：9 张纯矢量 SVG 图表生成器（涵盖存储墙四级架构、HBM4/CXL 市场份额、KV 推理分离链路、2026–2035 技术演进图、中美韩薪资对照、薪酬结构与 PPP 指数、全球 12 大实验室热力图、4 层自学技能树、南科大 AIM 30 个月作战甘特图）。
  - `styles.py`：A4 零溢出排版 CSS 设计系统（Obsidian Titanium & Forge Amber）。
  - `report_ai_memory.html`：编译生成的中间 HTML 源码。
- `preview_pages/`：第 1–16 页 150 DPI 渲染预览图（`page_01.png` – `page_16.png`）。

## 如何增量更新与重编译

在本目录根路径下执行：

```bash
python scripts/build_ai_memory_pdf.py
```

脚本将自动审计所有 16 页的 DOM 高度（要求 `scrollHeight - clientHeight <= 1px`），重新生成 PDF 并刷新 `preview_pages/` 预览图。如需仅导出 PDF 跳过 PNG 渲染，可加 `--no-preview`。
