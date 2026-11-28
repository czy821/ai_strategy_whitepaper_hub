# AI时代大国竞合与个体跃迁：中美韩前沿产业、KAIST顶级深造与南科大自动化成长战略白皮书 (2026–2035)

> **2026.11 KAIST 顶级研究生项目深度解析专版** | 南方科技大学 (SUSTech) 自动化与智能制造学院战略智库引擎

本仓库包含《AI时代大国竞合与个体跃迁：中美韩前沿产业、顶级深造与南科大自动化成长战略白皮书 (2026–2035)》的全部持久化战略记忆、2026 定量基准数据集、9 张纯矢量 SVG 图表生成器、A4 零溢出排版引擎以及最终编译的 16 页高清 PDF 白皮书。

---

## 📂 仓库目录结构 (Repository Structure)

```text
.
├── AI前沿产业调研与南科大自动化成长战略白皮书_2026.pdf   # 最新编译的 16 页零溢出 A4 战略白皮书 PDF
├── README.md                                          # 项目说明与 GitHub 快速使用指南
├── STRATEGIC_MEMORY_AND_UPDATE_SOP.md                 # 核心战略记忆框架、16页版面架构与增量更新 SOP
├── data_baseline_2026.json                            # 2026 HBM4E/CXL、具身智能、薪酬及 KAIST 研究生项目结构化数据库
├── scripts/
│   ├── build_pdf.py                                   # 16页 HTML 组装器、Chromium 页面溢出审计器与 PDF 编译器
│   ├── charts.py                                      # 9 张高对比度纯矢量 SVG 图表生成引擎
│   ├── styles.py                                      # Obsidian Titanium & Forge Amber + KAIST Blue A4 样式表
│   ├── whitepaper_2026_kaist.html                     # 编译生成的独立 HTML 源文件
│   └── preview_pages/                                 # 16 页高清 PNG 页面渲染预览图 (page_01.png ~ page_16.png)
└── skill/
    └── sustech-ai-strategy-pdf-updater/
        └── SKILL.md                                   # 供 AI Coding Agent 跨年度秒级增量更新的 Skill 定义文件
```

---

## 🌟 本次更新核心亮点：KAIST 与三大产业深度绑定的顶级研究生项目 (Pages 07–11 & 13–15)

1. **赛道 I —— AI 半导体、HBM4E/HBF 与 CXL 内存池化 (`Graduate School of AI Semiconductor` & `School of EE`)**
   - **TERA Lab (`Prof. Joungho Kim` 金正浩教授 — “HBM之父”)**：主导 HBM1–HBM4E 硅通孔 (TSV) 信号/电源完整性，2026.02 全球首发 **3D HBF (High-Bandwidth Flash)** 路线图，大量招收强化学习自动芯片供电网络优化方向研究生。
   - **CAMEL Lab (`Prof. Myoungsoo Jung` 郑明秀讲座教授 — 2026 韩国科学技术人奖得主 / ISCA 名人堂 / `Panmnesia` 创始人)**：研发全球首款双位数纳秒延迟 **CXL 3.2/4.0 控制器 IP 与端口路由交换芯片**，2026.09 与 Meta 联名发表《Nature Reviews EE》机柜级单芯片化数据中心架构。
   - **PIM Semiconductor Center (`Prof. Hoi-Jun Yoo` 柳会俊院长)** & **CASYS Lab (`Prof. Jongse Park` 朴钟世副教授)**：存算一体低功耗机器人 VLA 芯片与 `LLMServingSim 2.0` (ISPASS 2026 最佳论文 / IISWC 2026 与 SK Hynix 双冠)。

2. **赛道 II —— Physical AI、足式与人形高动态控制 (`Dept. of Mechanical Engineering` & `Interdisciplinary Robotics Program`)**
   - **RaiLab (`Prof. Jemin Hwangbo` 黄宝济民副教授)**：自研超高速刚体接触物理引擎 **`RaiSim`**；其四足机器人 **`RAIBO2`** 完成全球首次 **42.195km 全程马拉松**，于 **2026年9月登上《Nature》正刊**。
   - **DRCD Lab (`Prof. Hae-Won Park` 朴海元副教授)**：接触隐式模型预测控制 (**Contact-Implicit MPC**)、开源嵌入式实时稀疏二次规划求解器 **`qpSWIFT`**、四足 `Hound` 及 **3.25 m/s 新一代高动态电驱人形机器人**。
   - **USR Group (`Prof. David Hyunchul Shim` 沈炫彻教授)**：全球首款能读懂自然语言飞行手册的飞行员人形机器人 **`PIBOT`**。
   - **Hubo Lab / 5D AI-RI & Rainbow Robotics (三星控股)**：全球顶尖 VLA 实验室标配双臂移动底座 **`RB-Y1`**；以及 **2026.11 新签“清华-KAIST 机械与机器人双硕士学位项目”**。

3. **赛道 III —— Agentic AI 多智能体、4D 世界模型与主权大模型 (`Kim Jaechul Graduate School of AI` & `School of Computing`)**
   - **NVIDIA-KAIST Joint Agentic AI Research Lab (2026.07 建立)**：总规模 **3 亿美元**（前5年每年最高 5000 万美元算力与经费），由前 NVIDIA 核心研究员 **`Prof. Hyunwoo Kim` (金贤宇教授)** 领衔，提供 NVIDIA 实习与全职直通车。
   - **CVLAB (`Prof. Seungryong Kim` 金承龙副教授)** & **MLILab (`Prof. Jinwoo Shin` 申珍雨讲席教授)**：3D/4D 动态视觉、物理世界基础模型与扩散变换器表征对齐 (`REPA`)。

4. **四大全额奖学金矩阵与 94% 国际生覆盖率**
   - 全面拆解 **KAIST International Graduate Scholarship**、**KAIST Global Presidential Scholarship (GPS)**、**KAIST CoE PhD Fellowship (250万韩元/月)** 与 **GKS-G 韩国政府奖学金** 的学费豁免、月度免税现金流及提前陶瓷 (Pre-Contact) 必胜模板。

---

## 🛠️ 本地重新编译与零溢出审计 (Build & Audit)

环境依赖：Python 3.10+ 及 `playwright` (`pip install playwright && playwright install chromium`)，系统需安装中文字体 (`fonts-noto-cjk`)。

```bash
python3 scripts/build_pdf.py
```

脚本将自动输出 `=== PAGE OVERFLOW AUDIT ===` 表格，确保全部 16 页均为 `scroll=1123 / client=1123 -> OK`，并同步更新 PDF 与 `scripts/preview_pages/page_01.png` ~ `page_16.png`。
