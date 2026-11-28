# 南科大自动化大二成长规划（AI内存系统 vs 存算一体与AI记忆双路径交付包 · 2026–2035）

本交付包基于《AI内存系统领域产业、薪资、名校与自学全景白皮书（2026–2035）》与《存算一体与AI记忆架构高附加值产业战略白皮书（2026–2035）》深度定制，专为**南方科技大学自动化与智能制造学院（AIM）本科大二起步期同学**打造。

## 交付清单

1. **`南科大自动化大二成长规划_路径一_AI内存系统与推理存储全栈版_2026.pdf`**（10 页 A4，严格零溢出）
   - 聚焦 **HBM4/CXL 3.1 硬件底座 × 分布式 KV 内存软件栈**（`Ramulator 2.0` / `CXLMemSim` / `Triton` / `vLLM` / `LMCache` / `Mooncake` / `DeepSeek 3FS` / `io_uring`），涵盖 30 个月攻坚甘特图、AIM+CSE+EEE 铁三角选课、每周 15 小时作息表、四层技能树、公开课/4大圣经书/10篇论文、L1→L4 阶梯实战项目、美欧韩中 12 大名校矩阵及英文套磁模板、2026–2035 十年薪酬 PPP 轨迹，以及 P.10 双轨全景对比。
2. **`南科大自动化大二成长规划_路径二_存算一体与AI记忆架构双锚版_2026.pdf`**（10 页 A4，严格零溢出）
   - 聚焦 **全数字 DIMC/3D-DRAM 存算芯片架构与仿真 × Agent 认知记忆引擎**（`SystemVerilog` / `Verilator` / `Timeloop` / `NeuroSim` / `Ramulator 2.0` / `Mem0` / `Letta` / `Zep Graphiti` / `Google Titans TTT`），涵盖 30 个月攻坚甘特图、AIM+EEE/SME+CSE 跨系选课、T型四层能力树、L1→L4 零流片到认知闭环项目、全球 10 大 CIM/记忆实验室矩阵、十年蓝海卡位、控制论 PID 防烧毁工程学，以及 P.10 双轨全景对比。
3. **`scripts/`**：完整可复现源码与设计系统
   - `styles.py`：双主题（Obsidian Titanium & Forge Amber / Deep Space Navy & Cobalt Violet）A4 零溢出 CSS 设计系统。
   - `charts_memory.py`：纯矢量 SVG 图表生成器（30 个月甘特图、四层技能树、L1→L4 爬坡曲线、十年薪酬轨迹、六维雷达对比图）。
   - `pdf_compiler.py`：跨平台 Headless Chrome/Edge DOM 零溢出审计、PDF 导出与 150 DPI 预览渲染器。
   - `build_path_1_ai_memory.py` / `build_path_2_cim_memory.py`：两份 PDF 的独立构建脚本。
4. **`preview_pages_path1/` & `preview_pages_path2/`**：逐页 150 DPI PNG 质检预览图。

## 如何重新编译

在 `scripts/` 目录下执行：

```bash
python build_path_1_ai_memory.py
python build_path_2_cim_memory.py
```
