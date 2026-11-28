# -*- coding: utf-8 -*-
"""
9 Custom Vector SVG Chart Generators for SUSTech AI Strategy & KAIST Whitepaper (2026–2035).
All charts use pure SVG with CJK-safe typography and high-contrast Obsidian Titanium & Forge Amber + KAIST Royal Blue palette.
"""

import math


def chart_01_tri_polar_radar() -> str:
    """Chart 1: US-China-Korea 5-Axis Strategic Capability Comparison & Division of Labor."""
    return """
<svg viewBox="0 0 680 215" width="100%" height="195" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans CJK SC, sans-serif">
  <rect width="680" height="215" rx="6" fill="#FFFFFF"/>
  <!-- Left Panel: 5-Dimension Grouped Horizontal Score Bars -->
  <text x="16" y="20" font-size="11" font-weight="800" fill="#0F172A">图 1：2026 美·中·韩 AI 核心赛道五维实力定量评估 (满分 100)</text>
  <text x="16" y="34" font-size="8.5" fill="#64748B">数据基准：2026.11 全球算力供应链、HBM4/CXL 份额、具身量产规模与顶会/主权模型产出</text>

  <!-- Legend -->
  <rect x="440" y="10" width="11" height="11" rx="2" fill="#0284C7"/>
  <text x="455" y="19" font-size="8.5" font-weight="700" fill="#0F172A">美国 (US)</text>
  <rect x="515" y="10" width="11" height="11" rx="2" fill="#D97706"/>
  <text x="530" y="19" font-size="8.5" font-weight="700" fill="#0F172A">中国 (CN)</text>
  <rect x="590" y="10" width="11" height="11" rx="2" fill="#004191"/>
  <text x="605" y="19" font-size="8.5" font-weight="700" fill="#0F172A">韩国 (KR)</text>

  <!-- Dimension 1 -->
  <text x="16" y="57" font-size="8.8" font-weight="700" fill="#1E293B">1. 尖端存储与 HBM4/CXL 互联</text>
  <rect x="168" y="45" width="150" height="6" rx="2" fill="#0284C7"/>
  <text x="322" y="51" font-size="7.5" font-weight="700" fill="#0284C7">US 68 (Micron/NVIDIA NVLink)</text>
  <rect x="168" y="53" width="125" height="6" rx="2" fill="#D97706"/>
  <text x="297" y="59" font-size="7.5" font-weight="700" fill="#D97706">CN 56 (CXMT/昇腾封装突破)</text>
  <rect x="168" y="61" width="216" height="6" rx="2" fill="#004191"/>
  <text x="388" y="67" font-size="7.5" font-weight="800" fill="#004191">KR 98 (SK Hynix+Samsung 占全球 HBM 81% / KAIST CXL)</text>

  <!-- Dimension 2 -->
  <text x="16" y="90" font-size="8.8" font-weight="700" fill="#1E293B">2. 基础大模型与 Agentic 生态</text>
  <rect x="168" y="78" width="218" height="6" rx="2" fill="#0284C7"/>
  <text x="390" y="84" font-size="7.5" font-weight="800" fill="#0284C7">US 99 (OpenAI/Anthropic/Google/NVIDIA Nemotron)</text>
  <rect x="168" y="86" width="196" height="6" rx="2" fill="#D97706"/>
  <text x="368" y="92" font-size="7.5" font-weight="700" fill="#D97706">CN 89 (DeepSeek/Qwen 开源统治力与高性价比推理)</text>
  <rect x="168" y="94" width="168" height="6" rx="2" fill="#004191"/>
  <text x="340" y="100" font-size="7.5" font-weight="700" fill="#004191">KR 76 (HyperCLOVA X / EXAONE / NVIDIA-KAIST 3亿美元实验室)</text>

  <!-- Dimension 3 -->
  <text x="16" y="123" font-size="8.8" font-weight="700" fill="#1E293B">3. 具身智能硬件供应链与量产</text>
  <rect x="168" y="111" width="176" height="6" rx="2" fill="#0284C7"/>
  <text x="348" y="117" font-size="7.5" font-weight="700" fill="#0284C7">US 80 (Tesla Optimus / Figure / Boston Dynamics)</text>
  <rect x="168" y="119" width="216" height="6" rx="2" fill="#D97706"/>
  <text x="388" y="125" font-size="7.5" font-weight="800" fill="#D97706">CN 98 (宇树/智元/大疆/珠三角全栈机电供应链成本仅欧美 1/4)</text>
  <rect x="168" y="127" width="190" height="6" rx="2" fill="#004191"/>
  <text x="362" y="133" font-size="7.5" font-weight="700" fill="#004191">KR 86 (Rainbow RB-Y1 / 现代汽车总装 / KAIST RAIBO2 Nature)</text>

  <!-- Dimension 4 -->
  <text x="16" y="156" font-size="8.8" font-weight="700" fill="#1E293B">4. 世界模型与 VLA 控制算法</text>
  <rect x="168" y="144" width="214" height="6" rx="2" fill="#0284C7"/>
  <text x="386" y="150" font-size="7.5" font-weight="800" fill="#0284C7">US 97 (Physical Intelligence π0 / NVIDIA Cosmos &amp; GR00T)</text>
  <rect x="168" y="152" width="188" height="6" rx="2" fill="#D97706"/>
  <text x="360" y="158" font-size="7.5" font-weight="700" fill="#D97706">CN 85 (AgiBot World / Galbot GraspVLA / 清华-南科大协同)</text>
  <rect x="168" y="160" width="186" height="6" rx="2" fill="#004191"/>
  <text x="358" y="166" font-size="7.5" font-weight="700" fill="#004191">KR 84 (KAIST RaiSim 物理引擎 / qpSWIFT MPC / CVLAB 世界模型)</text>

  <!-- Dimension 5 -->
  <text x="16" y="189" font-size="8.8" font-weight="700" fill="#1E293B">5. 国际硕博奖学金与深造 ROI</text>
  <rect x="168" y="177" width="160" height="6" rx="2" fill="#0284C7"/>
  <text x="332" y="183" font-size="7.5" font-weight="700" fill="#0284C7">US 72 (PhD全奖丰厚但签证/地缘审查严苛，MS自费高达 $120k+)</text>
  <rect x="168" y="185" width="194" height="6" rx="2" fill="#D97706"/>
  <text x="366" y="191" font-size="7.5" font-weight="700" fill="#D97706">CN 88 (本土保研/直博成本极低，深港大湾区创业生态直连)</text>
  <rect x="168" y="193" width="212" height="6" rx="2" fill="#004191"/>
  <text x="384" y="199" font-size="7.5" font-weight="800" fill="#004191">KR 96 (KAIST 94% 国际硕博免学费+月薪津贴，零地缘壁垒直通美韩巨头)</text>
</svg>
"""


def chart_02_hbm_bandwidth_and_share() -> str:
    """Chart 2: 2026 HBM Market Share & 2022-2030 Memory Bandwidth Evolution."""
    return """
<svg viewBox="0 0 680 205" width="100%" height="186" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans CJK SC, sans-serif">
  <rect width="680" height="205" rx="6" fill="#FFFFFF"/>
  <text x="14" y="19" font-size="10.5" font-weight="800" fill="#0F172A">图 2：2026 全球 HBM 市场份额格局 (左) 与 2022–2030E 高带宽存储演进路线图 (右)</text>

  <!-- Left Panel: Market Share Horizontal Stacked & Bar Breakdown -->
  <rect x="14" y="28" width="285" height="168" rx="5" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="24" y="45" font-size="9" font-weight="800" fill="#004191">2026 全球 AI 高带宽存储 (HBM3E/HBM4/4E) 份额</text>
  
  <!-- SK Hynix -->
  <text x="24" y="66" font-size="8.2" font-weight="700" fill="#0F172A">SK Hynix (韩国)</text>
  <rect x="115" y="56" width="128" height="13" rx="2" fill="#004191"/>
  <text x="248" y="66" font-size="8.5" font-weight="800" fill="#004191">54.0%</text>
  <text x="24" y="78" font-size="7" fill="#475569">HBM4 16-Hi 量产主力 / MR-MUF 良率统治 / 绑定 NVIDIA</text>

  <!-- Samsung -->
  <text x="24" y="99" font-size="8.2" font-weight="700" fill="#0F172A">Samsung (韩国)</text>
  <rect x="115" y="89" width="65" height="13" rx="2" fill="#0284C7"/>
  <text x="185" y="99" font-size="8.5" font-weight="800" fill="#0284C7">27.0%</text>
  <text x="24" y="111" font-size="7" fill="#475569">2026.05 全球首发 HBM4E 采样 + CXL 3.2 + Foundry 一体化</text>

  <!-- Micron -->
  <text x="24" y="132" font-size="8.2" font-weight="700" fill="#0F172A">Micron (美国)</text>
  <rect x="115" y="122" width="35" height="13" rx="2" fill="#059669"/>
  <text x="155" y="132" font-size="8.5" font-weight="800" fill="#059669">14.0%</text>
  <text x="24" y="144" font-size="7" fill="#475569">1-gamma HBM4 低功耗优势，北美本土算力集群核心二供</text>

  <!-- CXMT / China -->
  <text x="24" y="165" font-size="8.2" font-weight="700" fill="#0F172A">CXMT 等 (中国)</text>
  <rect x="115" y="155" width="14" height="13" rx="2" fill="#D97706"/>
  <text x="134" y="165" font-size="8.5" font-weight="800" fill="#D97706">5.0%</text>
  <text x="24" y="177" font-size="7" fill="#475569">HBM3/3E 国产先进封装突围，支撑昇腾与国产主权智算中心</text>

  <!-- Right Panel: Bandwidth Roadmap Column Chart -->
  <rect x="309" y="28" width="357" height="168" rx="5" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="320" y="45" font-size="9" font-weight="800" fill="#0F172A">单堆栈带宽演进 (TB/s) 与 KAIST TERA/CAMEL Lab 科研坐标</text>

  <!-- Axes -->
  <line x1="335" y1="162" x2="650" y2="162" stroke="#94A3B8" stroke-width="1.2"/>
  
  <!-- Bars: 2022 to 2030E -->
  <!-- 2022 HBM2E: 0.46 -->
  <rect x="345" y="152" width="26" height="10" rx="2" fill="#94A3B8"/>
  <text x="358" y="149" font-size="7.2" font-weight="700" text-anchor="middle" fill="#475569">0.46</text>
  <text x="358" y="174" font-size="7" text-anchor="middle" fill="#334155">22年</text>
  <text x="358" y="184" font-size="6.8" font-weight="700" text-anchor="middle" fill="#64748B">HBM2E</text>

  <!-- 2023 HBM3: 0.82 -->
  <rect x="388" y="144" width="26" height="18" rx="2" fill="#64748B"/>
  <text x="401" y="141" font-size="7.2" font-weight="700" text-anchor="middle" fill="#334155">0.82</text>
  <text x="401" y="174" font-size="7" text-anchor="middle" fill="#334155">23年</text>
  <text x="401" y="184" font-size="6.8" font-weight="700" text-anchor="middle" fill="#64748B">HBM3</text>

  <!-- 2024 HBM3E: 1.18 -->
  <rect x="431" y="136" width="26" height="26" rx="2" fill="#0284C7"/>
  <text x="444" y="133" font-size="7.2" font-weight="700" text-anchor="middle" fill="#0284C7">1.18</text>
  <text x="444" y="174" font-size="7" text-anchor="middle" fill="#334155">24年</text>
  <text x="444" y="184" font-size="6.8" font-weight="700" text-anchor="middle" fill="#0284C7">HBM3E</text>

  <!-- 2025 HBM4: 1.65 -->
  <rect x="474" y="126" width="26" height="36" rx="2" fill="#004191"/>
  <text x="487" y="123" font-size="7.2" font-weight="700" text-anchor="middle" fill="#004191">1.65</text>
  <text x="487" y="174" font-size="7" text-anchor="middle" fill="#334155">25年</text>
  <text x="487" y="184" font-size="6.8" font-weight="700" text-anchor="middle" fill="#004191">HBM4</text>

  <!-- 2026 HBM4E: 2.45 -->
  <rect x="517" y="108" width="28" height="54" rx="2" fill="#D97706"/>
  <text x="531" y="104" font-size="7.8" font-weight="800" text-anchor="middle" fill="#B45309">2.45</text>
  <text x="531" y="174" font-size="7" font-weight="800" text-anchor="middle" fill="#B45309">26当前</text>
  <text x="531" y="184" font-size="6.8" font-weight="800" text-anchor="middle" fill="#B45309">HBM4E</text>

  <!-- 2028E HBM5+CXL4: 3.60 -->
  <rect x="562" y="83" width="28" height="79" rx="2" fill="#0F766E"/>
  <text x="576" y="79" font-size="7.5" font-weight="800" text-anchor="middle" fill="#0F766E">3.60</text>
  <text x="576" y="174" font-size="7" text-anchor="middle" fill="#334155">28E</text>
  <text x="576" y="184" font-size="6.8" font-weight="700" text-anchor="middle" fill="#0F766E">HBM5+CXL</text>

  <!-- 2030E HBF+Optical: 5.20 -->
  <rect x="607" y="52" width="30" height="110" rx="2" fill="#1E293B"/>
  <text x="622" y="48" font-size="7.8" font-weight="800" text-anchor="middle" fill="#0F172A">5.20 TB/s</text>
  <text x="622" y="174" font-size="7" text-anchor="middle" fill="#334155">30E</text>
  <text x="622" y="184" font-size="6.8" font-weight="700" text-anchor="middle" fill="#1E293B">3D HBF+光</text>

  <!-- Annotation Callout -->
  <rect x="322" y="55" width="182" height="36" rx="4" fill="#FEF3C7" stroke="#F59E0B"/>
  <text x="328" y="69" font-size="7.2" font-weight="800" fill="#92400E">KAIST 教授领衔下一代标准：</text>
  <text x="328" y="81" font-size="6.8" fill="#78350F">• 金正浩 TERA Lab 首发 HBF 与 HBM5 路线</text>
</svg>
"""


def chart_03_physical_ai_matrix() -> str:
    """Chart 3: Physical AI & Humanoid / Legged Robotics Cost vs. Intelligence Generalization Matrix."""
    return """
<svg viewBox="0 0 680 205" width="100%" height="186" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans CJK SC, sans-serif">
  <rect width="680" height="205" rx="6" fill="#FFFFFF"/>
  <text x="14" y="18" font-size="10.5" font-weight="800" fill="#0F172A">图 3：2026 美中韩具身智能 (Physical AI) 本体量产成本竞争力 vs. 运动控制/VLA 泛化坐标</text>

  <!-- Plot Area -->
  <rect x="48" y="28" width="420" height="152" rx="4" fill="#F8FAFC" stroke="#CBD5E1"/>
  <!-- Grid lines -->
  <line x1="48" y1="78" x2="468" y2="78" stroke="#E2E8F0" stroke-dasharray="3,3"/>
  <line x1="48" y1="128" x2="468" y2="128" stroke="#E2E8F0" stroke-dasharray="3,3"/>
  <line x1="188" y1="28" x2="188" y2="180" stroke="#E2E8F0" stroke-dasharray="3,3"/>
  <line x1="328" y1="28" x2="328" y2="180" stroke="#E2E8F0" stroke-dasharray="3,3"/>

  <!-- Axis Labels -->
  <text x="258" y="196" font-size="8" font-weight="700" text-anchor="middle" fill="#334155">硬件供应链成熟度与大规模量产降本能力 (越靠右 BOM 成本越优 / 量产越快) →</text>
  <text x="15" y="105" font-size="8" font-weight="700" text-anchor="middle" fill="#334155" transform="rotate(-90 15 105)">VLA泛化与高动态运动控制 ↑</text>

  <!-- Data Points -->
  <!-- US Cluster -->
  <circle cx="155" cy="48" r="7" fill="#0284C7"/>
  <text x="166" y="46" font-size="7.5" font-weight="800" fill="#0284C7">Physical Intelligence (π0/π0.5) &amp; NVIDIA GR00T</text>
  <text x="166" y="56" font-size="6.8" fill="#475569">通用跨本体 VLA 策略最强，依赖中韩高性价比硬件本体</text>

  <circle cx="290" cy="68" r="7" fill="#0284C7"/>
  <text x="301" y="66" font-size="7.5" font-weight="800" fill="#0284C7">Tesla Optimus Gen-3 / Figure 03</text>
  <text x="301" y="76" font-size="6.8" fill="#475569">北美工厂实测闭环，自研丝杠与灵巧手</text>

  <!-- KR / KAIST Cluster -->
  <circle cx="255" cy="95" r="8" fill="#004191" stroke="#F59E0B" stroke-width="2"/>
  <text x="135" y="92" font-size="7.5" font-weight="800" fill="#004191">KAIST RaiLab (RAIBO2) &amp; DRCD Lab</text>
  <text x="135" y="102" font-size="6.8" fill="#004191">Nature 2026 全马完赛四足 / 3.25m/s 电驱人形</text>

  <circle cx="335" cy="112" r="7.5" fill="#004191"/>
  <text x="275" y="127" font-size="7.5" font-weight="800" fill="#004191">Rainbow Robotics RB-Y1 (KAIST孵化/三星控股)</text>
  <text x="275" y="136" font-size="6.8" fill="#475569">全球 VLA 实验室标配双臂移动底座</text>

  <!-- CN Cluster -->
  <circle cx="430" cy="78" r="8" fill="#D97706"/>
  <text x="342" y="94" font-size="7.5" font-weight="800" fill="#B45309">宇树 Unitree G1/H1-2 &amp; 智元 Agibot</text>
  <text x="342" y="103" font-size="6.8" fill="#78350F">$16k 级消费/科研爆款，全球出货量第一</text>

  <circle cx="410" cy="148" r="7" fill="#D97706"/>
  <text x="320" y="164" font-size="7.5" font-weight="800" fill="#B45309">优必选 Walker S2 / 深圳具身关节供应链</text>
  <text x="320" y="173" font-size="6.8" fill="#475569">新能源车厂总装实训，谐波/行星减速器极速响应</text>

  <!-- Right Panel Summary Box -->
  <rect x="478" y="28" width="188" height="152" rx="5" fill="#0F172A"/>
  <text x="488" y="46" font-size="8.8" font-weight="800" fill="#FBBF24">南科大自动化 × KAIST 黄金切入点</text>
  <text x="488" y="64" font-size="7.3" fill="#E2E8F0">1. 珠三角硬件 + KAIST 算法闭环：</text>
  <text x="488" y="75" font-size="6.8" fill="#94A3B8">南科大学子熟悉深圳电机/驱动供应链，赴 KAIST RaiLab/DRCD 掌握 RaiSim 与接触隐式 MPC，形成全球稀缺“软硬通吃”壁垒。</text>
  <text x="488" y="104" font-size="7.3" fill="#38BDF8">2. 控制方程与学习策略融合：</text>
  <text x="488" y="115" font-size="6.8" fill="#94A3B8">从经典 PID/LQR 到 Hybrid RL+MPC，解决人形机器人在非结构化地形下的高频接触力控制难题。</text>
  <text x="488" y="144" font-size="7.3" fill="#34D399">3. 2026 标志性里程碑：</text>
  <text x="488" y="155" font-size="6.8" fill="#94A3B8">KAIST RAIBO2 登上 Nature 正刊；三星并表 Rainbow Robotics 全面开启工业具身部署。</text>
</svg>
"""


def chart_04_agentic_ai_stack() -> str:
    """Chart 4: 2026 Agentic AI, Sovereign LLM & World Model Architecture Stack."""
    return """
<svg viewBox="0 0 680 195" width="100%" height="178" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans CJK SC, sans-serif">
  <rect width="680" height="195" rx="6" fill="#FFFFFF"/>
  <text x="14" y="18" font-size="10.5" font-weight="800" fill="#0F172A">图 4：2026 全球 Agentic AI 多智能体与物理世界模型四层全栈架构 (含 KAIST 联合实验室卡位)</text>

  <!-- Layer 4: Application & Physical Embodiment -->
  <rect x="14" y="28" width="652" height="34" rx="4" fill="#EFF6FF" stroke="#1D4ED8"/>
  <text x="24" y="43" font-size="8.5" font-weight="800" fill="#004191">L4 具身与产业智能体层 (Embodied &amp; Enterprise Agents)</text>
  <text x="24" y="55" font-size="7.3" fill="#1E293B">• 物理世界：VLA 驱动双臂机器人 (RB-Y1 / Unitree G1 / PIBOT 飞行员机器人)   • 数字世界：自主科研 Agent、EDA 芯片设计 Agent、智能制造排产排障集群</text>

  <!-- Layer 3: Multi-Agent Protocol & World Model Orchestration -->
  <rect x="14" y="68" width="652" height="36" rx="4" fill="#FEF3C7" stroke="#D97706"/>
  <text x="24" y="83" font-size="8.5" font-weight="800" fill="#B45309">L3 多智能体协同协议与世界模型层 (Agentic Protocols &amp; World Models)</text>
  <text x="24" y="96" font-size="7.3" fill="#78350F">• 行业标准协议：MCP (Model Context Protocol) + A2A 多智能体拓扑编排   • KAIST 旗舰：NVIDIA-KAIST 3亿美元 Agentic AI 联合实验室 (2026.07) &amp; CVLAB 4D世界模型</text>

  <!-- Layer 2: Foundation Models & Reasoning Engines -->
  <rect x="14" y="110" width="652" height="36" rx="4" fill="#F0FDFA" stroke="#0F766E"/>
  <text x="24" y="125" font-size="8.5" font-weight="800" fill="#0F766E">L2 基础推理大模型与强化对齐层 (Frontier Reasoning LLMs &amp; RL Post-Training)</text>
  <text x="24" y="138" font-size="7.3" fill="#134E4A">• 美国：OpenAI o3/GPT-5、Claude 4.5、NVIDIA Nemotron   • 中国：DeepSeek-R2、Qwen3   • 韩国主权 AI：NAVER HyperCLOVA X、LG EXAONE 3.5、KAIST MLILab REPA扩散加速</text>

  <!-- Layer 1: Silicon, Memory & Disaggregated Fabric -->
  <rect x="14" y="152" width="652" height="36" rx="4" fill="#0F172A"/>
  <text x="24" y="167" font-size="8.5" font-weight="800" fill="#FBBF24">L1 算力芯片、HBM4E/HBF 存储与 CXL 内存池化底座 (Silicon &amp; Memory-Centric Fabric)</text>
  <text x="24" y="180" font-size="7.3" fill="#E2E8F0">• NVIDIA Rubin/Blackwell + SK Hynix/Samsung HBM4E   • KAIST CAMEL Lab (Panmnesia) CXL 3.2/4.0 双位数纳秒交换芯片 + CASYS Lab LLMServingSim 2.0 推理仿真</text>
</svg>
"""


def chart_05_compensation_ppp() -> str:
    """Chart 5: 2026 US-China-Korea Tier-1 AI & Robotics Total Compensation & PPP Comparison."""
    return """
<svg viewBox="0 0 680 200" width="100%" height="182" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans CJK SC, sans-serif">
  <rect width="680" height="200" rx="6" fill="#FFFFFF"/>
  <text x="14" y="18" font-size="10.5" font-weight="800" fill="#0F172A">图 5：2026 美·中·韩 Tier-1 AI 与半导体/机器人研发岗位总包薪酬 (千美元/年) 与购买力指数</text>
  <text x="14" y="31" font-size="7.8" fill="#64748B">注：韩国 Tier-1 含 SK Hynix / Samsung 半导体超额利润分红 (PS 奖金可达基本年薪 50%–100%+)，大田/水原生活成本显著低于硅谷</text>

  <!-- Legend -->
  <rect x="405" y="8" width="10" height="10" rx="2" fill="#38BDF8"/>
  <text x="419" y="17" font-size="7.8" font-weight="700" fill="#0F172A">硕士应届 (M.S.)</text>
  <rect x="492" y="8" width="10" height="10" rx="2" fill="#004191"/>
  <text x="506" y="17" font-size="7.8" font-weight="700" fill="#0F172A">博士应届 (Ph.D.)</text>
  <rect x="585" y="8" width="10" height="10" rx="2" fill="#D97706"/>
  <text x="599" y="17" font-size="7.8" font-weight="700" fill="#0F172A">5年资深 (Senior)</text>

  <!-- Region 1: US Silicon Valley -->
  <text x="16" y="58" font-size="8.6" font-weight="800" fill="#0F172A">美国硅谷 Tier-1</text>
  <text x="16" y="69" font-size="7" fill="#64748B">OpenAI / NVIDIA / Anthropic</text>
  <rect x="155" y="45" width="147" height="9" rx="2" fill="#38BDF8"/>
  <text x="307" y="53" font-size="7.5" font-weight="700" fill="#0284C7">$295k (约 212万 RMB)</text>
  <rect x="155" y="56" width="220" height="9" rx="2" fill="#004191"/>
  <text x="380" y="64" font-size="7.5" font-weight="800" fill="#004191">$440k (约 316万 RMB)</text>
  <rect x="155" y="67" width="340" height="9" rx="2" fill="#D97706"/>
  <text x="500" y="75" font-size="7.8" font-weight="800" fill="#B45309">$680k+ (含高增长 RSU，联邦+加州税约 38%–45%)</text>

  <!-- Region 2: China Shenzhen / Hangzhou / Beijing -->
  <text x="16" y="106" font-size="8.6" font-weight="800" fill="#0F172A">中国深杭京 Tier-1</text>
  <text x="16" y="117" font-size="7" fill="#64748B">华为天才少年 / 字节 / 宇树 / 智元</text>
  <rect x="155" y="93" width="65" height="9" rx="2" fill="#38BDF8"/>
  <text x="225" y="101" font-size="7.5" font-weight="700" fill="#0284C7">$98k (约 70万 RMB)</text>
  <rect x="155" y="104" width="115" height="9" rx="2" fill="#004191"/>
  <text x="275" y="112" font-size="7.5" font-weight="800" fill="#004191">$185k (约 130–201万 RMB)</text>
  <rect x="155" y="115" width="185" height="9" rx="2" fill="#D97706"/>
  <text x="345" y="123" font-size="7.8" font-weight="800" fill="#B45309">$310k+ (约 220万+ RMB + 核心期权，购买力 PPP 指数 88)</text>

  <!-- Region 3: Korea Pangyo / Icheon / Suwon -->
  <text x="16" y="154" font-size="8.6" font-weight="800" fill="#004191">韩国板桥/利川 Tier-1</text>
  <text x="16" y="165" font-size="7" fill="#64748B">SK Hynix / Samsung / NAVER</text>
  <rect x="155" y="141" width="76" height="9" rx="2" fill="#38BDF8"/>
  <text x="236" y="149" font-size="7.5" font-weight="700" fill="#0284C7">$115k (约 1.6亿韩元，含 HBM 超额奖金)</text>
  <rect x="155" y="152" width="110" height="9" rx="2" fill="#004191"/>
  <text x="270" y="160" font-size="7.5" font-weight="800" fill="#004191">$175k (约 2.4亿韩元 + 签约费/住房补贴)</text>
  <rect x="155" y="163" width="170" height="9" rx="2" fill="#D97706"/>
  <text x="330" y="171" font-size="7.8" font-weight="800" fill="#B45309">$275k+ (约 3.8亿韩元，生活成本低，购买力 PPP 指数 86)</text>

  <!-- Bottom Insight Bar -->
  <rect x="14" y="179" width="652" height="17" rx="3" fill="#FEF3C7"/>
  <text x="22" y="191" font-size="7.3" font-weight="700" fill="#92400E">战略洞察：在 KAIST 攻读硕博期间享受全免学费+$1,000~$1,850/月免税津贴，毕业后既可留韩拿 HBM 超额分红，亦可凭顶会与 NVIDIA/Meta 联培跳槽硅谷或回深圳创业。</text>
</svg>
"""


def chart_06_global_grad_roi() -> str:
    """Chart 6: Global Top Tech Universities Graduate ROI, Funding Security & Geopolitical Accessibility."""
    return """
<svg viewBox="0 0 680 195" width="100%" height="178" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans CJK SC, sans-serif">
  <rect width="680" height="195" rx="6" fill="#FFFFFF"/>
  <text x="14" y="18" font-size="10.5" font-weight="800" fill="#0F172A">图 6：南科大自动化深造目的地四维对比（学术声誉 / 硕士全奖率 / 签证确定性 / 产业直通度）</text>

  <!-- Table-like Visual Comparison Bars -->
  <!-- Header -->
  <rect x="14" y="27" width="652" height="20" rx="3" fill="#0F172A"/>
  <text x="24" y="40" font-size="7.8" font-weight="800" fill="#FFFFFF">深造院校梯队与代表项目</text>
  <text x="210" y="40" font-size="7.8" font-weight="800" fill="#FBBF24">硕士(M.S.)全奖覆盖率</text>
  <text x="345" y="40" font-size="7.8" font-weight="800" fill="#38BDF8">签证与地缘友好度</text>
  <text x="470" y="40" font-size="7.8" font-weight="800" fill="#34D399">三年净财务投入/盈余</text>
  <text x="585" y="40" font-size="7.8" font-weight="800" fill="#FFFFFF">综合推荐指数</text>

  <!-- Row 1: KAIST -->
  <rect x="14" y="50" width="652" height="32" rx="3" fill="#EFF6FF" stroke="#004191" stroke-width="1.2"/>
  <text x="22" y="63" font-size="8.2" font-weight="800" fill="#004191">1. 韩国 KAIST (QS工科#24)</text>
  <text x="22" y="75" font-size="6.9" fill="#1E3A8A">AI半导体 / Robotics / 金在哲AI院</text>
  <rect x="210" y="57" width="105" height="10" rx="2" fill="#004191"/>
  <text x="215" y="65" font-size="7.2" font-weight="800" fill="#FFFFFF">94% 免学费+月薪津贴</text>
  <rect x="345" y="57" width="100" height="10" rx="2" fill="#059669"/>
  <text x="350" y="65" font-size="7.2" font-weight="800" fill="#FFFFFF">98% (D-2签证极稳/英文授课)</text>
  <text x="470" y="67" font-size="7.8" font-weight="800" fill="#059669">净结余 +5万~15万 RMB</text>
  <text x="595" y="68" font-size="9" font-weight="800" fill="#004191">★★★★★ (9.7)</text>

  <!-- Row 2: US Top 10 PhD / MS -->
  <rect x="14" y="86" width="652" height="32" rx="3" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="22" y="99" font-size="8.2" font-weight="800" fill="#0F172A">2. 美国 MIT / Stanford / CMU / UCB</text>
  <text x="22" y="111" font-size="6.9" fill="#475569">EECS / Robotics Institute</text>
  <rect x="210" y="93" width="30" height="10" rx="2" fill="#D97706"/>
  <text x="245" y="101" font-size="7.2" font-weight="700" fill="#B45309">MS &lt;15% (PhD全奖100%)</text>
  <rect x="345" y="93" width="52" height="10" rx="2" fill="#E11D48"/>
  <text x="402" y="101" font-size="7.2" font-weight="700" fill="#BE123C">55% (F1 Check/限制敏感专业)</text>
  <text x="470" y="103" font-size="7.5" font-weight="700" fill="#BE123C">MS自费 -80万~110万 RMB</text>
  <text x="595" y="104" font-size="8.5" font-weight="800" fill="#D97706">★★★★☆ (9.2)</text>

  <!-- Row 3: Europe ETH / TUM / EPFL -->
  <rect x="14" y="122" width="652" height="32" rx="3" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="22" y="135" font-size="8.2" font-weight="800" fill="#0F172A">3. 欧洲 ETH Zurich / EPFL / TUM</text>
  <text x="22" y="147" font-size="6.9" fill="#475569">Robotics, Systems &amp; Control (RSC)</text>
  <rect x="210" y="129" width="48" height="10" rx="2" fill="#0284C7"/>
  <text x="263" y="137" font-size="7.2" font-weight="700" fill="#0284C7">免学费为主，生活费多自理</text>
  <rect x="345" y="129" width="82" height="10" rx="2" fill="#0284C7"/>
  <text x="431" y="137" font-size="7.2" font-weight="700" fill="#0284C7">82% (部分涉密实验室审查)</text>
  <text x="470" y="139" font-size="7.5" font-weight="700" fill="#475569">MS净支出 -35万~50万 RMB</text>
  <text x="595" y="140" font-size="8.5" font-weight="800" fill="#0284C7">★★★★☆ (9.1)</text>

  <!-- Row 4: China Tsinghua / SUSTech / HKUST -->
  <rect x="14" y="158" width="652" height="32" rx="3" fill="#F0FDFA" stroke="#14B8A6"/>
  <text x="22" y="171" font-size="8.2" font-weight="800" fill="#0F766E">4. 清华 / 南科大本院 / 港科大 / 港大</text>
  <text x="22" y="183" font-size="6.9" fill="#134E4A">自动化 / 具身智能联培 / 鹏城实验室</text>
  <rect x="210" y="165" width="95" height="10" rx="2" fill="#0F766E"/>
  <text x="215" y="173" font-size="7.2" font-weight="800" fill="#FFFFFF">85%+ 推免/直博高额助研津贴</text>
  <rect x="345" y="165" width="108" height="10" rx="2" fill="#059669"/>
  <text x="350" y="173" font-size="7.2" font-weight="800" fill="#FFFFFF">100% (零签证风险/深港直连)</text>
  <text x="470" y="175" font-size="7.8" font-weight="800" fill="#0F766E">净结余 +3万~12万 RMB</text>
  <text x="595" y="176" font-size="9" font-weight="800" fill="#0F766E">★★★★★ (9.5)</text>
</svg>
"""


def chart_07_kaist_industry_program_map() -> str:
    """Chart 7: KAIST Industry-Aligned Graduate Schools, Flagship Labs & Sponsor Ecosystem Map."""
    return """
<svg viewBox="0 0 680 210" width="100%" height="192" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans CJK SC, sans-serif">
  <rect width="680" height="210" rx="6" fill="#FFFFFF"/>
  <text x="14" y="18" font-size="10.5" font-weight="800" fill="#004191">图 7：KAIST 三大前沿产业赛道 — 顶级研究生院 — 核心赞助巨头 — 旗舰实验室全景映射架构</text>

  <!-- Pillar 1: AI Semiconductor & HBM/CXL -->
  <rect x="12" y="28" width="212" height="174" rx="5" fill="#F8FAFF" stroke="#004191" stroke-width="1.3"/>
  <rect x="12" y="28" width="212" height="22" rx="4" fill="#004191"/>
  <text x="118" y="43" font-size="8.3" font-weight="800" text-anchor="middle" fill="#FFFFFF">赛道 I：AI 半导体、HBM4E/HBF 与 CXL</text>
  
  <text x="20" y="64" font-size="7.6" font-weight="800" fill="#004191">对口学院：</text>
  <text x="20" y="75" font-size="7.1" fill="#1E293B">• Graduate School of AI Semiconductor</text>
  <text x="20" y="85" font-size="7.1" fill="#1E293B">• School of Electrical Engineering (EE)</text>
  <text x="20" y="95" font-size="7.1" fill="#1E293B">• Dept. of Semiconductor System Eng.</text>

  <text x="20" y="110" font-size="7.6" font-weight="800" fill="#B45309">旗舰实验室与导师：</text>
  <text x="20" y="121" font-size="6.9" fill="#0F172A">▸ TERA Lab (金正浩): HBM之父 / 3D HBF</text>
  <text x="20" y="132" font-size="6.9" fill="#0F172A">▸ CAMEL Lab (郑明秀): CXL 3.2/4.0 / Panmnesia</text>
  <text x="20" y="143" font-size="6.9" fill="#0F172A">▸ PIM Center (柳会俊院长): 存算一体 SoC</text>
  <text x="20" y="154" font-size="6.9" fill="#0F172A">▸ CASYS Lab (朴钟世): LLMServingSim 2.0</text>

  <rect x="20" y="164" width="196" height="30" rx="3" fill="#DBEAFE"/>
  <text x="26" y="176" font-size="7" font-weight="800" fill="#1E40AF">产业资本与联合研发方：</text>
  <text x="26" y="187" font-size="6.8" fill="#1E3A8A">SK Hynix · Samsung · Meta · Rebellions</text>

  <!-- Pillar 2: Physical AI & Robotics -->
  <rect x="234" y="28" width="212" height="174" rx="5" fill="#FFFBEB" stroke="#D97706" stroke-width="1.3"/>
  <rect x="234" y="28" width="212" height="22" rx="4" fill="#D97706"/>
  <text x="340" y="43" font-size="8.3" font-weight="800" text-anchor="middle" fill="#FFFFFF">赛道 II：Physical AI、足式与人形机器人</text>

  <text x="242" y="64" font-size="7.6" font-weight="800" fill="#B45309">对口学院：</text>
  <text x="242" y="75" font-size="7.1" fill="#1E293B">• Interdisciplinary Robotics Program (RP)</text>
  <text x="242" y="85" font-size="7.1" fill="#1E293B">• Dept. of Mechanical Engineering (ME)</text>
  <text x="242" y="95" font-size="7.1" fill="#1E293B">• KAIST-Tsinghua 双硕士项目 (2026新签)</text>

  <text x="242" y="110" font-size="7.6" font-weight="800" fill="#004191">旗舰实验室与导师：</text>
  <text x="242" y="121" font-size="6.9" fill="#0F172A">▸ RaiLab (黄宝济民): RAIBO2 Nature全马/RaiSim</text>
  <text x="242" y="132" font-size="6.9" fill="#0F172A">▸ DRCD Lab (朴海元): 3.25m/s人形/qpSWIFT</text>
  <text x="242" y="143" font-size="6.9" fill="#0F172A">▸ USR Group (沈炫彻): PIBOT 飞行员机器人</text>
  <text x="242" y="154" font-size="6.9" fill="#0F172A">▸ Hubo / 5D AI-RI: RB-Y1 双臂 VLA 标准本体</text>

  <rect x="242" y="164" width="196" height="30" rx="3" fill="#FEF3C7"/>
  <text x="248" y="176" font-size="7" font-weight="800" fill="#92400E">产业资本与联合研发方：</text>
  <text x="248" y="187" font-size="6.8" fill="#78350F">Rainbow Robotics(三星控股) · 现代/波士顿动力</text>

  <!-- Pillar 3: Agentic AI, World Models & Sovereign LLM -->
  <rect x="456" y="28" width="212" height="174" rx="5" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.3"/>
  <rect x="456" y="28" width="212" height="22" rx="4" fill="#0F766E"/>
  <text x="562" y="43" font-size="8.3" font-weight="800" text-anchor="middle" fill="#FFFFFF">赛道 III：Agentic AI、世界模型与基础ML</text>

  <text x="464" y="64" font-size="7.6" font-weight="800" fill="#0F766E">对口学院：</text>
  <text x="464" y="75" font-size="7.1" fill="#1E293B">• Kim Jaechul Graduate School of AI</text>
  <text x="464" y="85" font-size="7.1" fill="#1E293B">• School of Computing (SoC / AI Computing)</text>
  <text x="464" y="95" font-size="7.1" fill="#1E293B">• Graduate School of Data Science (GSDS)</text>

  <text x="464" y="110" font-size="7.6" font-weight="800" fill="#004191">旗舰实验室与导师：</text>
  <text x="464" y="121" font-size="6.9" fill="#0F172A">▸ NVIDIA-KAIST Agentic AI Lab (金贤宇, $300M)</text>
  <text x="464" y="132" font-size="6.9" fill="#0F172A">▸ CVLAB (金承龙): 3D/4D视觉与世界基础模型</text>
  <text x="464" y="143" font-size="6.9" fill="#0F172A">▸ MLILab (申珍雨): REPA扩散加速/强化学习理论</text>
  <text x="464" y="154" font-size="6.9" fill="#0F172A">▸ OSI &amp; BDI Lab (黄智英): 多智能体博弈与图学习</text>

  <rect x="464" y="164" width="196" height="30" rx="3" fill="#CCFBF1"/>
  <text x="470" y="176" font-size="7" font-weight="800" fill="#115E59">产业资本与联合研发方：</text>
  <text x="470" y="187" font-size="6.8" fill="#134E4A">NVIDIA ($50M/年算力) · NAVER · LG AI · KT</text>
</svg>
"""


def chart_08_kaist_admission_scholarship() -> str:
    """Chart 8: KAIST International Graduate Application Timeline & Scholarship Package Breakdown."""
    return """
<svg viewBox="0 0 680 195" width="100%" height="178" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans CJK SC, sans-serif">
  <rect width="680" height="195" rx="6" fill="#FFFFFF"/>
  <text x="14" y="18" font-size="10.5" font-weight="800" fill="#004191">图 8：KAIST 国际研究生申请时间轴 (左) 与 四大全额奖学金月度现金流结构 (右)</text>

  <!-- Left: Application Timeline -->
  <rect x="14" y="27" width="320" height="160" rx="5" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="24" y="43" font-size="8.6" font-weight="800" fill="#0F172A">国际硕博双季申请与套磁关键节点 (全英文网申)</text>

  <!-- Phase 1 -->
  <rect x="24" y="52" width="66" height="22" rx="3" fill="#004191"/>
  <text x="57" y="66" font-size="7.3" font-weight="800" text-anchor="middle" fill="#FFFFFF">提前 3–5 个月</text>
  <text x="98" y="61" font-size="7.5" font-weight="800" fill="#004191">黄金陶瓷期 (Pre-Contact Advising PI)</text>
  <text x="98" y="72" font-size="6.8" fill="#475569">发送 CV + 成绩单 + GitHub/复现视频，锁定导师接收意向</text>

  <!-- Phase 2 -->
  <rect x="24" y="82" width="66" height="22" rx="3" fill="#0284C7"/>
  <text x="57" y="96" font-size="7.3" font-weight="800" text-anchor="middle" fill="#FFFFFF">秋季 Early 轮</text>
  <text x="98" y="91" font-size="7.5" font-weight="800" fill="#0284C7">12月中旬 – 1月中旬网申 (次年9月入学)</text>
  <text x="98" y="102" font-size="6.8" fill="#475569">名额最充裕！3月下旬发 Offer，适合大四上学期完成陶瓷者</text>

  <!-- Phase 3 -->
  <rect x="24" y="112" width="66" height="22" rx="3" fill="#0F766E"/>
  <text x="57" y="126" font-size="7.3" font-weight="800" text-anchor="middle" fill="#FFFFFF">秋季 Regular</text>
  <text x="98" y="121" font-size="7.5" font-weight="800" fill="#0F766E">3月初 – 4月中旬网申 (当年9月入学)</text>
  <text x="98" y="132" font-size="6.8" fill="#475569">6月下旬放榜 (如 2026.06.26)，适合补交大四春论文/语言成绩</text>

  <!-- Phase 4 -->
  <rect x="24" y="142" width="66" height="22" rx="3" fill="#D97706"/>
  <text x="57" y="156" font-size="7.3" font-weight="800" text-anchor="middle" fill="#FFFFFF">春季 Spring 轮</text>
  <text x="98" y="151" font-size="7.5" font-weight="800" fill="#B45309">8月中旬 – 9月初网申 (次年3月入学)</text>
  <text x="98" y="162" font-size="6.8" fill="#475569">如 2027春为 2026.08.18–09.01，12月放榜，可无缝衔接毕业</text>

  <text x="24" y="179" font-size="6.8" font-weight="700" fill="#059669">★ 英语门槛：IELTS ≥ 6.5 或 TOEFL iBT ≥ 83 (无需 GRE，无需韩语 TOPIK)</text>

  <!-- Right: Scholarship Monthly Cashflow Bars -->
  <rect x="344" y="27" width="322" height="160" rx="5" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="354" y="43" font-size="8.6" font-weight="800" fill="#0F172A">免除每学期 955.9万韩元学费外，每月净生活津贴对比</text>

  <!-- Bar 1: KAIST CoE PhD Fellowship -->
  <text x="354" y="63" font-size="7.6" font-weight="800" fill="#004191">1. 工学院博士旗舰 (CoE PhD Fellowship)</text>
  <rect x="354" y="67" width="215" height="11" rx="2" fill="#004191"/>
  <text x="574" y="76" font-size="7.5" font-weight="800" fill="#004191">250万 KRW/月 (~$1,850)</text>

  <!-- Bar 2: AI Semi / NVIDIA Lab RA PhD/MS -->
  <text x="354" y="94" font-size="7.6" font-weight="800" fill="#0F766E">2. AI半导体/NVIDIA联合实验室硕博高额 RA</text>
  <rect x="354" y="98" width="180" height="11" rx="2" fill="#0F766E"/>
  <text x="539" y="107" font-size="7.5" font-weight="800" fill="#0F766E">180~240万 KRW/月</text>

  <!-- Bar 3: GKS-G Government Scholarship -->
  <text x="354" y="125" font-size="7.6" font-weight="800" fill="#D97706">3. 韩国政府奖学金 (GKS-G 含机票+安家费)</text>
  <rect x="354" y="129" width="135" height="11" rx="2" fill="#D97706"/>
  <text x="494" y="138" font-size="7.5" font-weight="800" fill="#B45309">138万~174万 KRW/月</text>

  <!-- Bar 4: KAIST GPS / Standard MS Scholarship -->
  <text x="354" y="156" font-size="7.6" font-weight="800" fill="#0284C7">4. KAIST 校长奖学金 (GPS) / 国际硕士标准全奖</text>
  <rect x="354" y="160" width="110" height="11" rx="2" fill="#0284C7"/>
  <text x="469" y="169" font-size="7.5" font-weight="800" fill="#0284C7">100万+ KRW/月 (~$745+)</text>

  <text x="354" y="181" font-size="6.8" font-weight="700" fill="#475569">* 大田校区校内宿舍费仅约 15万~22万 KRW/月 ($110~$160)，每月津贴完全覆盖且有盈余。</text>
</svg>
"""


def chart_09_sustech_4yr_gantt() -> str:
    """Chart 9: SUSTech Automation Y1-Y4 Four-Year Milestone & KAIST Preparation Gantt Roadmap."""
    return """
<svg viewBox="0 0 680 195" width="100%" height="178" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans CJK SC, sans-serif">
  <rect width="680" height="195" rx="6" fill="#FFFFFF"/>
  <text x="14" y="18" font-size="10.5" font-weight="800" fill="#0F172A">图 9：南科大自动化本科四年 (Y1–Y4) 硬核筑基、科研竞赛与冲击 KAIST/全球名校甘特路线图</text>

  <!-- Column Headers for 8 Semesters -->
  <rect x="135" y="26" width="66" height="18" rx="2" fill="#1E293B"/>
  <text x="168" y="38" font-size="7.2" font-weight="700" text-anchor="middle" fill="#FFFFFF">大一上 (Y1F)</text>
  <rect x="203" y="26" width="66" height="18" rx="2" fill="#1E293B"/>
  <text x="236" y="38" font-size="7.2" font-weight="700" text-anchor="middle" fill="#FFFFFF">大一下 (Y1S)</text>
  <rect x="271" y="26" width="66" height="18" rx="2" fill="#0F766E"/>
  <text x="304" y="38" font-size="7.2" font-weight="700" text-anchor="middle" fill="#FFFFFF">大二上 (Y2F)</text>
  <rect x="339" y="26" width="66" height="18" rx="2" fill="#0F766E"/>
  <text x="372" y="38" font-size="7.2" font-weight="700" text-anchor="middle" fill="#FFFFFF">大二下 (Y2S)</text>
  <rect x="407" y="26" width="66" height="18" rx="2" fill="#004191"/>
  <text x="440" y="38" font-size="7.2" font-weight="700" text-anchor="middle" fill="#FFFFFF">大三上 (Y3F)</text>
  <rect x="475" y="26" width="66" height="18" rx="2" fill="#004191"/>
  <text x="508" y="38" font-size="7.2" font-weight="700" text-anchor="middle" fill="#FFFFFF">大三下 (Y3S)</text>
  <rect x="543" y="26" width="64" height="18" rx="2" fill="#D97706"/>
  <text x="575" y="38" font-size="7.2" font-weight="700" text-anchor="middle" fill="#FFFFFF">大四上 (Y4F)</text>
  <rect x="609" y="26" width="58" height="18" rx="2" fill="#D97706"/>
  <text x="638" y="38" font-size="7.2" font-weight="700" text-anchor="middle" fill="#FFFFFF">大四下 (Y4S)</text>

  <!-- Track 1: Math & Core Control Courses -->
  <text x="14" y="61" font-size="8" font-weight="800" fill="#0F172A">1. 数理与控制核心课</text>
  <text x="14" y="71" font-size="6.8" fill="#64748B">目标 GPA ≥ 3.7/4.0</text>
  <rect x="135" y="50" width="134" height="22" rx="3" fill="#E2E8F0" stroke="#64748B"/>
  <text x="202" y="64" font-size="7.1" font-weight="700" text-anchor="middle" fill="#0F172A">高数A / 线代A / C++与Python满分</text>
  <rect x="271" y="50" width="134" height="22" rx="3" fill="#CCFBF1" stroke="#0F766E"/>
  <text x="338" y="64" font-size="7.1" font-weight="700" text-anchor="middle" fill="#0F766E">自动控制原理 / 现代控制 / 嵌入式FPGA</text>
  <rect x="407" y="50" width="134" height="22" rx="3" fill="#DBEAFE" stroke="#004191"/>
  <text x="474" y="64" font-size="7.1" font-weight="700" text-anchor="middle" fill="#004191">凸优化 / MPC模型预测控制 / 机器人学</text>

  <!-- Track 2: Open Source & Simulators -->
  <text x="14" y="92" font-size="8" font-weight="800" fill="#0F172A">2. 仿真器与开源复现</text>
  <text x="14" y="102" font-size="6.8" fill="#64748B">GitHub 硬核作品集</text>
  <rect x="203" y="81" width="134" height="22" rx="3" fill="#E0F2FE" stroke="#0284C7"/>
  <text x="270" y="95" font-size="7.1" font-weight="700" text-anchor="middle" fill="#0369A1">Linux / ROS2 Humble / STM32+CAN驱动</text>
  <rect x="339" y="81" width="202" height="22" rx="3" fill="#FEF3C7" stroke="#D97706"/>
  <text x="440" y="95" font-size="7.1" font-weight="800" text-anchor="middle" fill="#92400E">精读并复现 KAIST RaiSim / qpSWIFT / Isaac Lab / CXL 仿真</text>

  <!-- Track 3: Lab Research & Papers -->
  <text x="14" y="123" font-size="8" font-weight="800" fill="#0F172A">3. 进组科研与顶会论文</text>
  <text x="14" y="133" font-size="6.8" fill="#64748B">ICRA/IROS/ISCA/NeurIPS</text>
  <rect x="271" y="112" width="134" height="22" rx="3" fill="#CCFBF1" stroke="#0F766E"/>
  <text x="338" y="126" font-size="7.1" font-weight="700" text-anchor="middle" fill="#0F766E">大二进南科大自动化/机器人课题组 + RoboMaster</text>
  <rect x="407" y="112" width="198" height="22" rx="3" fill="#DBEAFE" stroke="#004191"/>
  <text x="506" y="126" font-size="7.1" font-weight="800" text-anchor="middle" fill="#004191">冲击 ICRA/IROS/CoRL 或 DAC/ISCA 论文投稿 + 海外暑研</text>

  <!-- Track 4: English & KAIST Application -->
  <text x="14" y="154" font-size="8" font-weight="800" fill="#004191">4. 语言与 KAIST 套磁</text>
  <text x="14" y="164" font-size="6.8" fill="#64748B">全奖 Offer 闭环</text>
  <rect x="339" y="143" width="134" height="22" rx="3" fill="#F1F5F9" stroke="#64748B"/>
  <text x="406" y="157" font-size="7.1" font-weight="700" text-anchor="middle" fill="#334155">考出 TOEFL ≥ 95 / IELTS ≥ 7.0</text>
  <rect x="475" y="143" width="132" height="22" rx="3" fill="#004191"/>
  <text x="541" y="157" font-size="7.1" font-weight="800" text-anchor="middle" fill="#FFFFFF">9–11月精准陶瓷 KAIST PI → 12月网申 Early</text>
  <rect x="609" y="143" width="58" height="22" rx="3" fill="#059669"/>
  <text x="638" y="157" font-size="7" font-weight="800" text-anchor="middle" fill="#FFFFFF">3月全奖录取</text>

  <!-- Bottom note -->
  <rect x="14" y="173" width="653" height="17" rx="3" fill="#EFF6FF"/>
  <text x="22" y="185" font-size="7.2" font-weight="700" fill="#004191">关键胜负手：在陶瓷黄宝济民 (RaiLab) 或朴海元 (DRCD) 前，若已用其开源的 RaiSim 或 qpSWIFT 跑通自建四足/双足模型并附上对比实验视频，回复率提升 5 倍以上。</text>
</svg>
"""
