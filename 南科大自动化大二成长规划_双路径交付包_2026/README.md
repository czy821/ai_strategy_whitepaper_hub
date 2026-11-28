# 南科大自动化大二成长规划（双路径对比版）— 交付包（2026–2035）

本交付包基于《工业与特种物理AI闭环高附加值产业战略白皮书（2026–2035）》与《物理AI与世界模型领域产业、薪资、名校与自学全景白皮书（2026–2035）》深度定制，专为**南方科技大学自动化与智能制造学院（AIM）本科大二起步期同学**打造。

## 交付清单

1. **`南科大自动化大二成长规划_路径A_工业与特种物理AI闭环全栈版_2026.pdf`**（10 页 A4，零溢出排版）
   - 聚焦“1kHz 力控机电 × 视触觉 WAM × 端侧实时部署”，覆盖 30 个月攻坚甘特图、AIM 跨系选课与每周 15 小时作息表、L0→L3 工程技能树、L1→L4 阶梯实战项目、ETH RSL/CMU RI/KAIST 深造矩阵及深圳南山 15 km 具身走廊十年职业蓝图。
2. **`南科大自动化大二成长规划_路径B_物理AI与世界模型前沿算法版_2026.pdf`**（10 页 A4，零溢出排版）
   - 聚焦“控制动力学直觉 × 世界模型（JEPA/TD-MPC2/Cosmos）× GPU 可微仿真”，覆盖 30 个月科研跃迁甘特图、AIM+CSE 黄金课表与“1+1+1”周循环、名校神课/10 篇顶会论文/GitHub 分级靶场、L1→L4 顶会级阶梯项目、全球 12 大实验室深造决策树、英文套磁模板及 2026–2035 薪酬 PPP 与周期对冲策略。
3. **`scripts/`**：完整可复现源码与设计系统
   - `styles.py`：双主题（Obsidian Titanium & Forge Amber / Deep Space Navy & Cobalt Violet）A4 零溢出 CSS 设计系统。
   - `charts_common.py`：纯矢量 SVG 图表生成器（30 个月甘特图、四层技能树、L1→L4 项目爬坡曲线、十年薪酬轨迹、六维雷达对比图）。
   - `pdf_compiler.py`：Headless Chrome DOM 溢出审计与 PDF 导出器。
   - `build_path_a_pdf.py` / `build_path_b_pdf.py`：两份 PDF 的独立构建脚本。

## 如何重新编译

在 `scripts/` 目录下执行：

```bash
python3 build_path_a_pdf.py
python3 build_path_b_pdf.py
```
