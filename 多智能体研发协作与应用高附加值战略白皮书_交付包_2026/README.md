# 多智能体研发、协作与应用高附加值岗位及南科大自动化系统发展路径白皮书（2026–2035）— 交付包

本目录为独立自包含交付包，聚焦 **多智能体（Multi-Agent）研发、协作与应用高附加值岗位全景** 与 **南方科技大学自动化与智能制造学院（AIM）本科生未来系统发展路径**，包含最终 16 页 A4 出版级 PDF、实证量化基线 JSON、10 张纯矢量 SVG 图表源码、HTML/PDF 零溢出构建管线及逐页 150 DPI PNG 预览图。

## 目录结构

- `多智能体研发协作与应用高附加值岗位及南科大自动化系统发展路径白皮书_2026.pdf`：最终交付成稿（16 页 A4，严格零溢出，已通过 DOM 高度审计与逐页视觉质检）。
- `data_multi_agent_2026.json`：2026.11 实证量化基线（多智能体市场规模与企业规模化渗透率、中美韩欧六维战略评分、三大高附加值岗位族薪酬与企业锚点、薪酬结构与 PPP 指数、全球 12 大 Multi-Agent 实验室 5 维评分、2026–2035 五大高壁垒蓝海 TAM）。
- `scripts/`：完整可复现构建脚本与样式表：
  - `build_multi_agent_pdf.py`：16 页 HTML 组装器 + Headless Chrome DOM 溢出审计与 PDF 导出 + PyMuPDF 150 DPI PNG 预览渲染。
  - `multi_agent_charts.py`：10 张纯矢量 SVG 战略与工程架构图生成器。
  - `styles.py`：A4 零溢出排版 CSS 设计系统（Obsidian Titanium & Forge Amber）。
  - `report_multi_agent.html`：编译生成的中间 HTML 源码。
- `preview_pages/`：第 1–16 页 150 DPI 渲染预览图（`page_01.png` – `page_16.png`）。

## 如何增量更新与重编译

在本目录根路径下执行：

```bash
python scripts/build_multi_agent_pdf.py
```

脚本将自动审计所有 16 页的 DOM 高度（要求 `scrollHeight - clientHeight <= 1px`），重新生成 PDF 并刷新 `preview_pages/` 预览图。如需仅导出 PDF 跳过 PNG 渲染，可加 `--no-preview`。
