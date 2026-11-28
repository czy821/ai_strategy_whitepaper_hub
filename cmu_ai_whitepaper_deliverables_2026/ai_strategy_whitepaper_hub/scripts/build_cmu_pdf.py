# -*- coding: utf-8 -*-
"""
Build script for the 10-page Multi-Chart Executive PDF Whitepaper:
卡内基梅隆大学（CMU）深度战略剖析与AI前沿产业强相关研究生项目全景指南（2026–2030）
Companion Volume to: AI前沿产业调研与南科大自动化成长战略白皮书（2026–2035）
"""
from pathlib import Path
from playwright.sync_api import sync_playwright

import cmu_charts
from styles import CSS

SCRIPT_DIR = Path(__file__).resolve().parent
HUB_DIR = SCRIPT_DIR.parent
PREVIEW_DIR = SCRIPT_DIR / "preview_cmu_pages"
OUT_HTML = SCRIPT_DIR / "cmu_report.html"
OUT_PDF = HUB_DIR / "skill" / "卡内基梅隆大学与AI前沿产业强相关研究生项目深度指南_2026.pdf"

EXTRA_CSS = """
.b-cmu { background: #B91C1C; }
.b-purple { background: #6D28D9; }
.card-accent-cmu { border-top: 2.8px solid #B91C1C; }
.text-cmu { color: #B91C1C; font-weight: 700; }
h2.cmu { border-left-color: #B91C1C; }
.cover-accent-stripe.cmu-stripe {
  background: linear-gradient(180deg, #B91C1C 0%, #D95D24 52%, #1D4ED8 100%);
}
"""


def page_chrome(sec_code: str, sec_name: str, page_num: int, total_pages: int = 10) -> tuple[str, str]:
    header = f"""
    <div class="page-header">
      <div class="ph-left">{sec_code} // {sec_name}</div>
      <div class="ph-right">卡内基梅隆大学（CMU）与AI前沿产业强相关研究生项目深度指南（2026）</div>
    </div>
    """
    footer = f"""
    <div class="page-footer">
      <div>COMPANION SPECIAL REPORT · 2026.11 · CARNEGIE MELLON UNIVERSITY × FRONTIER AI</div>
      <div class="pf-num">P.{page_num:02d} / {total_pages:02d}</div>
    </div>
    """
    return header, footer


def build_html() -> str:
    c1 = cmu_charts.svg_cmu_benchmark_and_org()
    c2 = cmu_charts.svg_program_positioning_map()
    c3 = cmu_charts.svg_ri_four_programs()
    c4 = cmu_charts.svg_selectivity_and_roi()
    c5 = cmu_charts.svg_24m_application_roadmap()

    pages = []

    # ==================== PAGE 1: COVER ====================
    pages.append("""
    <section class="page cover-page">
      <div class="cover-grid-bg"></div>
      <div class="cover-accent-stripe cmu-stripe"></div>
      <div class="cover-glow" style="background: radial-gradient(circle, rgba(185, 28, 28, 0.34) 0%, rgba(11, 19, 43, 0) 70%);"></div>
      <div class="cover-glow-2"></div>
      <div class="cover-inner">
        <div class="cover-top-meta">
          <div>COMPANION STRATEGIC REPORT // VOL. 2026.11 · CMU EDITION</div>
          <div class="cover-pill">FOR AI SYSTEMS · PHYSICAL AI · AGENT APPLICANTS</div>
        </div>

        <div class="cover-hero">
          <div class="cover-kicker">CARNEGIE MELLON UNIVERSITY · GRIFFIN SCS · CIT ENGINEERING · 2026 RIC</div>
          <h1 class="cover-title">
            卡内基梅隆大学（<span class="hl">CMU</span>）<br/>
            深度战略剖析与AI前沿产业<br/>
            强相关研究生项目全景指南
          </h1>
          <p class="cover-subtitle">
            无缝衔接《AI前沿产业调研与南科大自动化成长战略白皮书（2026–2035）》：全面拆解CMU在“AI内存与底层系统”、“物理AI与世界模型”、“前沿大模型与多智能体”三大高壁垒赛道及AI4S蓝海的15+核心硕博项目、王牌实验室、录取数据与ROI实证。
          </p>

          <div class="cover-pillars">
            <div class="cover-pillar">
              <div class="num">TRACK A // SCORE 9.4/10</div>
              <div class="ttl">AI系统与底层基础设施</div>
              <div class="desc">MSCS · ECE Systems · MCDS · AIE-ECE；聚焦陈天奇MLC、CALCM内存层级、Tim Dettmers量化与PDL存储。</div>
            </div>
            <div class="cover-pillar amber">
              <div class="num">TRACK B // SCORE 10.0/10 #1</div>
              <div class="ttl">物理AI与世界模型（王牌）</div>
              <div class="desc">RI（PhD/MSR/MRSD/MSCV）+ MechE；2026全新15万ft² Hazelwood Green RIC中心与Skild AI发源地。</div>
            </div>
            <div class="cover-pillar teal">
              <div class="num">TRACK C // SCORE 9.7/10</div>
              <div class="ttl">前沿大模型与多智能体</div>
              <div class="desc">MLD（MSML/PhD）+ LTI（MLT/MIIS/MSAII）+ MSAS（AI4S自主湿实验室）；OpenHands代码智能体策源地。</div>
            </div>
          </div>
        </div>

        <div class="cover-bottom">
          <div class="cover-stats">
            <div class="cover-stat"><div class="v">10.0</div><div class="l">物理AI/机器人全球满分</div></div>
            <div class="cover-stat"><div class="v">15+</div><div class="l">产业强相关硕博项目</div></div>
            <div class="cover-stat"><div class="v">15万ft²</div><div class="l">2026新启用RIC机器人中心</div></div>
            <div class="cover-stat"><div class="v">$140K+</div><div class="l">硕士起薪Base中位数</div></div>
          </div>
          <div class="cover-sign">
            <div><strong style="color:#FFFFFF;">核心衔接：</strong>南科大自动化（AIM）及硬核工科生申研作战蓝图</div>
            <div>发布时间：2026年11月 · 理性、硬核、实证</div>
          </div>
        </div>
      </div>
    </section>
    """)

    # ==================== PAGE 2: EXECUTIVE SUMMARY & CMU DNA ====================
    h, f = page_chrome("CHAPTER 01", "执行摘要与CMU学院全景基因", 2)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">INSTITUTIONAL DNA // WHY CARNEGIE MELLON LEADS THE PHYSICAL &amp; AGENTIC AI ERA</span>
          <h1>卡内基梅隆大学全景画像：全球最硬核的“AI全栈工程帝国”</h1>
        </div>
        <div class="tag">核心定位总览</div>
      </div>

      <p>在原白皮书《AI前沿产业调研与南科大自动化成长战略白皮书（2026–2035）》的全球12所美韩顶尖高校五维评估中，<strong>卡内基梅隆大学（Carnegie Mellon University, CMU）以物理AI与机器人10.0满分位列全球第一</strong>，并在大模型/Agent（9.7）、AI系统与内存（9.4）及产业直通度（9.5）全部稳居全球第一梯队。如果说Stanford代表硅谷资本与闭源叙事、MIT代表数理底层原研，那么CMU则以校训<strong>“My Heart is in the Work（我心于业）”</strong>铸就了全球独一无二的<strong>“硬核系统工程 + 实体硬件闭环 + 超细分硕博矩阵”</strong>。</p>

      <div class="grid-4" style="margin-bottom:2mm;">
        <div class="kpi-box" style="border-left-color:#B91C1C;">
          <div class="kpi-val">1979年</div>
          <div class="kpi-lbl">全球首个机器人研究所 (RI)</div>
          <div class="kpi-sub">独立建制47年，体量与细分覆盖度全球无出其右</div>
        </div>
        <div class="kpi-box">
          <div class="kpi-val">7大系所</div>
          <div class="kpi-lbl">Griffin 计算机科学学院</div>
          <div class="kpi-sub">CSD/RI/MLD/LTI/S3D/HCII/CBD，17个官方硕士项目</div>
        </div>
        <div class="kpi-box amber">
          <div class="kpi-val">2026.02</div>
          <div class="kpi-lbl">Hazelwood Green RIC启用</div>
          <div class="kpi-sub">15万ft²室内+1.5英亩户外测试场，RI与MechE联合入驻</div>
        </div>
        <div class="kpi-box teal">
          <div class="kpi-val">4年均薪#4</div>
          <div class="kpi-lbl">全美工程/CS回报率标杆</div>
          <div class="kpi-sub">ECE硕士89%就业、Base中位$14万；MSCS就业率93%</div>
        </div>
      </div>

      <div class="chart-wrap">
        {c1}
      </div>

      <h2 class="cmu">全书战略导航（10页深度拆解架构）</h2>
      <div class="grid-2">
        <div>
          <div class="toc-item"><div class="toc-num">01</div><div><div class="toc-title">CMU学院基因与双引擎拓扑</div><div class="toc-sub">Griffin SCS + CIT工学院 + 2026 RIC</div></div><div class="toc-pg">P.02</div></div>
          <div class="toc-item"><div class="toc-num">02</div><div><div class="toc-title">原白皮书三大赛道 × CMU项目总图谱</div><div class="toc-sub">12大硕博定位图与五大蓝海精准映射</div></div><div class="toc-pg">P.03</div></div>
          <div class="toc-item"><div class="toc-num">03</div><div><div class="toc-title">方向A：AI内存、编译与系统架构项目群</div><div class="toc-sub">MSCS/ECE/MCDS · 陈天奇/Dettmers/CALCM</div></div><div class="toc-pg">P.04</div></div>
          <div class="toc-item"><div class="toc-num">04</div><div><div class="toc-title">方向B（上）：RI四大王牌与2026 RIC</div><div class="toc-sub">PhD/MSR/MRSD/MSCV五维对比与实战</div></div><div class="toc-pg">P.05</div></div>
        </div>
        <div>
          <div class="toc-item"><div class="toc-num">05</div><div><div class="toc-title">方向B（下）：世界模型导师矩阵与MechE</div><div class="toc-sub">史冠亚/Pathak/Fragkiadaki · 跨院通道</div></div><div class="toc-pg">P.06</div></div>
          <div class="toc-item"><div class="toc-num">06</div><div><div class="toc-title">方向C：LTI/MLD大模型、Agent与AI4S</div><div class="toc-sub">MSML/MLT/MIIS/MSAII + MSAS湿实验室</div></div><div class="toc-pg">P.07</div></div>
          <div class="toc-item"><div class="toc-num">07</div><div><div class="toc-title">官方录取门槛、学费账单与5年ROI</div><div class="toc-sub">SCS录取率实证、匹兹堡成本与回本曲线</div></div><div class="toc-pg">P.08</div></div>
          <div class="toc-item"><div class="toc-num">08</div><div><div class="toc-title">南科大AIM申研作战手册与决策树</div><div class="toc-sub">多项目组合投递、RISS暑研与4类画像定校</div></div><div class="toc-pg">P.09–10</div></div>
        </div>
      </div>

      <div class="thesis-box" style="margin-top:2.2mm;">
        <strong>核心战略判断：</strong>对于南科大自动化（AIM）及所有硬核工科申请者，CMU之所以是“梦想池中的最优选”，不仅因为学术声望，更因为<strong>CMU将AI与机器人拆解成了颗粒度极细的15+独立硕士/博士项目</strong>——允许申请者在同一个网申系统内按“科研原研 / 全栈工程 / 硬件系统”进行精准组合卡位，最大化录取概率与职业杠杆。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 3: INDUSTRY-TO-CMU MASTER MAPPING ====================
    h, f = page_chrome("CHAPTER 02", "原白皮书产业赛道与CMU硕博项目总图谱", 3)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">STRATEGIC MAPPING // CONNECTING 2026–2035 AI TRACKS TO CMU GRADUATE PROGRAMS</span>
          <h1>原白皮书“三大核心赛道 + 五大蓝海”与CMU硕博项目精准映射</h1>
        </div>
        <div class="tag">全景项目矩阵</div>
      </div>

      <p>与大多数高校仅设笼统的“MS in CS/EE”不同，CMU围绕AI全产业链建立了高度垂直的研究生学位体系。下表与定位图将原白皮书中的<strong>方向A（AI内存与底层系统）、方向B（物理AI与世界模型）、方向C（前沿大模型与多智能体）</strong>以及<strong>2026–2035五大蓝海</strong>一一锚定至CMU具体学位项目。</p>

      <div class="chart-wrap">
        {c2}
      </div>

      <h2 class="blue">CMU 12大产业强相关旗舰研究生项目全景对照表（2026最新规格）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:14%;">项目简称 / 归属</th>
            <th style="width:12%;">对应原白皮书赛道</th>
            <th style="width:10%;">学制与性质</th>
            <th style="width:14%;">竞争烈度 / 规模</th>
            <th style="width:28%;">核心技术栈与课程基因</th>
            <th style="width:22%;">直接对接产业与代表雇主</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>PhD (RI/MLD/LTI/CSD/ECE)</strong></td>
            <td><span class="badge b-cmu">全赛道塔尖</span></td>
            <td>5–6年<br/>全奖原研</td>
            <td>极难 (3–6%)<br/>全额学费+津贴</td>
            <td>前沿架构原研、顶会一作（ISCA/RSS/NeurIPS）、独立课题主导</td>
            <td>前沿Lab科学家、教职、NVIDIA/Skild AI/DeepMind核心</td>
          </tr>
          <tr>
            <td><strong>MSCS</strong><br/><span class="small">SCS · CSD</span></td>
            <td><span class="badge b-us">方向A/C</span></td>
            <td>1.5–2年<br/>高度自由</td>
            <td>极难 (~5.2%)<br/>107 offers · Q170</td>
            <td>CS底层系统（15-418/712）、分布式、编译、ML理论自选组合</td>
            <td>NVIDIA/Anthropic/OpenAI/Meta Infra与核心SWE</td>
          </tr>
          <tr>
            <td><strong>MCDS (Systems)</strong><br/><span class="small">SCS · LTI主导</span></td>
            <td><span class="badge b-us">方向A/C</span></td>
            <td>16/20个月<br/>强系统工程</td>
            <td>很难 (~12.5%)<br/>140 offers</td>
            <td>分布式存储、云计算、大规模ML系统部署、高并发数据基建</td>
            <td>Databricks/AWS/Google/Snowflake/大模型推理Infra</td>
          </tr>
          <tr>
            <td><strong>ECE MS / AIE-ECE</strong><br/><span class="small">CIT · ECE</span></td>
            <td><span class="badge b-us">方向A核心</span><br/><span class="small">蓝海1/4</span></td>
            <td>1.5年 (97学分)<br/>软硬协同</td>
            <td>中等友好<br/>大盘~460人/届</td>
            <td>体系结构（18-742）、AI加速器/VLSI、内存层级、嵌入式AI</td>
            <td>NVIDIA/AMD/Apple Silicon/Qualcomm/SK海力士美研</td>
          </tr>
          <tr>
            <td><strong>MSR</strong><br/><span class="small">SCS · RI</span></td>
            <td><span class="badge b-cn">方向B核心</span><br/><span class="small">蓝海2</span></td>
            <td>2年<br/>强科研+论文</td>
            <td>较难 (~22%)<br/>91 offers · 需匹配导师</td>
            <td>强化学习、具身操作、3D感知、机器人动力学、强制硕士毕业论文</td>
            <td>CMU/Stanford/MIT转博第一跳板；Tesla/PI/Skild研发</td>
          </tr>
          <tr>
            <td><strong>MRSD</strong><br/><span class="small">SCS · RI</span></td>
            <td><span class="badge b-cn">方向B实战</span><br/><span class="small">蓝海2</span></td>
            <td>2年 (183学分)<br/>工程+商科</td>
            <td>中等 (~21%)<br/>72 offers</td>
            <td>全栈硬件集成、控制、感知、系统工程 + 跨年大型实机Capstone</td>
            <td>Boston Dynamics/Figure/Aurora/大疆/具身创业CTO</td>
          </tr>
          <tr>
            <td><strong>MSCV</strong><br/><span class="small">SCS · RI</span></td>
            <td><span class="badge b-cn">方向B视觉</span></td>
            <td>16个月<br/>工程+实战</td>
            <td>较难 (~19.8%)<br/>69 offers</td>
            <td>3D重建、神经渲染、视频世界模型、多模态视觉感知与部署</td>
            <td>Waymo/Tesla FSD/NVIDIA Cosmos/Apple Vision</td>
          </tr>
          <tr>
            <td><strong>MechE MS / AIE-ME</strong><br/><span class="small">CIT · MechE</span></td>
            <td><span class="badge b-cn">方向B+蓝海4</span></td>
            <td>1.5–2年<br/>控制+物理</td>
            <td>友好<br/>共享2026 RIC</td>
            <td>最优控制、机电一体化、热管理（AI液冷）、物理仿真与AI工程</td>
            <td>Tesla Optimus/Agility/NVIDIA液冷与物理仿真团队</td>
          </tr>
          <tr>
            <td><strong>MSML</strong><br/><span class="small">SCS · MLD</span></td>
            <td><span class="badge b-kr">方向C核心</span></td>
            <td>16个月<br/>理论+科研</td>
            <td>极难 (~14.1%)<br/>106 offers</td>
            <td>统计学习理论、深度RL、后训练对齐、可验证推理与AI安全</td>
            <td>OpenAI/Anthropic/DeepMind研究工程师 &amp; 顶校转博</td>
          </tr>
          <tr>
            <td><strong>MLT</strong><br/><span class="small">SCS · LTI</span></td>
            <td><span class="badge b-kr">方向C科研</span></td>
            <td>2年<br/>强科研+论文</td>
            <td>极难 (~8–10%)<br/>小规模精英</td>
            <td>大语言模型预训练/后训练、Code Agents、多智能体评测与安全</td>
            <td>LTI/顶校PhD直通车；Anthropic/All Hands AI科研岗</td>
          </tr>
          <tr>
            <td><strong>MIIS / MSAII</strong><br/><span class="small">SCS · LTI</span></td>
            <td><span class="badge b-kr">方向C工程</span><br/><span class="small">蓝海3</span></td>
            <td>16个月/2年<br/>系统+创新</td>
            <td>较难 (~15–16%)<br/>各~58–59 offers</td>
            <td>企业级Agentic OS、检索增强、多智能体编排、AI产品化Capstone</td>
            <td>OpenAI/Google/微软/企业级Agent独角兽核心架构师</td>
          </tr>
          <tr>
            <td><strong>MSAS (自动化科学)</strong><br/><span class="small">SCS · CBD</span></td>
            <td><span class="badge b-purple">蓝海5: AI4S</span></td>
            <td>2年<br/>交叉先锋</td>
            <td>蓝海友好<br/>全球首创学位</td>
            <td>主动学习(Active Learning) + 自动化湿实验室机器人 + 生物/材料发现</td>
            <td>Isomorphic Labs/Recursion/Emerald Cloud Lab</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 4: TRACK A DEEP DIVE ====================
    h, f = page_chrome("CHAPTER 03", "方向A深度拆解：AI内存系统与底层算力项目群", 4)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">TRACK A DEEP DIVE // AI MEMORY WALL, COMPILERS &amp; HETEROGENEOUS INFRASTRUCTURE</span>
          <h1>方向A：AI系统、内存架构与算力基础设施——CMU软硬协同王牌阵地</h1>
        </div>
        <div class="tag">方向A · 评分 9.4</div>
      </div>

      <p>原白皮书第一性原理指出：2026年后大模型与多智能体推理的70%+耗时被锁死在<strong>“AI内存墙（Memory Wall）”</strong>。CMU在这一赛道拥有极为罕见的<strong>“自底向上全栈穿透力”</strong>——从ECE的片上SRAM/DRAM/缓存微架构、PDL的分布式存储与KV Cache调度，到陈天奇、Zhihao Jia、Tim Dettmers主导的深度学习编译、算子融合与极限量化压缩，完整覆盖了原白皮书L0至L3四级存储剪刀差的全部技术节点。</p>

      <h2 class="blue">四大核心项目拆解：如何根据自身背景切入方向A？</h2>
      <div class="grid-2">
        <div class="card card-accent-us">
          <h3>1. CSD — MSCS / PhD in Computer Science</h3>
          <p class="small"><strong>定位：</strong>CMU系统方向的金字塔尖。MSCS无固定Track限制，学生可100%自由选修体系结构、分布式、编译与ML系统神课，且可直接进入Catalyst/PDL等顶组做科研。<strong>门槛：</strong>录取率约5.2%（107 offers），GRE Quant中位数170，偏好硬核CS/系统竞赛或开源贡献者。</p>
        </div>
        <div class="card card-accent-us">
          <h3>2. CIT — ECE MS / PhD &amp; MS AIE-ECE</h3>
          <p class="small"><strong>定位：</strong><strong>南科大自动化/EE/CS学生切入AI内存与硬件的最优通道！</strong>ECE覆盖Computer Architecture、VLSI、Hardware-Software Co-design；新增的<strong>MS AIE-ECE（3学期97学分）</strong>专为“算法+硬件平台联合设计”打造。2025届ECE硕士就业率89%，中位Base达<strong>$140,000</strong>。</p>
        </div>
        <div class="card card-accent-navy">
          <h3>3. SCS — MCDS (Systems Concentration)</h3>
          <p class="small"><strong>定位：</strong>工业界口碑爆棚的“大规模系统与AI基建收割机”。其Systems方向硬核训练分布式存储、云计算、大规模推理集群调度与高并发系统，每年发约140枚offer，毕业直通NVIDIA、Databricks、AWS、Meta/Google核心AI Infra团队。</p>
        </div>
        <div class="card card-accent-navy">
          <h3>4. CIT — INI (MSIN / MSIS)</h3>
          <p class="small"><strong>定位：</strong>信息网络研究所，侧重分布式网络通信、高速互连安全与底层操作系统，可跨选大量CSD/ECE系统神课。适合希望切入数据中心RDMA/高速互连、云原生AI集群与可信执行环境（TEE）的工程型申请者。</p>
        </div>
      </div>

      <h2 class="blue">方向A 全球顶级实验室、领军导师与“AI内存墙”直接映射</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:19%;">实验室 / 核心导师</th>
            <th style="width:14%;">所属院系</th>
            <th style="width:39%;">核心突破方向（与原白皮书L0–L3内存墙精准对应）</th>
            <th style="width:28%;">产业影响力与代表产出</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Catalyst / MLC</strong><br/>Tianqi Chen (陈天奇)</td>
            <td>CSD / MLD</td>
            <td>机器学习编译器、异构GPU/端侧自动算子融合（L0 SRAM优化）、统一推理引擎</td>
            <td>Apache TVM、MLC-LLM、XGBoost创始人；OctoAI(被NVIDIA收购)联合创始人</td>
          </tr>
          <tr>
            <td><strong>Tim Dettmers</strong><br/>内存高效深度学习组</td>
            <td>CSD / MLD</td>
            <td>极致低比特量化（4-bit/FP4）、显存压缩与消费级GPU训练推理（突破L1 HBM容量墙）</td>
            <td>QLoRA、bitsandbytes、LLM.int8()作者，全球开源量化生态奠基人之一</td>
          </tr>
          <tr>
            <td><strong>Zhihao Jia</strong><br/>高效AI系统组</td>
            <td>CSD</td>
            <td>分布式张量/流水线并行自动搜索、GPU超优化器（Mirage）与推测解码推理加速</td>
            <td>FlexFlow、Mirage、SpecInfer核心作者，与NVIDIA/字节/DeepSeek高度同频</td>
          </tr>
          <tr>
            <td><strong>CALCM 体系结构组</strong><br/>Nathan Beckmann<br/>Todd Mowry / D. Skarlatos</td>
            <td>CSD / ECE</td>
            <td>现代CPU/GPU片上缓存替换策略、DRAM/HBM内存层级调度、近存计算与安全内存架构</td>
            <td>ISCA/MICRO/ASPLOS常客；CMU曾孕育Onur Mutlu(SAFARI)内存学派深厚基因</td>
          </tr>
          <tr>
            <td><strong>PDL &amp; TheSys Lab</strong><br/>Gregory Ganger<br/>Rashmi Vinayak</td>
            <td>CSD / ECE</td>
            <td>大规模分布式存储、KV Cache分层缓存池化（L2/L3存储墙）、ML集群弹性容错调度</td>
            <td>FAST/OSDI/SOSP顶会霸主；深度合作Google/Meta/NVIDIA数据中心存储架构</td>
          </tr>
          <tr>
            <td><strong>ECE 硬件与加速器组</strong><br/>James Hoe / Ken Mai<br/>Diana Marculescu</td>
            <td>ECE (CIT)</td>
            <td>FPGA/ASIC领域专用AI加速器、存算一体电路、低功耗边缘AI芯片与软硬件协同设计</td>
            <td>直通NVIDIA架构组、Apple Silicon、AMD、Intel及顶尖芯片独角兽</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-top:1.5mm;">
        <div class="card">
          <h3>CMU 方向A “封神级”必修硬课清单</h3>
          <ul class="clean small">
            <li><strong>15-213/513 (CSAPP)：</strong>全球计算机系统启蒙圣经，建立Cache与内存直觉。</li>
            <li><strong>15-418/618 (Parallel Arch)：</strong>多核、GPU并行架构、访存局部性与Roofline优化。</li>
            <li><strong>10-414/714 (DL Systems，陈天奇)：</strong>从零手写GPU自动微分与深度学习框架Needle。</li>
            <li><strong>18-742 (Adv. Computer Arch) &amp; 15-712 (OS)：</strong>体系结构与分布式系统顶级研讨。</li>
          </ul>
        </div>
        <div class="card card-dark">
          <h3 style="color:#FDBA74;">战略洞察：为何ECE是南科大工科生的“黄金杠杆”？</h3>
          <p class="small">许多申请者只盯着录取率5%的MSCS，却忽视了CMU ECE的巨大红利：<strong>ECE允许跨选多门SCS（CSD/MLD）顶级系统课程</strong>，且导师阵容直接覆盖HBM/缓存/AI芯片/分布式存储。对于自动化、电子、计算机背景的本科生，以ECE MS或MS AIE-ECE作为主攻盘，既能规避纯CS的惨烈内卷，又能100%兑现原白皮书方向A（$20万–$33万+年包）的顶级产业通道。</p>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 5: TRACK B PART 1 - RI & 2026 RIC ====================
    h, f = page_chrome("CHAPTER 04", "方向B（上）：全球第一的机器人研究所RI与2026 RIC生态", 5)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">TRACK B DEEP DIVE (PART 1) // THE ROBOTICS INSTITUTE &amp; 2026 HAZELWOOD GREEN RIC</span>
          <h1>方向B（上）：物理AI全球圣殿——CMU机器人研究所（RI）全景剖析</h1>
        </div>
        <div class="tag">方向B · 全球满分 10.0</div>
      </div>

      <p>如果说全球人工智能的下半场是<strong>“物理AI（Physical AI）与具身智能”</strong>，那么CMU的<strong>机器人研究所（The Robotics Institute, RI）</strong>就是无可争议的“世界中心”。成立于1979年、隶属Griffin SCS学院的RI是全球历史最悠久、体量最庞大、学科最完整的机器人研究重镇——从人形机器人全身控制、灵巧手操作、3D世界模型到野外/地下/航天极端环境自主系统，几乎定义了一半以上的现代机器人学术与工程标准。</p>

      <div class="thesis-box amber">
        <strong>2026重磅里程碑——Hazelwood Green 机器人创新中心（RIC）正式启用（2026年2月27日）：</strong>CMU斥资超1亿美元、在匹兹堡旧钢厂遗址建成的<strong>150,000平方英尺（约1.4万㎡）LEED白金级超级机器人测试基地</strong>已于2026年初全面投入运行！内部配备5万ft²室内高挑空实验区、1.5英亩户外全地形测试场、6,000ft²无人机笼及跨学科湿实验室，由<strong>SCS(RI)与CIT(MechE)联合入驻</strong>，并迎来物理AI独角兽<strong>FieldAI</strong>成为首批入驻企业。配合原有的<strong>Mill 19</strong>与<strong>NREC（国家机器人工程中心）</strong>，CMU形成了从实验室算法到工业级实机部署的“零摩擦闭环”。
      </div>

      <div class="chart-wrap">
        {c3}
      </div>

      <h2>CMU RI 四大王牌硕博项目深度拆解与选型指南</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:14%;">项目名称</th>
            <th style="width:12%;">学制 / 学费</th>
            <th style="width:24%;">培养模式与核心特色</th>
            <th style="width:26%;">适合人群画像与优势</th>
            <th style="width:24%;">2026毕业去向与ROI</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>PhD in Robotics</strong><br/><span class="badge b-cmu">全球最高含金量</span></td>
            <td>5–6年<br/>全额免学费+<br/>~$4.5万/年津贴</td>
            <td>全球机器人界学术桂冠；高度自由的导师双向匹配，深度参与Skild/世界模型/人形控制前沿原研。</td>
            <td>已有RSS/CoRL/ICRA/CVPR顶会一作或顶级海外暑研强推、立志前沿Lab首席科学家或名校教职者。</td>
            <td>顶级教职、Skild AI / Physical Intelligence / Tesla Optimus / DeepMind Robotics核心科学家（起薪$28万–$45万+）。</td>
          </tr>
          <tr>
            <td><strong>MSR</strong><br/><span class="small">MS in Robotics</span><br/><span class="badge b-cn">科研王牌</span></td>
            <td>2年<br/>~$6.3万/年<br/><span class="small">部分可获RA减免</span></td>
            <td><strong>强科研导向+强制导师匹配+毕业论文</strong>。相当于“浓缩版2年PhD”，直接进RI顶组发顶会。每年约91枚offer（~22%）。</td>
            <td>本科有科研潜力但尚缺顶会一作的南科大AIM尖子！进可无缝转CMU/MIT/Stanford PhD，退可进一线算法研发。</td>
            <td>约45–55%继续攻读顶校PhD（含留校转博）；其余进入Tesla/Figure/Waymo/NVIDIA具身算法岗。</td>
          </tr>
          <tr>
            <td><strong>MRSD</strong><br/><span class="small">Robotic Systems Dev.</span><br/><span class="badge b-us">工程实战天花板</span></td>
            <td>2年 (183学分)<br/>2026-27学费<br/><strong>$67,000/年</strong></td>
            <td><strong>全球最硬核全栈机器人工程硕士！</strong>覆盖感知/规控/机电集成 + 商业管理课 + 连续两学期真实企业赞助的硬件Capstone大项目 + 强制暑期实习。</td>
            <td>工程动手极强、熟悉ROS2/C++/嵌入式/控制、志在快速进入中美顶级具身/机器人独角兽或硬科技创业者。</td>
            <td>北美/中国具身核心系统工程师（Boston Dynamics、Aurora、Figure、大疆、宇树/智元核心研发与架构师）。</td>
          </tr>
          <tr>
            <td><strong>MSCV</strong><br/><span class="small">MS in Computer Vision</span><br/><span class="badge b-kr">视觉与世界模型</span></td>
            <td>16个月<br/>~$6.5万/年<br/><span class="small">3学期+暑期实习</span></td>
            <td>聚焦3D计算机视觉、神经渲染、多模态大模型感知与视频世界模型，含团队实战Capstone，节奏紧凑高效。</td>
            <td>擅长视觉算法、3D重建、NeRF/3DGS与VLM感知、希望切入物理AI“眼睛与世界模型”层面的申请者。</td>
            <td>Tesla FSD、Waymo、NVIDIA Cosmos团队、Apple Vision、Meta Reality Labs视觉与感知主力。</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 6: TRACK B PART 2 - FACULTY & MECHE SYNERGY ====================
    h, f = page_chrome("CHAPTER 04", "方向B（下）：世界模型/人形控制导师矩阵与工学院协同", 6)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">TRACK B DEEP DIVE (PART 2) // HUMANOIDS, WORLD MODELS &amp; MECHE SYNERGY</span>
          <h1>方向B（下）：物理AI王牌导师图谱与MechE跨院系“不对称通道”</h1>
        </div>
        <div class="tag">导师图谱 + 跨院杠杆</div>
      </div>

      <p>申请CMU物理AI方向（尤其是PhD与MSR），<strong>“选对课题组与导师”比单纯看项目头衔更重要</strong>。以下精选2026年处于全球具身智能最前沿的CMU核心导师矩阵，涵盖人形全身控制、通用机器人基础模型、3D世界模型与灵巧操作、以及野外/安全自主系统四大子方向。</p>

      <h2>CMU 物理AI与世界模型核心领军导师矩阵（RI + MechE 2026精选）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:17%;">子方向赛道</th>
            <th style="width:22%;">旗舰导师与实验室</th>
            <th style="width:37%;">核心研究方向与2026产业映射</th>
            <th style="width:24%;">产业孵化与合作生态</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>通用机器人基础模型<br/>与人形全身控制</strong></td>
            <td><strong>Deepak Pathak</strong><br/><strong>Abhinav Gupta</strong><br/><strong>Guanya Shi (史冠亚)</strong><br/>(LeCAR Lab)</td>
            <td>通用具身大脑（Scalable Robot Foundation Models）、人形机器人Sim2Real全身敏捷控制、安全强化学习与极限运动规划。</td>
            <td>Deepak &amp; Abhinav联合创立估值数十亿美元的具身独角兽<strong>Skild AI</strong>；史冠亚为华人青年具身控制领军者。</td>
          </tr>
          <tr>
            <td><strong>3D世界模型与<br/>多模态具身推理</strong></td>
            <td><strong>Katerina Fragkiadaki</strong><br/><strong>Shubham Tulsiani</strong><br/><strong>Deva Ramanan</strong></td>
            <td>4D动态物理世界模型、3D场景理解与空间推理、视频生成驱动的具身策略（直接对标Cosmos/Genie/V-JEPA路线）。</td>
            <td>与NVIDIA、Google DeepMind、Meta FAIR深度联合发表，毕业生极受世界模型团队疯抢。</td>
          </tr>
          <tr>
            <td><strong>灵巧操作、触觉<br/>与柔性物体操控</strong></td>
            <td><strong>David Held</strong> (R-PAD)<br/><strong>Oliver Kroemer</strong> (IAM)<br/><strong>Nancy Pollard</strong><br/><strong>Zackory Erickson</strong></td>
            <td>灵巧手多指操作、柔性体（布料/线缆）操作、视触觉融合（Tactile Sensing）、医疗与护理机器人安全物理交互。</td>
            <td>直击原白皮书“物理AI最后一公里——灵巧操作与数据闭环”痛点，深度对接Figure/Physical Intelligence。</td>
          </tr>
          <tr>
            <td><strong>野外/低空自主<br/>与安全物理AI</strong></td>
            <td><strong>Sebastian Scherer</strong> (AirLab)<br/><strong>Howie Choset</strong> (Biorobotics)<br/><strong>Ding Zhao (赵鼎)</strong> (Safe AI, MechE)<br/><strong>Maxim Likhachev</strong></td>
            <td>复杂越野/地下/低空无人机自主导航、蛇形特种机器人、面向自动驾驶与具身机器人的可验证安全控制（Safe RL/MPC）。</td>
            <td>DARPA SubT冠军团队；直接对应原白皮书<strong>蓝海#2（工业与特种物理AI闭环）</strong>；NREC与RIC核心主力。</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-top:2mm;">
        <div class="card card-accent-cn">
          <h3>被严重低估的“黄金侧翼”：CIT 机械工程系 (MechE)</h3>
          <p class="small">许多申请者只盯着SCS下的RI，却忽略了CMU工学院的<strong>MechE（MS / PhD / MS AIE-ME）</strong>正迎来历史性红利：</p>
          <ul class="clean small">
            <li><strong>物理空间与RI合体：</strong>2026年启用的Hazelwood Green RIC中心，两大主入驻单位正是<strong>RI与MechE</strong>！</li>
            <li><strong>课程与导师完全打通：</strong>MechE研究生可直接选修RI王牌课，且可由RI与MechE双聘教授（如控制、机器人动力学、机电驱动、软体机器人专家）联合指导。</li>
            <li><strong>切入蓝海#4（AI能源与液冷热管理）：</strong>CMU MechE在微流道散热、相变液冷与数据中心热管理方向实力雄厚，精准契合原白皮书2026–2035“AI能源与极限热管理”4,200亿美元蓝海。</li>
          </ul>
        </div>
        <div class="card card-accent-navy">
          <h3>CMU 物理AI “必杀技”硬核课程矩阵</h3>
          <ul class="clean small">
            <li><strong>16-745 (Optimal Control &amp; RL)：</strong>Zac Manchester / 史冠亚级硬课，打通轨迹优化、MPC与现代深度强化学习——南科大自动化学生最爽的“降维打击课”。</li>
            <li><strong>16-831 (Intro to Robot Learning)：</strong>Deepak Pathak主讲，覆盖模仿学习、Diffusion Policy、VLA与Sim2Real最新顶会前沿。</li>
            <li><strong>16-833 (Robot Localization &amp; Mapping)：</strong>SLAM与因子图优化圣经。</li>
            <li><strong>16-720 (Computer Vision) &amp; 16-825 (Learning for 3D Vision)：</strong>构建具身3D空间几何与世界模型直觉。</li>
            <li><strong>16-681/682 (MRSD Project I &amp; II)：</strong>真实工业客户需求驱动的跨年硬核整机交付，简历含金量媲美一线大厂核心项目。</li>
          </ul>
        </div>
      </div>

      <div class="thesis-box" style="margin-top:2.2mm;">
        <strong>匹兹堡“Robotics Row”产业集群外溢效应：</strong>CMU周边3公里内聚集了<strong>Skild AI、Aurora（自动驾驶上市龙头）、FieldAI、Agility Robotics研发中心、Stack AV、Gecko Robotics、Caterpillar/Bosch/Meta/NVIDIA匹兹堡研发基地</strong>等超100家机器人与AI公司。研究生在读期间即可实现“上午在RIC调实机，下午赴Robotics Row面试/做工业Capstone”的高密度产业闭环。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 7: TRACK C & BLUE OCEAN #5 ====================
    h, f = page_chrome("CHAPTER 05", "方向C深度拆解：LTI/MLD大模型、多智能体与AI4S蓝海", 7)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">TRACK C &amp; BLUE OCEAN #5 // FRONTIER LLMS, MULTI-AGENT OS &amp; AUTONOMOUS SCIENCE</span>
          <h1>方向C：LTI与MLD——前沿大模型、RL后训练、多智能体与AI4S项目群</h1>
        </div>
        <div class="tag">方向C · 评分 9.7</div>
      </div>

      <p>在原白皮书方向C（前沿大模型与多智能体协作）的演进中，2026年的竞争已从“比拼预训练参数”全面转向<strong>“强化学习后训练（RLVR）、长程自主代码/科研智能体（Code/Research Agents）、严格评测基准与AI安全对齐”</strong>。CMU凭借全球首个独立的<strong>机器学习系（MLD）</strong>与<strong>语言技术研究所（LTI）</strong>，恰好站在这一范式转移的风暴眼——风靡全球开源社区的顶级自主编程智能体框架<strong>OpenHands（原OpenDevin / All Hands AI）</strong>正诞生于CMU LTI！</p>

      <h2 class="teal">CMU 方向C + 蓝海#5 五大核心项目精细对比</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:15%;">项目名称 / 归属</th>
            <th style="width:12%;">学制 / 录取</th>
            <th style="width:27%;">核心培养重心与课程特色</th>
            <th style="width:24%;">与原白皮书赛道/蓝海映射</th>
            <th style="width:22%;">典型职业去向</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>MSML / PhD ML</strong><br/><span class="small">SCS · MLD</span></td>
            <td>16个月 (MS)<br/>106 offers (~14%)<br/>Q: 168–170</td>
            <td>全球首个机器学习系王牌；极度强调数学/统计底层、强化学习、优化理论与安全鲁棒性，研究氛围极其浓厚。</td>
            <td><strong>方向C核心引擎：</strong>预训练Scaling、RL后训练、可验证推理与AI安全对齐。</td>
            <td>OpenAI / Anthropic / DeepMind研究科学家与工程师；顶校PhD。</td>
          </tr>
          <tr>
            <td><strong>MLT / PhD LTI</strong><br/><span class="small">SCS · LTI</span></td>
            <td>2年 (MLT)<br/>极精英小班<br/>强科研+论文</td>
            <td>LTI最硬核的研究型硕士，每位学生匹配顶级NLP/Agent导师并产出高水平论文，几乎等同于“2年制预科PhD”。</td>
            <td><strong>方向C科研塔尖：</strong>自主Code Agents、长程记忆、多智能体评测与对齐。</td>
            <td>LTI/Stanford/Berkeley直博跳板；前沿Lab Post-Training研究员。</td>
          </tr>
          <tr>
            <td><strong>MIIS</strong><br/><span class="small">SCS · LTI</span></td>
            <td>16个月<br/>58 offers (~16.5%)<br/>Q: 168–170</td>
            <td>偏向大规模智能信息系统、搜索/检索增强（RAG）、多模态推理与企业级Agent架构工程落地，含工业级Capstone。</td>
            <td><strong>蓝海#3（企业级Agentic OS）：</strong>高并发Agent编排、工具调用与评测基建。</td>
            <td>Google/Meta/微软/Anthropic应用AI架构师、头部Agent独角兽主力。</td>
          </tr>
          <tr>
            <td><strong>MSAII</strong><br/><span class="small">SCS · LTI</span></td>
            <td>2年<br/>59 offers (~15.2%)<br/>含暑期实习</td>
            <td>“AI技术 + 商业创新与系统交付”双轮驱动，培养能识别高价值AI场景、组建团队并端到端交付大型AI系统的技术领袖。</td>
            <td><strong>方向C工程+创业：</strong>垂直行业Agentic系统定义、商业闭环与产品架构。</td>
            <td>硅谷AI创业公司创始团队、大厂AI Tech Lead / Founding Engineer。</td>
          </tr>
          <tr>
            <td><strong>MSAS (自动化科学)</strong><br/><span class="small">SCS · CBD</span></td>
            <td>2年<br/>交叉蓝海<br/>全球首创学位</td>
            <td>深度融合机器学习主动实验设计（Active Learning）与实验室自动化机械臂，训练学生构建无人值守“自主湿实验室”。</td>
            <td><strong>蓝海#5（AI4S自主湿实验室）：</strong>2035年3,200亿美元终极高壁垒赛道！</td>
            <td>Isomorphic Labs、Recursion、Bio-AI独角兽、跨国药企AI4S核心团队。</td>
          </tr>
        </tbody>
      </table>

      <h2 class="teal" style="margin-top:2mm;">方向C 王牌导师矩阵：从OpenHands代码智能体到AI安全与RL后训练</h2>
      <div class="grid-3">
        <div class="card card-accent-kr">
          <h3>Agentic AI 与评测领袖</h3>
          <ul class="clean small">
            <li><strong>Graham Neubig (LTI)：</strong>OpenHands / All Hands AI联合创始人，SWE-agent与自主软件工程智能体全球领军人物。</li>
            <li><strong>Daniel Fried &amp; Yonatan Bisk：</strong>交互式具身语言智能体、多模态Grounded Agent先锋。</li>
            <li><strong>Tuomas Sandholm (CSD)：</strong>多智能体博弈论、谈判与不完全信息战略推理泰斗。</li>
          </ul>
        </div>
        <div class="card card-accent-kr">
          <h3>RL后训练与AI安全巨头</h3>
          <ul class="clean small">
            <li><strong>Zico Kolter (MLD系主任)：</strong>OpenAI董事会成员，AI安全、对抗鲁棒性与可验证对齐全球权威。</li>
            <li><strong>Aviral Kumar (MLD/CSD)：</strong>Offline RL与大模型强化学习后训练（Self-Correction/RLVR）新生代巨星。</li>
            <li><strong>Aditi Raghunathan：</strong>大模型可靠性、分布外泛化与推理鲁棒性。</li>
          </ul>
        </div>
        <div class="card card-accent-navy">
          <h3>高效大模型与理论基石</h3>
          <ul class="clean small">
            <li><strong>Emma Strubell (LTI)：</strong>绿色与高效大模型训练/推理、检索增强系统。</li>
            <li><strong>Ruslan Salakhutdinov &amp; Tom Mitchell：</strong>深度学习与机器学习奠基级大师。</li>
            <li><strong>核心硬课：</strong>11-711 (高级NLP)、11-785 (深度神经网络实战)、10-703 (深度RL)、10-715 (高级ML)。</li>
          </ul>
        </div>
      </div>

      <div class="thesis-box" style="margin-top:2mm;">
        <strong>自动化学生的跨界奇兵视角：</strong>不要以为LTI/MLD与自动化无关！2026年最前沿的<strong>“具身VLA + 长程规划Agent”</strong>与<strong>“AI4S自主湿实验室（MSAS）”</strong>，恰恰是<strong>控制/机器人（方向B）× 大模型/Agent（方向C）</strong>的交汇点。拥有南科大自动化+RL背景的申请者，在申请MSML、MLT（Bisk/Fried组）或MSAS时具备极高的稀缺辨识度。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 8: ADMISSIONS, TUITION & ROI ECONOMICS ====================
    h, f = page_chrome("CHAPTER 06", "录取门槛、真实学费账单与5年ROI财务实证", 8)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">ECONOMIC &amp; ADMISSIONS REALITY // SELECTIVITY, TUITION &amp; 5-YEAR CASH FLOW ROI</span>
          <h1>穿透滤镜：CMU官方录取门槛、2026学费账单与5年薪酬ROI实证</h1>
        </div>
        <div class="tag">财务与录取真相</div>
      </div>

      <p>理性战略决策必须建立在冷峻的数据与财务账本之上。基于<strong>CMU SCS官方硕士对比表（2025秋更新，涵盖17个项目共7,709份申请与1,146枚Offer，总录取率14.9%）</strong>、<strong>MRSD 2026–27官方学费标准</strong>以及<strong>CMU CPDC 2025届毕业生去向仪表盘</strong>，我们量化还原攻读CMU硕博的真实投入产出比。</p>

      <div class="chart-wrap">
        {c4}
      </div>

      <h2 class="cmu">2026–2027 CMU 硕博“全口径财务账本”与北美/回国回报对比</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:16%;">学位路径</th>
            <th style="width:20%;">总现金投入估算<br/>(学费 + 匹兹堡生活费)</th>
            <th style="width:22%;">毕业首年预期年总包<br/>(2026核心AI/具身/系统岗)</th>
            <th style="width:16%;">净回本周期</th>
            <th style="width:26%;">核心财务与身份杠杆解析</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>CMU 全奖 PhD</strong><br/><span class="small">RI/MLD/LTI/CSD/ECE</span></td>
            <td><strong>$0 学费</strong><br/>生活津贴 ~$4.4–4.8万/年<br/><span class="small">暑期大厂实习另赚$2.5–3.5万</span></td>
            <td><strong>美国：</strong>$26万–$45万+<br/><strong>中国：</strong>70–130万 RMB</td>
            <td><strong>0年 (就读即正现金流)</strong></td>
            <td>时间成本5–6年，但直接锁定美国顶Lab/教职/中国天才少年塔尖通道，长期财富与天花板最高。</td>
          </tr>
          <tr>
            <td><strong>自费2年制 MS</strong><br/><span class="small">MRSD/MSR/MCDS/MLT</span></td>
            <td>学费 ~$12.8–13.4万 (2年)<br/>生活费 ~$3.6–4.0万<br/><strong>合计 ~$16.5万 (≈119万RMB)</strong></td>
            <td><strong>美国：</strong>$18万–$28万<br/><span class="small">(Base $14–16.5万 + RSU/Sign-on)</span><br/><strong>中国：</strong>45–70万 RMB</td>
            <td><strong>留美：1.4–1.8年</strong><br/><strong>回国：3.2–4.2年</strong></td>
            <td>匹兹堡租房生活成本仅为硅谷/纽约的55%！2年制含强制/可选暑期实习，可赚回$2–3万现金并大概率拿Return Offer。</td>
          </tr>
          <tr>
            <td><strong>自费16个月 MS</strong><br/><span class="small">MSML/MSCV/MIIS/ECE</span></td>
            <td>学费 ~$9.5–10.5万 (3学期)<br/>生活费 ~$2.6–3.0万<br/><strong>合计 ~$12.5万 (≈90万RMB)</strong></td>
            <td><strong>美国：</strong>$18万–$26万<br/><span class="small">(ECE 2025中位Base $14万)</span><br/><strong>中国：</strong>42–65万 RMB</td>
            <td><strong>留美：1.1–1.5年</strong><br/><strong>回国：2.5–3.3年</strong></td>
            <td><strong>性价比最高！</strong>比2年制省去1学期学费+半年机会成本，同时仍完整享有3年STEM OPT美国合法工作权限。</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-top:1.8mm;">
        <div class="card card-accent-us">
          <h3>录取硬指标“真实水位线”（2026最新规律）</h3>
          <ul class="clean small">
            <li><strong>GPA：</strong>SCS王牌项目（MSCS/MSML/MLT）建议<strong>3.85+/4.0</strong>；RI（MSR/MRSD/MSCV）与ECE看重专业课与项目深度，<strong>3.65–3.8+</strong>配合硬核科研/工程极具竞争力。</li>
            <li><strong>GRE Quant：</strong>尽管部分项目设为Optional，但官方数据揭示残酷真相——MSCS录取者25–75th为<strong>170–170</strong>，MSML/MCDS/MSR/MIIS普遍为<strong>168–170</strong>，强烈建议考出Q169–170提交！</li>
            <li><strong>TOEFL：</strong>最低线通常100（单项25或口语22+），冲刺SCS建议<strong>105+</strong>。</li>
          </ul>
        </div>
        <div class="card card-accent-cn">
          <h3>“现金牛”误区澄清：CMU硕士到底值不值？</h3>
          <p class="small">坊间常质疑自费硕士的ROI，但CMU SCS/ECE的硬核度完全不同于“水硕”：<strong>① 课业强度全美公认第一</strong>（一门15-418或MRSD Capstone每周投入25+小时），北美大厂招聘官对CMU课程编号如数家珍；<strong>② 3年STEM OPT + 1.5年回本周期</strong>构成极佳的金融期权——哪怕3年后因H-1B抽签回国，手握“CMU名校+北美大厂/具身实战履历”，在深圳/北京仍是年包80–120万RMB的稀缺争抢对象。</p>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 9: SUSTECH AIM APPLICATION PLAYBOOK ====================
    h, f = page_chrome("CHAPTER 07", "南科大自动化及工科生CMU精准申研作战手册", 9)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">APPLICATION PLAYBOOK // TAILORED EXECUTION STRATEGY FOR SUSTECH AIM &amp; STEM UNDERGRADS</span>
          <h1>南科大自动化（AIM）冲刺CMU 24个月精准作战手册</h1>
        </div>
        <div class="tag">申研实战攻略</div>
      </div>

      <p>原白皮书明确指出：<strong>CMU是对南方科技大学本科生最为友好的美国Top 5 AI神校之一</strong>。南科大自动化与智能制造学院（AIM）的全英文授课体系、大二提前进组传统、以及毗邻深圳南山“15公里具身与硬科技硅谷”的地缘优势，天然契合CMU最看重的<strong>“动手实干 + 硬核科研 + 强英文表达”</strong>三大特质。</p>

      <div class="chart-wrap">
        {c5}
      </div>

      <h2 class="cmu">三大制胜战术：如何用“不对称杠杆”拿下CMU Offer？</h2>
      <div class="grid-3">
        <div class="card card-accent-cmu">
          <h3>战术一：巧用SCS“多项目组合投递”机制</h3>
          <p class="small">CMU SCS允许在<strong>同一网申系统内同时申请多个项目</strong>（每个附加项目仅收少量增项费），且各系独立审理互不干扰！切忌“单吊MSCS或单吊PhD”，应构建科学的三梯队组合：</p>
          <ul class="clean small">
            <li><strong>冲刺档（1–2个）：</strong>RI PhD / MLD PhD / MSCS / MSML</li>
            <li><strong>核心主攻档（2–3个）：</strong>MSR / MRSD / MCDS(Sys) / MLT / MIIS</li>
            <li><strong>高性价比稳妥档（1–2个）：</strong>CIT ECE MS / MS AIE-ECE / MechE MS</li>
          </ul>
        </div>
        <div class="card card-accent-cn">
          <h3>战术二：直击RISS暑研与RI/LTI精准套磁</h3>
          <p class="small"><strong>CMU RISS（Robotics Institute Summer Scholars）</strong>是全球含金量最高的本科机器人暑研项目之一（通常每年1月截止，面向国际生开放！）。</p>
          <ul class="clean small">
            <li><strong>双线并进：</strong>除网申RISS外，大三上（10–12月）直接向RI/LTI/ECE年轻活跃导师（如史冠亚、Deepak Pathak、Zhihao Jia、Tim Dettmers等组的博士后/教授）发精炼英文套磁信，附GitHub硬核代码库与1页PDF作品集。</li>
            <li><strong>南科大本土兜底：</strong>若未去成匹兹堡，大三暑期进<strong>大疆/华为/腾讯Robotics X/逐际动力/宇树</strong>做核心研发，对MRSD/MCDS/ECE同样极具杀伤力！</li>
          </ul>
        </div>
        <div class="card card-accent-us">
          <h3>战术三：把南科大AIM基因写进杀手级SOP</h3>
          <p class="small">CMU极其反感空泛鸡汤文书，最看重<strong>“具体解决过什么硬核工程/科研难题”</strong>：</p>
          <ul class="clean small">
            <li><strong>精准对接课程与实验室：</strong>SOP必须点名具体想进的CMU实验室（如RIC、LeCAR、Catalyst、TheSys）及想上的硬课编号（16-745/10-414/15-418）。</li>
            <li><strong>硬核代码与视频证据：</strong>申请MSR/MRSD/MSCV务必附上个人主页与<strong>YouTube/GitHub实机Demo视频链接</strong>（如Isaac Lab Sim2Real、手写Triton Kernel、自研机器人整机）。</li>
            <li><strong>强推组合：</strong>1封南科大科研导师强推 + 1封海外暑研/联培教授强推 + 1封顶级企业主管或硬课教授推荐信。</li>
          </ul>
        </div>
      </div>

      <h2 class="blue" style="margin-top:2mm;">南科大AIM本科先修课补强与CMU先修要求精准对齐表</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:18%;">目标CMU赛道</th>
            <th style="width:32%;">CMU核心审查的先修知识模块</th>
            <th style="width:28%;">南科大校内跨选/强化建议</th>
            <th style="width:22%;">简历最具杀伤力交付物</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>方向A：AI系统/内存</strong><br/>(MSCS/ECE/MCDS)</td>
            <td>计算机组成与体系结构、操作系统、数据结构与算法、并行计算/C++</td>
            <td>跨选CSE《操作系统》《计算机体系结构》《编译原理》；修满C++/Linux工程课</td>
            <td>Triton/CUDA算子优化库、vLLM/SGLang开源PR、系统顶会二作+</td>
          </tr>
          <tr>
            <td><strong>方向B：物理AI/机器人</strong><br/>(RI PhD/MSR/MRSD/MechE)</td>
            <td>线性代数、概率论、现代控制理论、机器人运动学/动力学、CV/RL</td>
            <td>打牢AIM《自动控制原理》《现代控制》《机电系统》+ 跨选CSE《机器学习》《CV》</td>
            <td>ICRA/IROS/CoRL论文、Isaac Lab人形控制视频、整机软硬集成Demo</td>
          </tr>
          <tr>
            <td><strong>方向C：大模型/Agent</strong><br/>(MSML/MLT/MIIS/MSAII)</td>
            <td>高等概率统计、凸优化、深度学习、NLP/大模型、软件工程</td>
            <td>修读数学系《数理统计》《最优化》+ CSE《深度学习》《NLP》</td>
            <td>NeurIPS/ACL/ICLR论文、OpenHands/verl开源贡献、评测基准项目</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 10: DECISION MATRIX & FINAL SYNTHESIS ====================
    h, f = page_chrome("CHAPTER 08", "终极选校定项目决策矩阵与十年战略结语", 10)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">FINAL DECISION MATRIX // ARCHETYPE MATCHING &amp; 90-DAY ACTION PROTOCOL</span>
          <h1>终极定项决策矩阵：四类画像的CMU最优解与90天启动清单</h1>
        </div>
        <div class="tag">终极战略收官</div>
      </div>

      <p>站在2026年底展望2030，选择CMU研究生项目绝不是盲目追逐“录取率最低的标签”，而是根据自身的<strong>财务预算、科研积累、职业终局（北美留美 vs 回国创业/大厂 vs 顶校读博）与技术天赋</strong>，选择杠杆率最高的精确切入点。</p>

      <h2 class="cmu">四类核心申请者画像的 CMU 终极项目组合决策矩阵</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:16%;">申请者核心画像</th>
            <th style="width:20%;">首选主攻项目组合</th>
            <th style="width:18%;">核心战略目标</th>
            <th style="width:24%;">核心比较优势与破局点</th>
            <th style="width:22%;">备选联申校 (衔接原白皮书)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>画像①：学术原研尖子</strong><br/><span class="small">GPA 3.85+ · 有顶会潜力 · 志在PhD/科学家</span></td>
            <td><strong>RI PhD / MLD PhD / LTI PhD</strong><br/>+ <strong>MSR / MLT</strong> (强科研硕士跳板)</td>
            <td>免学费全奖直博，或通过2年MSR/MLT发顶会后无缝转博，直通前沿Lab科学家。</td>
            <td>大二下提前进组，大三冲刺1篇ICRA/CoRL/NeurIPS投稿，并全力拿下CMU RISS或北美强推。</td>
            <td>Stanford / MIT / UC Berkeley / UCSD (苏昊/王小龙) / KAIST全奖</td>
          </tr>
          <tr>
            <td><strong>画像②：具身全栈工程师</strong><br/><span class="small">控制+硬件+代码极强 · 志在人形/机器人产业</span></td>
            <td><strong>MRSD (首选)</strong><br/>+ <strong>MSCV</strong><br/>+ <strong>MechE MS / AIE-ME</strong></td>
            <td>2年内借2026 RIC与Robotics Row生态完成全栈跃迁，直通Tesla/Figure/Skild/大疆/宇树核心。</td>
            <td>南科大AIM“控制+机电+算法”复合基因+深圳具身实习履历，打造无可挑剔的实机作品集。</td>
            <td>Georgia Tech (MS Robotics) / UMich Robotics / UCSD ISRC</td>
          </tr>
          <tr>
            <td><strong>画像③：AI系统与内存硬核派</strong><br/><span class="small">热衷底层性能/芯片/GPU/分布式存储</span></td>
            <td><strong>ECE MS (Systems)</strong><br/>+ <strong>MS AIE-ECE</strong><br/>+ <strong>MCDS (Systems)</strong> / MSCS</td>
            <td>卡位供需比0.15的AI内存与系统架构蓝海，直通NVIDIA/Anthropic Infra/华为/DeepSeek。</td>
            <td>手写CUDA/Triton Kernel、贡献vLLM/SGLang/Mooncake开源PR，用硬核GitHub直击痛点。</td>
            <td>UIUC (MSCS带全奖TA/RA) / UC Berkeley MEng / KAIST半导体</td>
          </tr>
          <tr>
            <td><strong>画像④：大模型与Agent架构师/AI4S先锋</strong><br/><span class="small">强产品嗅觉/跨学科思维</span></td>
            <td><strong>MIIS / MSAII</strong><br/>+ <strong>MSML</strong><br/>+ <strong>MSAS (AI4S湿实验室)</strong></td>
            <td>抢占企业级Agentic OS（蓝海#3）或AI4S自主实验（蓝海#5），直通硅谷AI独角兽或创业。</td>
            <td>构建带严格Benchmark评测的多智能体开源项目（基于OpenHands/MCP/verl），展现系统级抽象力。</td>
            <td>Stanford MSCS / Cornell Tech / Columbia / ETH Zürich</td>
          </tr>
        </tbody>
      </table>

      <h2 class="blue" style="margin-top:2.2mm;">即刻执行：面向CMU申请的“未来90天硬核启动清单”</h2>
      <div class="grid-3">
        <div class="card card-accent-us">
          <h3>第 1–30 天：定轨与对标</h3>
          <ul class="clean small">
            <li>对照本文P.03–P.07，锁定<strong>1条主赛道（A/B/C）+ 3个目标CMU项目</strong>（冲/主/稳）。</li>
            <li>精读目标项目官网2026-27 Handbook，列出全部先修课缺口并在下学期选课单补齐。</li>
            <li>建立个人<strong>GitHub + 英文技术主页</strong>，开始每周五微交付代码记录。</li>
          </ul>
        </div>
        <div class="card card-accent-cn">
          <h3>第 31–60 天：进组与硬核基建</h3>
          <ul class="clean small">
            <li>在南科大AIM/CSE/MEE锁定1位活跃导师正式进组，明确6个月内的可发表/可开源子课题。</li>
            <li>完成1门CMU同源公开神课核心Lab（如<strong>15-213 CSAPP / 10-414 Needle / 16-831 RL</strong>）并开源复现报告。</li>
            <li>启动TOEFL/GRE Quant 170摸底与节奏规划，拒绝大四临时抱佛脚。</li>
          </ul>
        </div>
        <div class="card card-accent-kr">
          <h3>第 61–90 天：导师雷达与暑期占位</h3>
          <ul class="clean small">
            <li>建立<strong>15位CMU目标导师跟踪表</strong>（追踪其2026最新arXiv论文与博士生主页）。</li>
            <li>精读其中3篇代表作并复现关键实验，为后续RISS申请或套磁信攒足“硬核敲门砖”。</li>
            <li>同步对接深圳南山具身/AI Infra一线团队暑期实习，实现学术与工业双保险。</li>
          </ul>
        </div>
      </div>

      <div class="card-dark" style="margin-top:2.8mm; padding:3.8mm 4.8mm; border-left: 4px solid #B91C1C;">
        <div style="font-family:'Noto Sans Mono CJK SC',monospace; font-size:7.6pt; color:#FDBA74; letter-spacing:0.1em; margin-bottom:1.5mm;">CLOSING MANIFESTO // MY HEART IS IN THE WORK</div>
        <h3 style="color:#FFFFFF; font-size:10.5pt; margin:0 0 1.8mm 0;">结语：以CMU为高能跃迁节点，打通2026–2035全球AI产业红利</h3>
        <p class="small" style="color:#E2E8F0; line-height:1.52; margin-bottom:0;">
          在AI内存墙、物理AI世界模型与多智能体协议重塑全球科技版图的黄金十年里，平庸的“调包与跟风”正在迅速贬值，而<strong>真正能把数学公式、系统代码与物理硬件拧成一股绳的硬核工程师与研究者</strong>，正在享有历史上前所未有的跨国议价权。卡内基梅隆大学用近半个世纪的积淀与2026年全新的Hazelwood Green RIC中心证明：一切伟大的技术浪潮，终究属于“心在实干（My Heart is in the Work）”的建造者。愿这份CMU专题指南与《AI前沿产业调研与南科大自动化成长战略白皮书》合璧，成为你穿透信息迷雾、跃迁至全球前沿阵地的精确导航仪！
        </p>
      </div>
      {f}
    </section>
    """)

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<title>卡内基梅隆大学（CMU）与AI前沿产业强相关研究生项目深度指南（2026）</title>
<style>
{CSS}
{EXTRA_CSS}
</style>
</head>
<body>
{''.join(pages)}
</body>
</html>
"""
    return html


def main():
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    html = build_html()
    OUT_HTML.write_text(html, encoding="utf-8")
    print(f"[OK] Wrote HTML ({len(html):,} bytes) -> {OUT_HTML}")

    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path="/usr/bin/google-chrome",
            args=["--no-sandbox", "--disable-gpu", "--font-render-hinting=none"]
        )
        page = browser.new_page(viewport={"width": 794, "height": 1123}, device_scale_factor=1.5)
        page.goto(f"file://{OUT_HTML}", wait_until="networkidle")
        page.wait_for_timeout(400)

        overflow_report = page.evaluate("""() => {
            const pages = Array.from(document.querySelectorAll('.page'));
            return pages.map((el, idx) => ({
                page: idx + 1,
                clientHeight: el.clientHeight,
                scrollHeight: el.scrollHeight,
                overflowPx: el.scrollHeight - el.clientHeight
            }));
        }""")
        print("=== PAGE OVERFLOW AUDIT ===")
        has_overflow = False
        for item in overflow_report:
            ok = item["overflowPx"] <= 1
            if not ok:
                has_overflow = True
            status = "OK" if ok else f"OVERFLOW +{item['overflowPx']}px!"
            print(f"  Page {item['page']:02d}: scroll={item['scrollHeight']} / client={item['clientHeight']} -> {status}")

        page.pdf(
            path=str(OUT_PDF),
            format="A4",
            print_background=True,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
            prefer_css_page_size=True,
        )
        print(f"[OK] Generated PDF -> {OUT_PDF} ({OUT_PDF.stat().st_size:,} bytes)")

        page_locs = page.locator(".page")
        count = page_locs.count()
        for i in range(count):
            png_path = PREVIEW_DIR / f"page_{i+1:02d}.png"
            page_locs.nth(i).screenshot(path=str(png_path))
        print(f"[OK] Rendered {count} preview PNGs in {PREVIEW_DIR}")

        browser.close()
        if has_overflow:
            print("[WARN] Some pages overflowed! Please adjust spacing.")


if __name__ == "__main__":
    main()
