# AI前沿产业调研与南科大自动化成长战略白皮书 — 长期架构与思考备忘录（2026–2035）

> **设计目标**：本档案专为跨年度（1–5年周期）快速增量更新而建立。未来开启新会话或跨年迭代时，**无需重新做广撒网式背景调研，也无需重写排版与绘图底层代码**，仅需读取本文件与 `data_baseline_2026.json`，针对变化指标做增量检索即可在2分钟内重编译出零溢出的16页出版级PDF。

---

## 一、 核心文件拓扑与单一事实源（Single Source of Truth）

所有持久化构建资产统一保存在 `/home/antigravity/ai_strategy_whitepaper_hub/`：

1. **[`data_baseline_2026.json`](file:///home/antigravity/ai_strategy_whitepaper_hub/data_baseline_2026.json)**
   - 存储2026年11月基准期的全部量化指标：汇率假设（`1 USD ≈ 7.2 CNY ≈ 1,400 KRW`）、三国六维能力评分、HBM营收市场份额、中美韩三方向×三职级薪酬中位数、薪酬结构比例、税后PPP购买力指数、美韩12所名校五维评分、2026–2035五大蓝海TAM与拐点年份。
2. **[`scripts/charts.py`](file:///home/antigravity/ai_strategy_whitepaper_hub/scripts/charts.py)**
   - 9张纯矢量SVG战略图表生成器（无第三方外部图片依赖，字体绑定 `Noto Sans CJK SC` 与 `Noto Sans Mono CJK SC`）。
3. **[`scripts/styles.py`](file:///home/antigravity/ai_strategy_whitepaper_hub/scripts/styles.py)**
   - 经过严格校准的 A4（`210mm × 297mm`）CSS设计系统（`Obsidian Titanium #0B132B` + `Cobalt Steel #1D4ED8` + `Forge Amber #D95D24` + `Emerald Teal #0F766E`），字号（`8.6pt` 正文 / `7.55pt` 标准表 / `7.15pt` 紧凑表）与页边距已精确锁定，确保16页 `overflowPx == 0`。
4. **[`scripts/build_pdf.py`](file:///home/antigravity/ai_strategy_whitepaper_hub/scripts/build_pdf.py)**
   - 16页完整HTML组装器 + Playwright Headless Chrome 渲染管线 + 自动化DOM页面高度溢出审计器（`PAGE OVERFLOW AUDIT`） + 16页逐页PNG预览导出器。
5. **输出产物路径**：
   - 主交付PDF：[`/home/antigravity/AI前沿产业调研与南科大自动化成长战略白皮书_2026.pdf`](file:///home/antigravity/AI前沿产业调研与南科大自动化成长战略白皮书_2026.pdf)

---

## 二、 核心战略思考框架与立论锚点（Analytical Mental Models）

为了让数年后的更新保持一以贯之的“战略家+前沿技术大佬”锐度，保留以下5条核心方法论：

### 1. 中美韩“非对称三极竞合”模型（Chapter 01）
- **核心立论**：全球AI不是平面同质竞争，而是高度分化的三极卡位：
  - **美国（架构定义与闭源塔尖）**：赚取“标准税”（CUDA、NVLink/CXL、MCP/A2A协议）与高毛利企业级API/SaaS溢价。
  - **中国（开源权重霸主与物理硬件量产之王）**：在先进制程与HBM受限下，以**“系统软件破内存墙（MLA/3FS/Mooncake）+ 超节点（华为UnifiedBus）”**对冲硬件代差；同时掌控全球70%+人形机器人核心零部件与低成本整机量产（宇树/智元/银河通用/深圳逐际动力）。
  - **韩国（AI内存咽喉与财阀工业闭环）**：SK海力士与三星垄断全球80%+ HBM市场，卡住全球算力咽喉；物理AI走“Team Korea”财阀垂直整合（现代+波士顿动力、三星+Rainbow Robotics）；大模型走科技部（MSIT）每半年末位淘汰的“主权AI锦标赛”模式（LG EXAONE、Upstage Solar、SKT A.X、Naver主权算力云）。

### 2. “AI内存墙（Memory Wall）”第一性原理（Chapter 01 - Track A）
- **为什么以AI内存系统为核心**：长上下文、慢思考推理（Test-Time Scaling）与多Agent并发使Decode阶段算术强度极低，70%+时间卡在访存带宽。
- **四级存储剪刀差分析法**：始终从 `L0 片上SRAM (算子融合/FlashAttn)` → `L1 HBM4/Custom HBM (热权重与KV)` → `L2 DDR5/CXL池化 (温KV共享)` → `L3 分布式NVMe/3FS (冷KV与Agent长记忆)` 四个层级跟踪软硬件演进。

### 3. 跨国薪酬“三层穿透法”（Chapter 01 - Compensation）
- **第一层（名义总包对标）**：永远只对比高壁垒核心研发岗（剔除纯Prompt/初级CRUD），按 `应届硕博 / 3-5年骨干 / 资深Staff` 三档对齐。
- **第二层（薪酬结构拆解）**：揭示美国塔尖靠 **60%+ 股权(RSU)** 拉开断层、韩国存储巨头靠 **营业利润分红池（如SK海力士10% OP无上限分红）** 制造周期暴富、中国市场呈现 **“塔尖供需比0.15疯抢 vs 浅层底座塌陷”** 的哑铃结构。
- **第三层（税后PPP真实购买力校正）**：结合OECD购买力平价、边际税率与科技城居住成本，评估实际可支配生活品质与储蓄率（2026基准：深圳/北京头部AI岗名义美元约为硅谷42%，但PPP真实购买力达硅谷74%）。

### 4. 南科大自动化（AIM）“不对称竞争杠杆”模型（Chapter 02–04）
- **院系与培养锚点**：南方科技大学 **自动化与智能制造学院（AIM，原系统设计与智能制造学院SDIM，创园1/9/10栋）**，核心优势是“控制+系统+硬件+算法”天然契合**物理AI**与**异构系统**。
- **四大专属杠杆**：① 跨选CSE（计算机系）/EEE（电子系）硬课构建双核课表；② 利用本科学术导师制在大二下提前18个月进组（AIM/CSE/MEE）；③ 收割深圳南山15公里具身与硬科技硅谷（大疆/华为/腾讯Robotics X/逐际动力/优必选）日常实习；④ 全英文教材与授课直通美韩顶校暑研与全奖硕博（尤其韩国KAIST/POSTECH/SNU/SKKU的高性价比全奖跳板）。
- **控制论式内驱力系统**：将个人成长建模为闭环负反馈控制系统——目标 $r(t)$、误差即梯度 $e(t)$、PID战术控制器（每周五微交付协议+生物硬件精力预算）、卡尔曼状态估计器（双周复盘滤除社交媒体FOMO噪声）。

---

## 三、 跨年度（2027–2030+）极速增量更新SOP（5步工作流）

当用户在未来某一年要求更新本PDF时，按以下5步执行，耗时与Token消耗可降低80%以上：

1. **Step 1：只查增量差值（Delta Search Only）**
   - 定向检索以下4组最新年度数据，更新至 `data_baseline_2026.json`（并另存为当年版本）：
     - ① `Counterpoint / TrendForce HBM market share [Year]`（更新图2A韩国双雄与美光/长鑫份额，及HBM4E/HBM5/CXL最新代际）；
     - ② `Physical AI world models humanoid robotics [Year]`（更新方向B旗舰模型代际，如Cosmos/GR00T/Genie/π系列及中美韩量产交付进展）；
     - ③ `Levels.fyi AI engineer salary US China South Korea [Year]` & `SK Hynix Samsung PS bonus [Year]`（更新图3与图6表格中的三档薪资数字）；
     - ④ 检查南科大AIM培养方案或美韩目标高校（KAIST/SNU/CMU/UCB等）是否有新增旗舰学院或项目名称变更。
2. **Step 2：更新矢量图表参数（`scripts/charts.py`）**
   - 将新的数值填入 `charts.py` 对应数组；注意保持各SVG的 `viewBox` 高度（218px–276px）不变，以维持页面垂直平衡。
3. **Step 3：更新正文与表格文本（`scripts/build_pdf.py`）**
   - 替换对应年份与技术代际描述。**切记遵守HTML数学排版铁律**：在HTML中严禁写入裸 `$...$` LaTeX语法，统一使用Unicode与HTML上下标（如 `π<sub>0</sub>`、`e(t) = r(t) − y(t)`）。
4. **Step 4：一键编译并运行零溢出审计**
   - 执行：`python3 /home/antigravity/ai_strategy_whitepaper_hub/scripts/build_pdf.py`
   - 检查终端输出的 `=== PAGE OVERFLOW AUDIT ===`，确保全部16页均为 `scroll=1123 / client=1123 -> OK`。若某页出现 `+N px` 溢出，优先将该页表格切换为 `<table class="compact">` 或精简1–2行冗余描述。
5. **Step 5：视觉抽检改动页PNG**
   - 使用 `view_file` 查看 `preview_pages/page_XX.png` 中本次修改过的页面，确认文字无重叠后即可交付。
