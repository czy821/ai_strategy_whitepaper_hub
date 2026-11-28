# -*- coding: utf-8 -*-
"""
Build script for the 16-page Focused Whitepaper PDF:
物理AI与世界模型领域全景战略白皮书：产业格局、薪酬透视、全球名校实验室与硬核自学指南（2026–2035）
Uses headless Chrome/Edge (--print-to-pdf + --dump-dom overflow audit) and PyMuPDF for 150 DPI PNG QA.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import pai_wm_charts as pcharts
from styles import CSS

SCRATCH_DIR = Path(__file__).resolve().parent
ROOT_DIR = SCRATCH_DIR.parent
PREVIEW_DIR = ROOT_DIR / "preview_pages"
OUT_HTML = SCRATCH_DIR / "report_pai_wm.html"
DEFAULT_OUT_PDF = ROOT_DIR / "物理AI与世界模型领域产业薪资名校与自学全景白皮书_2026.pdf"
OUT_PDF = Path(os.environ.get("PAI_WM_OUT_PDF") or DEFAULT_OUT_PDF)


def _find_browser_executable(explicit_path: str | None = None) -> str | None:
    """Locate an installed Chromium-based browser across Windows, Linux, and macOS."""
    candidates: list[str] = []
    if explicit_path:
        candidates.append(explicit_path)
    if env_path := os.environ.get("WHITEPAPER_CHROME_PATH"):
        candidates.append(env_path)

    for cmd in ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge"):
        if found := shutil.which(cmd):
            candidates.append(found)

    os_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        "/usr/bin/google-chrome",
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    if local_app_data := os.environ.get("LOCALAPPDATA"):
        os_paths.append(str(Path(local_app_data) / "Google" / "Chrome" / "Application" / "chrome.exe"))

    candidates.extend(os_paths)
    for path in candidates:
        if path and Path(path).exists():
            return str(Path(path))
    return None


def page_chrome(sec_code: str, sec_name: str, page_num: int, total_pages: int = 16) -> tuple[str, str]:
    header = f"""
    <div class="page-header">
      <div class="ph-left">{sec_code} // {sec_name}</div>
      <div class="ph-right">物理AI与世界模型领域战略白皮书（2026–2035）</div>
    </div>
    """
    footer = f"""
    <div class="page-footer">
      <div>PHYSICAL AI &amp; WORLD MODELS INTELLIGENCE · 2026.11 · US / EU / CN / KR · SUSTECH AIM</div>
      <div class="pf-num">P.{page_num:02d} / {total_pages:02d}</div>
    </div>
    """
    return header, footer


def build_html() -> str:
    c1 = pcharts.svg_world_model_taxonomy()
    c2 = pcharts.svg_pai_wm_capital_and_tam()
    c3 = pcharts.svg_sim2real_world_model_loop()
    c4 = pcharts.svg_pai_wm_evolution_timeline()
    c5 = pcharts.svg_pai_salary_benchmarks()
    c6 = pcharts.svg_pai_comp_structure_ppp()
    c7 = pcharts.svg_global_pai_labs_heatmap()
    c8 = pcharts.svg_pai_self_study_tree()
    c9 = pcharts.svg_sustech_pai_gantt()

    pages: list[str] = []

    # ==================== PAGE 1: COVER ====================
    pages.append("""
    <section class="page cover-page">
      <div class="cover-grid-bg"></div>
      <div class="cover-accent-stripe"></div>
      <div class="cover-glow"></div>
      <div class="cover-glow-2"></div>
      <div class="cover-inner">
        <div class="cover-top-meta">
          <span>STRATEGIC WHITEPAPER // PHYSICAL AI &amp; WORLD MODELS</span>
          <span class="cover-pill">2026.11 BASELINE · 2035 HORIZON</span>
        </div>

        <div class="cover-hero">
          <div class="cover-kicker">INDUSTRY LANDSCAPE · COMPENSATION · GLOBAL LABS · SELF-STUDY ROADMAP</div>
          <h1 class="cover-title">
            物理AI与世界模型领域<br/>
            <span class="hl">产业、薪资、名校与自学</span><br/>
            全景战略白皮书
          </h1>
          <p class="cover-subtitle">
            系统剖析 NVIDIA Cosmos、DeepMind Genie、Yann LeCun JEPA/AMI Labs、World Labs 与 Physical Intelligence (π<sub>0</sub>) 构筑的世界模型与具身大脑产业版图，穿透中美韩欧真实薪酬分布、全球 12 大顶尖实验室选校指南与南科大自动化 30 个月硬核自学实战路线（2026–2035）。
          </p>

          <div class="cover-pillars">
            <div class="cover-pillar">
              <div class="num">PILLAR 01 // 产业与技术范式</div>
              <div class="ttl">世界模型 × 物理仿真 × VLA</div>
              <div class="desc">拆解隐空间预测(JEPA/TD-MPC2)与交互生成(Cosmos/Genie)双流派、$20B+大脑估值逻辑及中美韩量产分工。</div>
            </div>
            <div class="cover-pillar amber">
              <div class="num">PILLAR 02 // 薪酬实证穿透</div>
              <div class="ttl">中美韩三大岗位族总包对标</div>
              <div class="desc">基于Levels.fyi与2026校社招实证，穿透Figure/PI/NVIDIA/Tesla/Boston Dynamics与宇树/智元/银河通用真实回报。</div>
            </div>
            <div class="cover-pillar teal">
              <div class="num">PILLAR 03 // 名校与自学圣经</div>
              <div class="ttl">全球12大实验室 × 开源靶场</div>
              <div class="desc">深度评测Stanford/Berkeley/CMU/MIT/NYU/ETH/KAIST/清北实验室，配套CS285/Isaac Lab/Genesis/LeRobot实战树。</div>
            </div>
          </div>
        </div>

        <div class="cover-bottom">
          <div class="cover-stats">
            <div class="cover-stat"><div class="v">04</div><div class="l">物理AI核心层级</div></div>
            <div class="cover-stat"><div class="v">09</div><div class="l">全矢量工程图表</div></div>
            <div class="cover-stat"><div class="v">12+</div><div class="l">美欧韩中顶尖实验室</div></div>
            <div class="cover-stat"><div class="v">2035</div><div class="l">十年技术与职业视窗</div></div>
          </div>
          <div class="cover-sign">
            <div><strong style="color:#FFFFFF;">面向读者：</strong>南方科技大学 自动化与智能制造学院 (AIM) 本科生及具身智能研究者</div>
            <div>发布日期：2026年11月 · 理性、实证、硬核可执行</div>
          </div>
        </div>
      </div>
    </section>
    """)

    # ==================== PAGE 2: EXECUTIVE SUMMARY & TOC ====================
    h, f = page_chrome("OVERVIEW", "执行摘要与全书导航", 2)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">EXECUTIVE SUMMARY // FROM TEXT TOKENS TO PHYSICAL INTELLIGENCE</span>
          <h1>执行摘要：当AI从屏幕走向三维物理世界，人才如何精准卡位？</h1>
        </div>
        <div class="tag">核心战略总览</div>
      </div>

      <div class="thesis-box">
        <strong>核心战略判断：</strong>2026年全球AI资本与学术前沿正完成从“纯文本大模型”向<strong>“物理AI（Physical AI）与世界模型（World Models）”</strong>的历史性跃迁。大语言模型擅长符号推理，却缺乏对重力、三维几何、碰撞接触与物理因果的内生直觉；世界模型通过隐空间预测（JEPA/Dreamer）与高保真交互仿真（Cosmos/Genie/Genesis），将昂贵的真机试错压缩进GPU算力内部，催生出估值直逼$20B–$39B的通用“机器人大脑”与具身整机巨头，也让兼具<strong>控制论、仿真强化学习与VLA/世界模型</strong>的复合人才成为未来十年最稀缺标的。
      </div>

      <div class="grid-4" style="margin: 2mm 0 2.8mm 0;">
        <div class="kpi-box">
          <div class="kpi-val">$14B–$39B</div>
          <div class="kpi-lbl">美系头部独角兽估值跃迁</div>
          <div class="kpi-sub">Figure($39B)、Physical Intelligence(冲刺$20B)、Skild($14B)、AMD拟$8.2B收购World Labs。</div>
        </div>
        <div class="kpi-box teal">
          <div class="kpi-val">$28–56万</div>
          <div class="kpi-lbl">美系资深WAM/VLA总包</div>
          <div class="kpi-sub">机器人学习/世界模型岗位较普通SWE溢价25%–45%，头部叠加高额股权。</div>
        </div>
        <div class="kpi-box amber">
          <div class="kpi-val">25–100万+</div>
          <div class="kpi-lbl">国内具身算法校招爆发</div>
          <div class="kpi-sub">2026量产元年下，宇树/智元/银河通用应届硕博常规25–45万，顶博破百万。</div>
        </div>
        <div class="kpi-box navy">
          <div class="kpi-val">12大实验室</div>
          <div class="kpi-lbl">美欧韩中顶尖学术坐标</div>
          <div class="kpi-sub">Stanford SAIL、Berkeley BAIR、CMU RI、MIT、NYU、ETH RSL、KAIST与清北全景拆解。</div>
        </div>
      </div>

      <h2 class="blue">白皮书结构导航（TABLE OF CONTENTS — 聚焦产业、薪资、名校、自学）</h2>
      <div class="card" style="padding: 1.8mm 4mm;">
        <div class="toc-item">
          <div class="toc-num">CH.01</div>
          <div>
            <div class="toc-title">产业全景：物理AI与世界模型技术谱系、百亿美元资本格局与2035演进路径</div>
            <div class="toc-sub">JEPA隐空间 vs 生成式世界模型 · World Labs/AMI Labs/PI/Skild/智元/银河通用锚点 · Sim2Real数据飞轮 · 中美韩三角竞合</div>
          </div>
          <div class="toc-pg">P.03 – P.06</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">CH.02</div>
          <div>
            <div class="toc-title">薪酬透视：2026中美韩物理AI三大岗位族总包、股权机制与PPP购买力实证</div>
            <div class="toc-sub">Levels.fyi与中美韩头部企业锚点（Figure/PI/NVIDIA/Tesla/Boston Dynamics/宇树/智元/银河/现代三星）· 税后PPP真实差距</div>
          </div>
          <div class="toc-pg">P.07 – P.08</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">CH.03</div>
          <div>
            <div class="toc-title">名校矩阵：美、欧(ETH/MPI)、韩(KAIST/SNU)与中国顶尖具身与世界模型实验室调研</div>
            <div class="toc-sub">Stanford/Berkeley/CMU/MIT/NYU导师组全览 · 全球12大实验室五维热力图 · 四大升学路径ROI决策树与PI套磁模板</div>
          </div>
          <div class="toc-pg">P.09 – P.11</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">CH.04</div>
          <div>
            <div class="toc-title">自学圣经：全球神课、经典教材、顶会论文、开源仿真/VLA工具树与南科大AIM路线</div>
            <div class="toc-sub">CS285/CS224R/MIT 6.8200/NYU DL精选 · MuJoCo MJX/Genesis/Isaac Lab/DreamerV3/TD-MPC2/LeRobot/SO-ARM100 · 30个月甘特图</div>
          </div>
          <div class="toc-pg">P.12 – P.14</div>
        </div>
        <div class="toc-item" style="border-bottom:none;">
          <div class="toc-num">CH.05</div>
          <div>
            <div class="toc-title">黄金实战项目蓝图与2026–2035战略风险对冲</div>
            <div class="toc-sub">四大零真机至低成本实体机械臂项目Blueprint · 新手低ROI避坑清单 · 未来十年五大结构性跃迁与行动指令</div>
          </div>
          <div class="toc-pg">P.15 – P.16</div>
        </div>
      </div>

      <div class="thesis-box amber" style="margin-top:2.5mm;">
        <strong>阅读与使用建议：</strong>若你正在评估具身智能/世界模型长期行业回报与细分赛道，请精读 <strong>CH.01–CH.02（P.03–P.08）</strong>；若你计划申请美欧韩硕博或国内直博，重点对照 <strong>CH.03（P.09–P.11）</strong> 锁定靶向课题组；若你今晚就要搭环境写代码，请直接翻到 <strong>CH.04–CH.05（P.12–P.15）</strong> 按开源工具树打卡。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 3: CH01 INDUSTRY PART 1 - FIRST PRINCIPLES & TAXONOMY ====================
    h, f = page_chrome("CHAPTER 01", "产业篇 (1/4)：物理AI与世界模型第一性原理与技术谱系", 3)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 01 // FIRST PRINCIPLES &amp; TAXONOMY OF WORLD MODELS</span>
          <h1>物理AI与世界模型第一性原理：从“预测下一个词”到“推演物理因果”</h1>
        </div>
        <div class="tag">技术谱系拆解</div>
      </div>

      <p>大语言模型在互联网文本上证明了“规模定律”，但在工厂装配、柔性物体操作与复杂道路驾驶中却频频失效——根本原因在于二维文本与静态图像无法编码<strong>重力、刚柔接触碰撞、遮挡持久性及反事实动作因果</strong>。<strong>世界模型（World Models）</strong>通过学习状态转移规律 <span class="mono">s<sub>t+1</sub> = f(s<sub>t</sub>, a<sub>t</sub>)</span>，让物理AI在执行真实动作前先在“脑内仿真推演”，彻底打破机器人真实交互数据的采集瓶颈。</p>

      <div class="chart-wrap">
        {c1}
      </div>

      <h2 class="blue">2026年世界模型与具身决策四大核心技术流派横向对标</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:19%;">技术流派</th>
            <th style="width:27%;">代表模型与机构</th>
            <th style="width:28%;">核心数学与工程机制</th>
            <th style="width:26%;">产业优势与当前瓶颈</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>1. 隐空间预测模型<br/>(JEPA / MBRL派)</strong></td>
            <td><strong>AMI Labs</strong> (LeCun)<br/>Meta <strong>V-JEPA 2</strong><br/><strong>DreamerV3 / TD-MPC2</strong></td>
            <td>丢弃无关背景像素重建，在连续抽象隐空间预测未来状态表征，结合MPC轨迹优化或想象Rollout训练策略</td>
            <td>算力效率极高、Zero-Shot物理规划强；挑战在于隐空间长程不坍缩与多模态语义对齐</td>
          </tr>
          <tr>
            <td><strong>2. 交互式视频/3D世界模型</strong></td>
            <td><strong>NVIDIA Cosmos</strong><br/>DeepMind <strong>Genie 3/4</strong><br/><strong>World Labs (Marble)</strong> / Wayve GAIA</td>
            <td>以动作/相机轨迹为条件生成高帧率、物理几何一致的3D场景与视频流，充当可交互虚拟沙盒与合成数据引擎</td>
            <td>可直接输出长尾边缘Corner Case视频数据；瓶颈在于高频闭环实时延迟与物理守恒幻觉控制</td>
          </tr>
          <tr>
            <td><strong>3. 视觉-语言-动作大模型 (VLA)</strong></td>
            <td>Physical Intelligence <strong>π<sub>0</sub> / π<sub>0.5</sub></strong><br/>Figure <strong>Helix</strong> · <strong>OpenVLA</strong><br/>NVIDIA <strong>GR00T</strong></td>
            <td>以预训练VLM为语义骨干，接入流匹配（Flow Matching）或扩散动作头输出高维连续控制动作块</td>
            <td>跨任务指令泛化强，是当前整机厂商业化主力；短板在于缺乏显式长程物理后果预测</td>
          </tr>
          <tr>
            <td><strong>4. 融合态：世界动作模型 (WAM)</strong></td>
            <td>2026前沿收敛方向<br/>(Cosmos+GR00T / 银河星脑 / Skild Brain)</td>
            <td>将“未来状态预测（World Modeling）”与“动作生成（Action Decoding）”统一在同一扩散或自回归骨干内联合训练</td>
            <td><strong>公认终局形态</strong>：既能“看懂指令并动手”，又能“预判动作后的物理反馈”</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 4: CH01 INDUSTRY PART 2 - CAPITAL, VALUATIONS & 2035 TAM ====================
    h, f = page_chrome("CHAPTER 01", "产业篇 (2/4)：全球资本格局、百亿美元估值锚点与2035赛道规模", 4)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 01 // CAPITAL LANDSCAPE, VALUATIONS &amp; 2035 MARKET TAM</span>
          <h1>百亿美元估值竞赛：为什么纯软件“通用大脑”与“空间世界模型”估值暴涨？</h1>
        </div>
        <div class="tag">资本与赛道规模</div>
      </div>

      <p>2026年是物理AI资本格局分化的关键一年：一级市场不再为单纯能走两步的Demo硬件买单，而是将天量资金砸向两类具备平台级垄断潜力的资产——<strong>跨本体通用具身大脑（VLA/WAM）</strong>与<strong>空间/物理世界模型基础设施</strong>，同时在国内形成跨越“200亿人民币估值俱乐部”的头部整机集中效应。</p>

      <div class="chart-wrap">
        {c2}
      </div>

      <h2 class="blue">2026产业价值分配的三大结构性规律</h2>
      <div class="grid-3" style="margin-top:1.5mm;">
        <div class="card card-accent-us">
          <h3>规律 1：通用“大脑”享最高软件估值乘数</h3>
          <p class="small"><strong>Physical Intelligence</strong> 累计融资超$20B级别资本加持、估值冲刺<strong>$20B</strong>；<strong>Skild AI</strong> 2026年1月完成$1.4B C轮融资、估值跃至<strong>$14B</strong>。原因在于通用“大脑”模型边际复制成本近乎为零，可跨人形、四足、工业机械臂授权收费。</p>
        </div>
        <div class="card card-accent-eu">
          <h3>规律 2：世界模型成为芯片巨头的必争战略并购标的</h3>
          <p class="small">Fei-Fei Li 创立的 <strong>World Labs</strong> 2026年2月融资$1B（估值$5B），9月即获 <strong>AMD 以$8.2B全股票协议收购</strong>；Yann LeCun 离开Meta创立的 <strong>AMI Labs</strong> 3月斩获$1.03B欧洲史上最大种子轮（投后$4.53B）。算力巨头正争抢物理世界抽象入口。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>规律 3：中国迈入“万台量产与资本分化元年”</h3>
          <p class="small">2026年8月<strong>宇树科技</strong>登陆科创板成为A股标杆；<strong>智元机器人</strong>估值跃至约<strong>500亿RMB</strong>并启动赴港IPO；<strong>银河通用</strong>累计融资超75亿RMB、估值跨过<strong>200亿RMB</strong>并在宁德时代与药店零售批量交付。纯PPT团队加速出清。</p>
        </div>
      </div>

      <div class="thesis-box amber" style="margin-top:2.4mm;">
        <strong>“卖铲子”超级引擎——NVIDIA 物理AI生态：</strong>无论最终哪家整机或VLA大脑胜出，<strong>NVIDIA</strong> 通过“云端Cosmos世界模型 + Isaac Lab仿真 + 端侧Jetson Thor算力平台”构筑全栈收税底座，2026年物理AI相关年化营收已迈向 <strong>$25B+</strong> 量级。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 5: CH01 INDUSTRY PART 3 - CLOSED LOOP & TRI-POLAR COMPETITION ====================
    h, f = page_chrome("CHAPTER 01", "产业篇 (3/4)：世界模型×仿真数据飞轮与中美韩三角竞合", 5)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 01 // DATA FLYWHEEL ARCHITECTURE &amp; US-CN-KR TRI-POLAR COMPETITION</span>
          <h1>世界模型×GPU仿真×VLA数据飞轮，与中美韩物理AI三角错位格局</h1>
        </div>
        <div class="tag">工程闭环与国别分工</div>
      </div>

      <p>物理AI面临的最大工程难题是“真实世界交互数据太慢、太贵、易损坏硬件”。2026年领先团队已将研发范式重构为<strong>“世界模型生成长尾场景 → GPU万倍并行物理仿真 → VLA/隐空间策略训练 → 端侧量化部署与失败回流”</strong>的闭环数据飞轮。</p>

      <div class="chart-wrap">
        {c3}
      </div>

      <h2 class="blue">全球物理AI与世界模型“中美韩非对称三角格局”</h2>
      <div class="grid-3">
        <div class="card card-accent-us">
          <h3><span class="badge b-us">US</span> 美国：基础模型与芯片栈霸权</h3>
          <ul class="clean small">
            <li><strong>核心资产：</strong>垄断<strong>Cosmos / Genie / JEPA / World Labs</strong>等世界模型底座，以及<strong>PI (π<sub>0</sub>) / Skild / Figure Helix</strong>等通用具身算法。</li>
            <li><strong>算力工具链：</strong>掌控Isaac Lab、MuJoCo MJX、Jetson Thor端侧芯片与云端GPU训练集群。</li>
            <li><strong>人才需求：</strong>极度渴求WAM/VLA原研科学家、可微仿真与RL核心架构师。</li>
          </ul>
        </div>
        <div class="card card-accent-cn">
          <h3><span class="badge b-cn">CN</span> 中国：全球供应链与量产落地极</h3>
          <ul class="clean small">
            <li><strong>核心资产：</strong>掌控全球70%+执行器、行星滚柱丝杠、灵巧手与传感器产业链，实现<strong>宇树G1</strong>万元美金级成本突破。</li>
            <li><strong>商业场景：</strong>智元、银河通用、比亚迪/华为具身集群深度扎根3C电子、汽车总装、锂电与智慧零售真实产线。</li>
            <li><strong>人才需求：</strong>急缺“懂仿真Sim2Real + 懂全身运控 + 能做真机闭环交付”的复合工程师。</li>
          </ul>
        </div>
        <div class="card card-accent-kr">
          <h3><span class="badge b-kr">KR</span> 韩国：财阀工厂垂直闭环生态</h3>
          <ul class="clean small">
            <li><strong>核心资产：</strong><strong>现代汽车 + Boston Dynamics</strong>（电动Atlas直插汽车制造产线）与<strong>三星 + Rainbow Robotics</strong>（半导体晶圆厂自动化）。</li>
            <li><strong>独特优势：</strong>结合HBM高带宽存储优势与顶级机电制造，走“自有工厂直接消化产能”路径。</li>
            <li><strong>人才需求：</strong>KAIST/SNU产学研通道稳固，偏好扎实控制理论与感知融合工程师。</li>
          </ul>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 6: CH01 INDUSTRY PART 4 - TIMELINE & COMPANY MATRIX ====================
    h, f = page_chrome("CHAPTER 01", "产业篇 (4/4)：2026–2035技术演进与全球核心公司矩阵", 6)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 01 // 2026–2035 ROADMAP &amp; BENCHMARK COMPANY MATRIX</span>
          <h1>未来十年物理AI与世界模型技术演进图谱，及全球八大标杆企业实景矩阵</h1>
        </div>
        <div class="tag">技术演进与标杆企</div>
      </div>

      <div class="chart-wrap">
        {c4}
      </div>

      <h2 class="blue">全球物理AI与世界模型八大标杆玩家深度档案（2026实证快照）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:19%;">企业 / 机构</th>
            <th style="width:23%;">核心技术路线与代表产品</th>
            <th style="width:25%;">2026关键商业/资本里程碑</th>
            <th style="width:33%;">核心用人画像与应届/博士切入点</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="badge b-us">US</span> <strong>Physical Intelligence</strong></td>
            <td>通用具身VLA底座模型 <span class="mono">π<sub>0</sub> / π<sub>0.5</sub></span>，跨硬件流匹配动作策略</td>
            <td>累计融资超$2B，拟以近<strong>$20B估值</strong>再融$1B，软件大脑估值第一梯队</td>
            <td>CoRL/RSS/ICLR顶会一作，极看重跨本体泛化数据管线与大规模VLA训练工程能力</td>
          </tr>
          <tr>
            <td><span class="badge b-us">US</span> <strong>Skild AI</strong></td>
            <td>Omni-bodied“全能通用脑”，兼容双足/四足/机械臂</td>
            <td>2026年1月完成软银/英伟达领投$1.4B C轮，<strong>估值$14B</strong></td>
            <td>偏好大规模仿真RL、Sim2Real鲁棒性及非结构化复杂环境操作人才</td>
          </tr>
          <tr>
            <td><span class="badge b-us">US</span> <strong>Figure AI</strong></td>
            <td>自研人形整机(Figure 02/03) + <strong>Helix</strong>端到端VLA系统</td>
            <td>C轮后估值达<strong>$39B</strong>，落地宝马汽车产线多班次工业作业</td>
            <td>全栈软硬件协同：C++实时控制、触觉/视觉VLA部署与高并发车队调度</td>
          </tr>
          <tr>
            <td><span class="badge b-eu">EU</span> <strong>AMI Labs / World Labs</strong></td>
            <td>AMI(LeCun): <strong>JEPA</strong>隐空间世界模型；World Labs: 3D空间模型<strong>Marble</strong></td>
            <td>AMI种子轮$1.03B(<strong>$4.53B</strong>)；AMD 2026.09拟以<strong>$8.2B</strong>收购World Labs</td>
            <td>自监督表征学习、3D高斯泼溅/隐式几何、视频世界生成与物理约束建模</td>
          </tr>
          <tr>
            <td><span class="badge b-eu">UK</span> <strong>Wayve</strong></td>
            <td>自动驾驶具身AI与<strong>GAIA</strong>驾驶世界模型</td>
            <td>2026年2月完成$1.2B D轮（含里程碑达$1.5B），投后<strong>$8.6B</strong></td>
            <td>端到端驾驶策略、Action-Conditioned生成式长尾仿真与车载端侧推理</td>
          </tr>
          <tr>
            <td><span class="badge b-us">US</span> <strong>NVIDIA (Cosmos/Isaac)</strong></td>
            <td><strong>Cosmos</strong>世界基础模型 + <strong>Isaac Lab</strong> + <strong>GR00T</strong> + Jetson Thor</td>
            <td>物理AI相关收入迈向<strong>$25B+</strong>年化规模，成为行业标准底层基础设施</td>
            <td>GPU并行物理仿真内核(PhysX/Warp)、合成数据管线与TensorRT边缘部署</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">CN</span> <strong>宇树 / 智元机器人</strong></td>
            <td>宇树(H1/H2/G1全栈运控)；智元(灵渠OS+全系列具身整机)</td>
            <td>宇树2026.08登陆A股科创板；智元估值约<strong>500亿RMB</strong>启动赴港IPO</td>
            <td>强化学习双足运控、ROS2/C++实时中间件、多模态数据采集与工业产线集成</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">CN</span> <strong>银河通用 (Galbot)</strong></td>
            <td><strong>AstraBrain银河星脑</strong> + 合成仿真闭环 + Galbot G1/S1</td>
            <td>2026.03再融25亿(累计超75亿)，估值破<strong>200亿RMB</strong>，批量进驻宁德时代</td>
            <td>“具身领航者计划”：仿真合成数据、灵巧手抓取、VLA后训练与真实工业部署</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 7: CH02 COMPENSATION PART 1 ====================
    h, f = page_chrome("CHAPTER 02", "薪资篇 (1/2)：2026中美韩物理AI与世界模型三大岗位族实证", 7)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 02 // GLOBAL COMPENSATION BENCHMARKS (US / CN / KR)</span>
          <h1>2026 中美韩物理AI与世界模型薪酬实证：三大岗位族总包全景</h1>
        </div>
        <div class="tag">全球薪酬对照</div>
      </div>

      <p>与传统软件或通用LLM应用岗相比，2026年具备<strong>物理AI、世界模型与Sim2Real闭环经验</strong>的工程师享受 <strong>25%–45% 的结构性薪资溢价</strong>。按汇率 <span class="mono">1 USD ≈ 7.2 CNY ≈ 1,400 KRW</span> 口径，下表对齐了美、中、韩三地核心岗位族真实总包中位数。</p>

      <div class="chart-wrap">
        {c5}
      </div>

      <h2 class="blue">2026 中美韩标杆企业公开与实证薪酬锚点（Levels.fyi + 校社招调研）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:22%;">标杆企业</th>
            <th style="width:27%;">核心物理AI / 世界模型岗位</th>
            <th style="width:23%;">2026年化总包锚点</th>
            <th style="width:28%;">结构特征与核心门槛备注</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="badge b-us">US</span> <strong>Figure AI</strong></td>
            <td>Helix VLA / Robotics AI Engineer</td>
            <td class="mono"><strong>$255K</strong> median<br/><span class="small">资深可达 <strong>$350K–$450K+</strong></span></td>
            <td>$39B高估值下高比例期权激励；极重工程交付速度与端到端策略真机稳定率</td>
          </tr>
          <tr>
            <td><span class="badge b-us">US</span> <strong>Physical Intelligence / Skild</strong></td>
            <td>Robot Foundation Model / WAM Researcher</td>
            <td class="mono"><strong>$260K–$600K+</strong><br/><span class="small">顶会核心研究员更高</span></td>
            <td>顶级风投支撑的软件大脑估值奇迹，对标OpenAI/Anthropic抢夺顶会一作博士</td>
          </tr>
          <tr>
            <td><span class="badge b-us">US</span> <strong>NVIDIA / Tesla Optimus</strong></td>
            <td>Cosmos World Model / Optimus Control AI</td>
            <td class="mono"><strong>$250K–$480K+</strong><br/><span class="small">Base + 4年RSU复利</span></td>
            <td>二级市场高流动性RSU，抗风险极强；需扎实的CUDA/Isaac/RL或全身控制功底</td>
          </tr>
          <tr>
            <td><span class="badge b-us">US/KR</span> <strong>Boston Dynamics</strong></td>
            <td>Electric Atlas Perception / Whole-Body RL</td>
            <td class="mono"><strong>$220K</strong> median<br/><span class="small">软件/AI岗 <strong>$160K–$250K+</strong></span></td>
            <td>虽属现代汽车集团但驻波士顿按美系薪资定级，传统动力学+RL融合天花板</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">CN</span> <strong>宇树 / 智元 / 银河通用</strong></td>
            <td>具身大模型 / 世界模型 / Sim2Real (校招)</td>
            <td class="mono"><strong>25–45万 RMB</strong> (常规硕博)<br/><span class="small">顶博/领航计划 <strong>50–100万+</strong></span></td>
            <td>2026抢人大战元年，应届薪资较传统机械/自动化翻倍；3–5年骨干达50–90万+</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">CN</span> <strong>华为 / 字节 / 比亚迪具身</strong></td>
            <td>世界模型预研(GR系列) / 具身运控架构</td>
            <td class="mono"><strong>45–120万+ RMB</strong><br/><span class="small">天才少年/顶博突破200万</span></td>
            <td>依托超大规模算力卡池与工业制造场景，适合系统工程与大规模视频世界模型人才</td>
          </tr>
          <tr>
            <td><span class="badge b-kr">KR</span> <strong>现代 / 三星 / Rainbow</strong></td>
            <td>Robotics / Physical AI R&amp;D (韩国本土)</td>
            <td class="mono"><strong>0.5–1.8亿 KRW</strong><br/><span class="small">约 <strong>$36K–$130K+</strong> 含分红</span></td>
            <td>韩国本土Base偏稳健但叠加10%–30%业绩奖金与住房津贴，赴美分部可跳升至美系薪资</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 8: CH02 COMPENSATION PART 2 ====================
    h, f = page_chrome("CHAPTER 02", "薪资篇 (2/2)：薪酬结构拆解、股权复利与税后PPP真实购买力", 8)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 02 // PAY STRUCTURE, EQUITY UPSIDE &amp; AFTER-TAX PPP REALITY</span>
          <h1>穿透名义数字：美系股权期权、国内具身溢价与税后PPP购买力真相</h1>
        </div>
        <div class="tag">薪酬结构拆解</div>
      </div>

      <p>跨国对比物理AI职业回报时，绝不能只把年薪按汇率换算成美元。2026年美、中、韩三地形成了截然不同的财富分配结构：硅谷/波士顿由<strong>50%+股权/RSU</strong>主导，深圳/上海依赖<strong>高现金流+低税负PPP红利+上市期权</strong>，而韩国则呈现“本土稳健、美系分部跃迁”的双轨特征。</p>

      <div class="chart-wrap">
        {c6}
      </div>

      <h2 class="blue">2026年物理AI求职必须看透的四大薪酬真相</h2>
      <div class="grid-2" style="margin-bottom:2mm;">
        <div class="card card-accent-us">
          <h3>真相一：世界模型/VLA算法岗享25%–45%跨赛道溢价</h3>
          <p class="small">2026年通用全栈SWE美国中位包在$15万–$19万区间，而掌握<strong>VLA/世界模型/Isaac Lab Sim2Real</strong>的工程师中位包直接跳升至$22万–$34万+，原因在于“既懂PyTorch大模型训练、又懂刚体动力学和真机硬件Debug”的交叉人才全球存量极少。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>真相二：国内“25–45万起步、顶博百万”并非短期泡沫</h3>
          <p class="small">宇树科创板上市、智元冲刺港股与银河通用量产交付，让头部具身企业拥有真实融资造血与商业订单。国内大厂（字节Seed/华为/大疆）与200亿估值独角兽正用互联网大厂级别现金（45–90万+）抢夺具备真机落地经验的自动化/CS硕博。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>真相三：韩国路径的正确打开方式是“KAIST读研 → 赴美BD或回国”</h3>
          <p class="small">韩国本土机器人工程师起薪仅约5,000万–7,000万韩元（约26–36万RMB），低于国内一线具身独角兽。但现代集团控股<strong>Boston Dynamics</strong>后打通了美韩研发走廊；利用韩国全奖读博攒下顶会与真机履历，再跳转波士顿/硅谷或回国大厂是最优套利解。</p>
        </div>
        <div class="card card-accent-navy">
          <h3>真相四：警惕“纯数据标注/调参手”，向“仿真+控制+系统”纵深迁移</h3>
          <p class="small">只会操作遥操手柄采集数据或跑通现成开源训练脚本的初级岗位正在快速贬值；真正维持高薪护城河的是<strong>构建高保真多物理仿真环境、设计可迁移隐空间世界模型、优化端侧1000Hz低延迟推理与力控安全边界</strong>。</p>
        </div>
      </div>

      <div class="thesis-box amber">
        <strong>个人长期资产公式：</strong>净资产增速 = <strong>跨栈稀缺度（物理动力学 × 世界模型 × 端侧系统）× 股权平台乘数（已上市RSU / 头部拟IPO期权）× 区域税后PPP留存率（深圳/上海已达硅谷71%）</strong>。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 9: CH03 UNIVERSITIES PART 1 - US TOP LABS ====================
    h, f = page_chrome("CHAPTER 03", "名校篇 (1/3)：美国顶尖大学物理AI与世界模型实验室矩阵", 9)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 03 // GLOBAL ELITE GRADUATE PROGRAMS — UNITED STATES</span>
          <h1>美国顶尖大学 物理AI与世界模型研究生项目（MS / PhD）与王牌课题组</h1>
        </div>
        <div class="tag">美国名校矩阵</div>
      </div>

      <p>美国高校几乎囊括了现代世界模型与具身学习的核心学术源头：从<strong>Stanford/Berkeley</strong>的VLA与空间智能，到<strong>CMU/MIT</strong>的全身动态控制与TD-MPC2，再到<strong>NYU</strong>的JEPA自监督世界模型阵营。申请切忌唯综排论，必须锁定在<strong>CoRL / RSS / ICRA / NeurIPS / ICLR / CVPR</strong>持续产出开源系统与代表作的PI。</p>

      <table class="compact">
        <thead>
          <tr>
            <th style="width:15%;">顶尖大学与项目</th>
            <th style="width:25%;">物理AI / 世界模型核心导师</th>
            <th style="width:30%;">主攻方向与代表开源/框架成果</th>
            <th style="width:30%;">南科大自动化本科生申请切入点</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Stanford</strong><br/><span class="small">CS / EE / ME<br/>(SAIL / SVLL)</span></td>
            <td><strong>Fei-Fei Li</strong> (空间智能)<br/><strong>Chelsea Finn</strong> (CS224R)<br/><strong>Karen Liu / Shuran Song</strong></td>
            <td>3D空间世界模型(World Labs)、<strong>BEHAVIOR</strong>家居基准、双臂灵巧操作(ALOHA/UMI)、VLA策略</td>
            <td><span class="badge b-us">全美第一梯队</span> 竞争极烈，建议大三争取暑研，用高分GPA+高质量Sim2Real开源项目破局</td>
          </tr>
          <tr>
            <td><strong>UC Berkeley</strong><br/><span class="small">EECS (PhD/MEng)<br/>(BAIR)</span></td>
            <td><strong>Sergey Levine</strong> (CS285)<br/><strong>Pieter Abbeel / Jitendra Malik</strong><br/><strong>Ken Goldberg</strong></td>
            <td><strong>OpenVLA / Octo</strong>、Offline RL、视觉预见世界模型、人形Sim2Real全身控制</td>
            <td>Physical Intelligence创业核心源头；深度复现CS285作业并向LeRobot/OpenVLA提PR极加分</td>
          </tr>
          <tr>
            <td><strong>CMU RI</strong><br/><span class="small">Robotics Institute<br/>(MS-R / PhD)</span></td>
            <td><strong>Deepak Pathak / Abhinav Gupta</strong><br/><strong>Guanya Shi / Zackory Erickson</strong></td>
            <td>野外部署足式/人形运控、视触觉世界模型(<em>Humanoid Touch Dream</em>)、安全交互规划</td>
            <td>CMU RI拥有全美最完整机器人硬件平台与MS项目(MSR/MRSD)，对工科动手背景极为友好</td>
          </tr>
          <tr>
            <td><strong>MIT CSAIL</strong><br/><span class="small">EECS / AeroAstro<br/>(PhD直博为主)</span></td>
            <td><strong>Russ Tedrake</strong> (6.8200)<br/><strong>Pulkit Agrawal / Daniela Rus</strong></td>
            <td><strong>Drake</strong>可微动力学仿真、<strong>TD-MPC2</strong>潜空间规划、高敏捷足式与欠驱动控制</td>
            <td>极其看重数学物理建模与非线性控制功底；南科大AIM控制理论+Drake仿真作业天然契合</td>
          </tr>
          <tr>
            <td><strong>NYU CDS/Courant</strong><br/><span class="small">CS / Data Science</span></td>
            <td><strong>Yann LeCun</strong> (JEPA/AMI)<br/><strong>Lerrel Pinto / Saining Xie</strong></td>
            <td><strong>I-JEPA / V-JEPA</strong>隐空间世界模型、极低成本家庭灵巧操作(Dobb-E)、视觉表征学习</td>
            <td>全美研究“非像素生成派世界模型(JEPA)”第一重镇；适合偏爱表征学习与极简硬件验证者</td>
          </tr>
          <tr>
            <td><strong>UCSD / Gatech</strong><br/><span class="small">CSE / ECE / ML</span></td>
            <td><strong>Hao Su / Xiaolong Wang</strong> (UCSD)<br/><strong>Danfei Xu / Seth Hutchinson</strong> (GT)</td>
            <td><strong>SAPIEN / ManiSkill</strong>高速物理仿真基准、人形全身灵巧操作、可泛化场景表征</td>
            <td>UCSD与GT拥有极高PhD/MS录取性价比，华人及强工科背景导师多，直通硅谷具身大厂</td>
          </tr>
          <tr>
            <td><strong>UT Austin / UW</strong><br/><span class="small">CS / Robotics</span></td>
            <td><strong>Yuke Zhu</strong> (UT Austin)<br/><strong>Dieter Fox / Abhishek Gupta</strong> (UW)</td>
            <td>Robosuite/LIBERO基准、NVIDIA Isaac Lab核心生态联动、多任务模仿学习</td>
            <td>两校均在具身操作数据集与NVIDIA仿真体系中占据枢纽地位，PhD全奖资助稳定</td>
          </tr>
        </tbody>
      </table>

      <div class="card card-accent-us" style="margin-top:1.5mm;">
        <h3>南科大 AIM 本科生的美研申博非对称优势：为什么“控制+仿真”比“纯刷CV论文”更具竞争力？</h3>
        <p class="small">当前全球纯多模态/NLP申请者高度同质化，美国顶尖机器人实验室最头疼的是招来的学生“只会调PyTorch却连坐标变换、刚体惯量矩阵、PD增益调参和ROS2实时线程都不会”。南科大AIM学生天然具备<strong>现代控制理论、机器人动力学与机电系统直觉</strong>，只要补齐<strong>CS285/CS224R + Isaac Lab/Genesis + 世界模型复现</strong>，在套磁阶段便能碾压绝大多数纯CS背景竞争者。</p>
      </div>

      <div class="thesis-box amber" style="margin-top:2.2mm;">
        <strong>美研申校组合建议（冲刺—稳健—保底）：</strong>冲刺档瞄准 <strong>Stanford / Berkeley / CMU RI / MIT</strong>；高性价比主力强推 <strong>UCSD / Georgia Tech / UT Austin / UW / NYU</strong>（全奖PhD名额充沛且物理仿真与世界模型方向产出极稳）；若需强工程跳板可搭配 <strong>CMU MS-R / MRSD</strong> 与 <strong>Berkeley MEng</strong>。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 10: CH03 UNIVERSITIES PART 2 - GLOBAL 12 LABS HEATMAP ====================
    h, f = page_chrome("CHAPTER 03", "名校篇 (2/3)：全球十二大物理AI与世界模型实验室热力矩阵", 10)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 03 // GLOBAL TOP 12 PHYSICAL AI &amp; WORLD MODEL LABS (US / EU / KR / CN)</span>
          <h1>全球十二大 物理AI与世界模型顶尖实验室五维对比：欧、韩、中重镇全解</h1>
        </div>
        <div class="tag">全球实验室热力图</div>
      </div>

      <div class="chart-wrap" style="margin-bottom:1.4mm;">
        {c7}
      </div>

      <h2 class="teal" style="margin-top:1mm;">欧洲（ETH / MPI / 剑桥）、韩国（KAIST / SNU）与中国核心实验室深度拆解</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:19%;">区域与顶尖院校</th>
            <th style="width:26%;">旗舰实验室 / 核心导师</th>
            <th style="width:29%;">独门学术、算力与真机资源</th>
            <th style="width:26%;">学费成本、奖学金与职业出口</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="badge b-eu">EU</span> <strong>ETH Zürich<br/>苏黎世联邦理工</strong></td>
            <td><strong>RSL</strong> (Marco Hutter · ANYmal)<br/><strong>ASL / IDSC / CVG</strong> (Pollefeys)</td>
            <td>全球足式与野外物理AI第一圣地，主导Isaac/RSL_RL生态及3D空间建图定位</td>
            <td>MSc学费每年仅约<strong>1,500 CHF</strong>，PhD高薪资助；毕业直通ANYbotics、谷歌苏黎世或美欧名校教职</td>
          </tr>
          <tr>
            <td><span class="badge b-eu">EU</span> <strong>MPI-IS Tübingen /<br/>英国剑桥-Wayve系</strong></td>
            <td><strong>MPI-IS</strong> (Bernhard Schölkopf / Georg Martius · 因果与世界模型)<br/><strong>Cambridge / UCL</strong> (Wayve源头)</td>
            <td>MPI-IS深耕因果物理推理与触觉机器人；英国拥有Wayve及DeepMind Genie伦敦生态辐射</td>
            <td>MPI-IS全奖PhD待遇优厚且无学费；与DeepMind/Wayve/AMI Labs(巴黎)人才互通极强</td>
          </tr>
          <tr>
            <td><span class="badge b-kr">KR</span> <strong>KAIST / SNU<br/>韩国顶尖理工双雄</strong></td>
            <td><strong>KAIST</strong> (Jemin Hwangbo足式RL / Jinwoo Shin世界模型 / HUBO)<br/><strong>SNU</strong> (触觉与灵巧手组)</td>
            <td>Jemin Hwangbo乃足式Sim2Real开山功臣之一；与现代Boston Dynamics、三星研发深度共建</td>
            <td>全英文授课 + 免学费 + 每月生活津贴 + 现代/三星专项全奖；时差1小时，性价比与确定性极高</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">CN</span> <strong>清华 / 北大 / 上交 /<br/>南科大 AIM 协同</strong></td>
            <td><strong>清华</strong> (陈建宇/赵行/许华哲)<br/><strong>北大</strong> (王鹤/卢宗青 · 银河通用)<br/><strong>上交</strong> (卢策吾) · <strong>南科大 AIM</strong></td>
            <td>国内具身独角兽摇篮（星动纪元、银河通用、穹彻智能等）；拥有海量宇树/灵巧手真机与千卡集群</td>
            <td>保研/直博全公费且直通一线具身核心岗（年薪45–100万+）；南科大AIM大二即可进组抢占先发</td>
          </tr>
        </tbody>
      </table>
      <div class="thesis-box" style="margin-top:2mm;">
        <strong>跨区选校黄金法则：</strong>追求<strong>极限学术密度与零学费性价比</strong>优先锁定 <strong>ETH Zürich / MPI-IS Tübingen</strong>；希望<strong>低成本+1小时时差+强真机产学研全奖</strong>首选 <strong>KAIST</strong>；计划深耕<strong>中国万台量产与大湾区供应链</strong>则瞄准 <strong>清北上交保研或南科大AIM直博+大厂联培</strong>。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 11: CH03 UNIVERSITIES PART 3 - DECISION TREE & COLD EMAIL ====================
    h, f = page_chrome("CHAPTER 03", "名校篇 (3/3)：升学路径ROI决策矩阵与顶尖PI套磁蓝本", 11)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 03 // ADMISSION DECISION MATRIX &amp; COLD-EMAIL BLUEPRINT</span>
          <h1>升学决策树：四大高ROI路径横向对比与物理AI实验室套磁实战模板</h1>
        </div>
        <div class="tag">申校与套磁指南</div>
      </div>

      <h2 class="blue">面向南科大自动化/工学院本科生的四大深造路径决策矩阵</h2>
      <table class="compact" style="margin-bottom:2.2mm;">
        <thead>
          <tr>
            <th style="width:17%;">深造路径</th>
            <th style="width:22%;">最适合的同学画像</th>
            <th style="width:21%;">核心申请硬通货门槛</th>
            <th style="width:20%;">经济成本与资助情况</th>
            <th style="width:20%;">毕业5年职业天花板</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>路径A：美国Top15<br/>全奖PhD / 强研MS</strong></td>
            <td>志在CoRL/RSS/NeurIPS原研，冲刺PI/Skild/Figure/NVIDIA或教职</td>
            <td>GPA ≥ 3.75/4.0 + 1篇顶会一作或海外顶尖组暑研强推</td>
            <td>PhD全免学费 + 年津贴$40K–$52K；CMU/Stanford等MS自费约$65K–$95K/年</td>
            <td>硅谷/波士顿物理AI架构师或科学家（总包$35万–$60万+）</td>
          </tr>
          <tr>
            <td><strong>路径B：ETH Zürich /<br/>MPI-IS 欧陆全奖</strong></td>
            <td>热爱足式动力学、因果世界模型且追求极高教育ROI与科研纯粹度</td>
            <td>GPA ≥ 3.75/4.0 + 扎实控制与C++/RL工程 + GitHub实机/仿真作品</td>
            <td>ETH MSc仅~1,500 CHF/年；ETH/MPI PhD年薪约5万–8万CHF（全欧最高）</td>
            <td>欧陆DeepMind/Wayve/AMI Labs骨干或回国高层次引才</td>
          </tr>
          <tr>
            <td><strong>路径C：KAIST / SNU<br/>全奖硕博 (Sim2Real)</strong></td>
            <td>希望低经济成本快速拿到全英名校学位、进入日韩/欧美跨国机器人链</td>
            <td>GPA ≥ 3.5/4.0 + Isaac Lab/MuJoCo RL仿真视频 + 流畅英文面试</td>
            <td>免学费 + 导师津贴全覆盖，几乎零家庭负担</td>
            <td>借现代Boston Dynamics通道赴美，或携顶会回国进头部独角兽</td>
          </tr>
          <tr>
            <td><strong>路径D：清北上交保研<br/>或深圳具身独角兽直通</strong></td>
            <td>看好中国万台量产与供应链爆发、计划扎根大湾区/京沪拿高PPP回报</td>
            <td>专业前10%保研资格，或大三在大疆/逐际/银河通用有硬核核心实习</td>
            <td>全公费/联合培养补助，天然享有最充沛真机与产线数据</td>
            <td>国内具身龙头算法/运控Lead（60–150万+RMB），生活品质极高</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-bottom:2.2mm;">
        <div class="card card-accent-cn">
          <h3>给 Stanford / CMU / ETH / KAIST 导师发套磁信的“3秒Hook法则”</h3>
          <ul class="clean small">
            <li><strong>用视频和定量结果说话：</strong>纯文字“我对具身智能很感兴趣”等于垃圾邮件。在邮件正文附上<strong>10秒GIF/视频链接（仿真或SO-ARM100真机策略运行）</strong>，导师3秒即可判断你的工程成色。</li>
            <li><strong>精确锚定该组最近6个月的开源仓库：</strong>例如联系CMU/ETH组前，先Clone其Isaac Lab或rsl_rl仓库，测试一个Domain Randomization边界失效场景并给出分析。</li>
            <li><strong>卡准时间窗口：</strong>海外暑研套磁黄金期为<strong>大三上11月–次年1月</strong>；直申PhD套磁则在大三下5月–9月。</li>
          </ul>
        </div>
        <div class="card card-accent-navy">
          <h3>高回复率英文套磁信标准模板（直接替换方括号使用）</h3>
          <div style="background:#FFFFFF;border:1px solid #CBD5E1;border-radius:3px;padding:2mm 2.5mm;font-family:'Noto Sans Mono CJK SC','Consolas',monospace;font-size:6.8pt;line-height:1.38;color:#0F172A;">
            <strong>Subject:</strong> Summer Research / PhD Inquiry: Extending [TD-MPC2 / IsaacLab] for Contact-Rich Sim2Real (SUSTech)<br/><br/>
            Dear Prof. [Last Name],<br/>
            I am a junior in Automation (AIM) at SUSTech (English-medium, GPA X.XX/4.0). Following your [CoRL'25/RSS'26] work "[Paper Title]", I reproduced [Specific Module] in [Genesis/MuJoCo MJX] and observed [1 concrete finding, e.g., 18% success gain under randomized friction via latent dynamics rollout].<br/><br/>
            Video demo &amp; code: [GitHub/Video Link]. I would be honored to contribute to your lab's work on [World Models / Whole-Body Control]. Attached are my CV and a 1-page note.<br/><br/>
            Best regards, [Your Name]
          </div>
        </div>
      </div>

      <div class="card card-dark">
        <h3 style="color:#38BDF8;margin-top:0;">套磁底层心法：世界模型与物理AI导师最稀缺“能把仿真跑通、不怕真机炸机”的即战力</h3>
        <p class="small" style="margin:0;">顶尖课题组PhD和博后极度缺人帮忙搭建GPU并行仿真环境、清洗LeRobot数据管线、或调通真实机械臂底层通信。当你带着一个已经跑通的<strong>开源复现Repo + 真实失败案例剖析</strong>去沟通，回复率将从不足5%跃升至35%–45%以上。</p>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 12: CH04 SELF-STUDY PART 1 - COURSES, BOOKS, PAPERS ====================
    h, f = page_chrome("CHAPTER 04", "自学资源篇 (1/3)：全球神课、经典教材与顶会论文精读地图", 12)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 04 // CURATED SELF-STUDY SYLLABUS — COURSES, BOOKS &amp; PAPERS</span>
          <h1>硬核自学圣经（上）：全球顶尖公开课、必读书籍与顶会论文精读清单</h1>
        </div>
        <div class="tag">课程书籍论文地图</div>
      </div>

      <p>物理AI与世界模型横跨“经典控制动力学、深度强化学习、3D视觉表征与GPU仿真”，网上碎片教程极多但成体系者极少。以下清单严格精选全球顶尖高校开源课程与顶会基石文献，帮你用最短时间打通任督二脉。</p>

      <h2 class="blue">1. 全球顶级视频公开课（YouTube / B站 / 官方讲义）分级路线</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:14%;">学习阶段</th>
            <th style="width:32%;">精选神课与主讲名师</th>
            <th style="width:29%;">核心打通的底层认知</th>
            <th style="width:25%;">配套Lab与通关标准</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>L0 动力学与控制</strong><br/><span class="small">4–6周</span></td>
            <td>• <strong>MIT 6.8200 Underactuated Robotics</strong> (Russ Tedrake)<br/>• <strong>Modern Robotics</strong> (Kevin Lynch / Northwestern)</td>
            <td>彻底理解拉格朗日动力学、SE(3)空间变换、LQR、轨迹优化、混合接触动力学与李雅普诺夫稳定性</td>
            <td>安装 <strong>Drake</strong> 与 <strong>MuJoCo</strong>，手写倒立摆/四旋翼LQR与轨迹优化控制器</td>
          </tr>
          <tr>
            <td><strong>L1 深度学习与表征</strong><br/><span class="small">4–6周</span></td>
            <td>• <strong>NYU Deep Learning</strong> (Yann LeCun &amp; Alfredo Canziani)<br/>• <strong>Stanford CS231n</strong> (空间与视觉骨干)</td>
            <td>掌握能量模型(EBM)、自监督学习(SSL)与<strong>JEPA隐空间世界模型</strong>为何抛弃像素重构的第一性原理</td>
            <td>使用PyTorch/JAX实现基础视觉Encoder、对比学习与隐空间预测Loss</td>
          </tr>
          <tr>
            <td><strong>L2 深度RL与决策</strong><br/><span class="small">6–8周</span></td>
            <td>• <strong>UC Berkeley CS285</strong> (Sergey Levine)<br/>• <strong>Stanford CS224R</strong> (Chelsea Finn)</td>
            <td><strong>具身算法必修双壁！</strong>吃透策略梯度、PPO/SAC、Offline RL、模仿学习与Model-Based RL动力学建模</td>
            <td>独立完成CS285全部5次PyTorch大作业（含MBRL环境模型训练模块）</td>
          </tr>
          <tr>
            <td><strong>L3 前沿专题与仿真</strong><br/><span class="small">持续精进</span></td>
            <td>• <strong>CMU 16-831 / Stanford CS331B</strong><br/>• <strong>NVIDIA Isaac Lab &amp; HuggingFace LeRobot官方Workshop</strong></td>
            <td>掌握大规模GPU并行域随机化、扩散策略(Diffusion Policy)、流匹配VLA与世界模型合成数据训练</td>
            <td>在Isaac Lab/Genesis中训练出抗扰动足式/机械臂策略并导出ONNX</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-top:1.8mm;">
        <div class="card card-accent-cn">
          <h3>2. 案头常备四大权威专业书籍（均提供英文原版或开源PDF）</h3>
          <ul class="clean small">
            <li><strong>《Underactuated Robotics》</strong>（Russ Tedrake，MIT开源在线书）：全球最优机器人控制与轨迹优化交互式教材，代码直接配套Drake。</li>
            <li><strong>《Modern Robotics: Mechanics, Planning, and Control》</strong>（Lynch &amp; Park）：螺旋理论、运动学逆解与动力学方程圣经。</li>
            <li><strong>《Reinforcement Learning: An Introduction (2nd Ed)》</strong>（Sutton &amp; Barto）：强化学习与Dyna规划/世界模型思想的源头教科书。</li>
            <li><strong>《Probabilistic Robotics》</strong>（Sebastian Thrun等）：卡尔曼滤波、粒子滤波与状态估计不可替代的底层基石。</li>
          </ul>
        </div>
        <div class="card card-accent-kr">
          <h3>3. 顶会雷达与10篇必读里程碑论文</h3>
          <ul class="clean small">
            <li><strong>核心顶会追踪：</strong>机器人顶会（<strong>CoRL, RSS, ICRA, IROS</strong>）；AI与世界模型顶会（<strong>NeurIPS, ICLR, ICML, CVPR</strong>）。</li>
            <li><strong>世界模型基石：</strong><em>World Models</em> (Ha &amp; Schmidhuber)、<em>DreamerV3</em> (Hafner)、<em>TD-MPC2</em> (Hansen)、<em>I-JEPA / V-JEPA 2</em> (LeCun等)、<em>Genie</em> (DeepMind)、<em>NVIDIA Cosmos</em>技术报告。</li>
            <li><strong>具身VLA与操作神作：</strong><em>Diffusion Policy</em> (Chi et al.)、<em>ACT / ALOHA</em> (Zhao et al.)、<em>OpenVLA</em>、<em>π<sub>0</sub> (Physical Intelligence)</em>。</li>
          </ul>
        </div>
      </div>
      <div class="thesis-box amber" style="margin-top:2.4mm;">
        <strong>高效自学节奏纪律（“1+1+1”周循环）：</strong>每周固定 <strong>1节名校录像课（如CS285/6.8200）+ 1篇顶会精读笔记（推导核心Loss与动力学公式）+ 1段可运行仿真/真机代码Commit</strong>。坚持20周，你对世界模型与具身控制的理解深度即可超过85%的跟风转码求职者。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 13: CH04 SELF-STUDY PART 2 - OPEN SOURCE TOOLING TREE ====================
    h, f = page_chrome("CHAPTER 04", "自学资源篇 (2/3)：四层开源工具树与“从笔记本到真机”分级靶场", 13)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 04 // OPEN-SOURCE REPOSITORIES, SIMULATORS &amp; HARDWARE SANDBOX</span>
          <h1>硬核自学圣经（下）：开源代码库工具树与“从笔记本到真机”分级靶场</h1>
        </div>
        <div class="tag">开源代码靶场</div>
      </div>

      <p>物理AI最忌讳“只看炫酷Demo视频不动手写仿真”。2026年的开源生态已极其成熟——即便你只有一台轻薄笔记本或单张消费级RTX 4060/4090显卡，加上一套千元级开源机械臂，也能完整跑通大厂级别的“世界模型+VLA+真机闭环”。</p>

      <div class="chart-wrap">
        {c8}
      </div>

      <h2 class="blue">精选高ROI GitHub开源仓库实操指南（按硬件门槛分级）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:24%;">GitHub 仓库 / 工具链</th>
            <th style="width:14%;">算力/硬件门槛</th>
            <th style="width:32%;">源码精读与实操核心任务</th>
            <th style="width:30%;">简历级可交付产出 (Artifact)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="mono">google-deepmind/mujoco</span><br/><span class="mono">mujoco_mjx</span></td>
            <td><strong>零GPU / Colab</strong><br/><span class="small">笔记本起步</span></td>
            <td>读懂MJCF XML机器人建模与接触求解器；使用JAX版<strong>MJX</strong>在单卡上实现每秒数十万步并行RL</td>
            <td>MJX并行训练的四足/机械臂策略脚本及超参消融实验曲线</td>
          </tr>
          <tr>
            <td><span class="mono">Genesis-Embodied-AI/Genesis</span><br/><span class="mono">isaac-sim/IsaacLab</span></td>
            <td><strong>单卡RTX 4070+</strong><br/><span class="small">或学校GPU节点</span></td>
            <td>体验Genesis极速多物理仿真(刚体+软体/液体)；精读Isaac Lab Manager-Based任务封装与域随机化代码</td>
            <td>自定义灵巧抓取/抗干扰双足环境及高清Sim2Sim迁移评测视频</td>
          </tr>
          <tr>
            <td><span class="mono">danijar/dreamerv3</span><br/><span class="mono">nicklashansen/tdmpc2</span><br/><span class="mono">facebookresearch/vjepa2</span></td>
            <td><strong>单卡RTX 4090</strong><br/><span class="small">24GB显存佳</span></td>
            <td>逐行拆解RSSM/隐空间动力学损失函数、MPC交叉熵规划器；在视觉遮挡任务上对比Model-Free PPO与TD-MPC2样本效率</td>
            <td>带定量样本效率曲线与“脑内预测想象帧”可视化的GitHub对比仓库</td>
          </tr>
          <tr>
            <td><span class="mono">huggingface/lerobot</span><br/><span class="mono">Physical-Intelligence/openpi</span><br/><span class="mono">openvla/openvla</span></td>
            <td><strong>单卡 + 低成本臂</strong><br/><span class="small">SO-ARM100 ~$200</span></td>
            <td>用LeRobot采集50–100条桌面抓取遥操数据，训练ACT/Diffusion Policy，并尝试LoRA微调OpenVLA/OpenPi</td>
            <td>完整开源数据集(HuggingFace Hub) + 真机零样本扰动成功率测评视频</td>
          </tr>
          <tr>
            <td><span class="mono">unitreerobotics/unitree_rl_gym</span><br/><span class="mono">RobotLocomotion/drake</span></td>
            <td><strong>学校实验室整机</strong><br/><span class="small">Go2/G1或纯仿真</span></td>
            <td>打通ONNX策略导出、C++ DDS实时通信接口(500Hz)与全身PD底层安全限幅保护</td>
            <td>可直接在宇树Go2/G1部署的Sim2Real运控部署工程包</td>
          </tr>
        </tbody>
      </table>
      <div class="thesis-box" style="margin-top:2.2mm;">
        <strong>硬件投入最优解：</strong>本科阶段无需重金购置高端人形硬件！用 <strong>1台Linux工作站/学校RTX 4090节点 + 1套千元级 SO-ARM100 机械臂</strong> 即可完成从 <strong>MuJoCo MJX/Genesis仿真 → TD-MPC2世界模型 → LeRobot真机遥操与VLA部署</strong> 的全栈训练。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 14: CH04 SUSTECH AIM ROADMAP & 30-MONTH GANTT ====================
    h, f = page_chrome("CHAPTER 04", "自学篇 (3/3)：南科大AIM破局杠杆与30个月作战甘特图", 14)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 04 // SUSTECH AIM ASYMMETRIC LEVERAGE &amp; 30-MONTH ROADMAP</span>
          <h1>南科大自动化（AIM）学子切入物理AI与世界模型的四大杠杆与30个月作战图</h1>
        </div>
        <div class="tag">南科大实战路线</div>
      </div>

      <p>南方科技大学自动化与智能制造学院（AIM）兼具<strong>“控制理论 + 嵌入式机电 + 智能系统”</strong>基因，与物理AI的天然匹配度极高。依托全英文教材环境、大二进实验室传统及深圳南山具身产业链，南科大本科生完全有条件走出一条降维打击的成长路径。</p>

      <div class="chart-wrap">
        {c9}
      </div>

      <div class="grid-2" style="margin-top:1.5mm;">
        <div class="card card-accent-us">
          <h3>杠杆 1：锻造“AIM控制 + CSE算法 + MEE机电”黄金成绩单</h3>
          <p class="small">在学好AIM《自动控制原理》《现代控制》《最优化》的同时，大二大三主动跨修<strong>CSE计算机系</strong>的《机器学习》《计算机视觉》《深度学习》与<strong>MEE机械系</strong>动力学课程。这份“懂数学控制又懂大模型代码”的英文成绩单，是美欧导师眼中的绝对稀缺品。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>杠杆 2：提前18个月进驻校内具身/控制/视觉课题组</h3>
          <p class="small">大二春季即主动联系AIM、CSE、MEE从事<strong>机器人学习、人形运控、三维视觉或灵巧操作</strong>的教授。拒绝长期只做数据标注员，主动认领“Isaac Lab并行环境搭建”或“TD-MPC2世界模型消融实验”等独立可署名模块，大三下前冲击CoRL/ICRA/IROS一作或共一。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>杠杆 3：零距离收割“南山15公里中国具身产业走廊”</h3>
          <p class="small">南科大半径15公里内集聚了<strong>大疆、腾讯Robotics X、优必选、逐际动力(LimX)、越疆及银河通用/智元大湾区团队</strong>。大三期间即可凭扎实仿真+真机项目拿到头部企业科研实习，真刀真枪在产线级硬件上积累Sim2Real闭环经验。</p>
        </div>
        <div class="card card-accent-eu">
          <h3>杠杆 4：以“控制论负反馈闭环”对抗长周期焦虑</h3>
          <p class="small">把自动化核心思维用于自我管理：设定目标参考轨迹 <span class="mono">r(t)</span>，把每次真机炸机或仿真失败视为梯度误差 <span class="mono">e(t) = r(t) − y(t)</span>；执行“周五微交付协议”（每周五产出1段仿真视频/代码Commit），双周做一次卡尔曼滤波复盘剔除社交媒体FOMO噪声。</p>
        </div>
      </div>
      <div class="thesis-box amber" style="margin-top:2.2mm;">
        <strong>大二到大四关键里程碑检查点：</strong>大二下结束前跑通第一个MJX/Genesis RL策略；大三上结束前完成1个世界模型或LeRobot真机作品并进实验室；大三暑期完成海外顶尖组暑研或南山具身龙头实习；大四上收割顶会一作与全奖Offer。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 15: CH05 4 GOLDEN PROJECTS & ANTI-PATTERNS ====================
    h, f = page_chrome("CHAPTER 05", "实战篇 (1/2)：四大黄金项目Blueprint与新手低ROI避坑指南", 15)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 05 // PORTFOLIO BLUEPRINTS &amp; BEGINNER ANTI-PATTERNS</span>
          <h1>四大简历级黄金实战项目蓝本（从零真机到世界模型闭环）与避坑指南</h1>
        </div>
        <div class="tag">实战项目蓝图</div>
      </div>

      <h2 class="blue">直接写入简历与海外套磁信的四大工程项目Blueprint</h2>
      <div class="grid-2" style="margin-bottom:2mm;">
        <div class="card card-accent-kr">
          <h3>项目一（零真机起步）：Genesis × MJX 接触动力学Sim2Sim基准</h3>
          <p class="small"><strong>工具链：</strong><span class="mono">Genesis + MuJoCo MJX + PPO/SAC</span><br/>
          <strong>实操步骤：</strong>在Genesis中构建带可变形物体或复杂摩擦地形的四足/双臂任务训练RL策略；随后将完全未微调的策略直接迁移至MuJoCo高精度求解器中评测Zero-Shot Sim2Sim衰减率，并测试域随机化(DR)参数敏感度。<br/>
          <strong>简历产出：</strong>开源对比仓库 + 迁移成功率消融热力图 + 高帧率策略视频。</p>
        </div>
        <div class="card card-accent-us">
          <h3>项目二（世界模型核心）：TD-MPC2 隐空间操作规划与不确定性评估</h3>
          <p class="small"><strong>工具链：</strong><span class="mono">PyTorch + TD-MPC2 / DreamerV3 + ManiSkill</span><br/>
          <strong>实操步骤：</strong>在视觉遮挡、目标质量突变的多步抓取任务中，对比Model-Free SAC/PPO与基于隐空间世界模型的TD-MPC2样本效率；在规划器中加入Ensemble不确定性惩罚以降低碰撞失败率。<br/>
          <strong>简历产出：</strong>实证展现样本效率提升3–5×，并输出世界模型“脑内想象轨迹”可视化Demo。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>项目三（百元硬件真机闭环）：LeRobot + SO-ARM100 泛化微调</h3>
          <p class="small"><strong>工具链：</strong><span class="mono">SO-ARM100(~¥1500) + LeRobot + ACT/OpenVLA</span><br/>
          <strong>实操步骤：</strong>组装配齐双目Webcam的千元级开源机械臂，使用主从遥操采集100条叠毛巾/分拣零件轨迹上传HuggingFace；分别训练Diffusion Policy与LoRA微调OpenVLA/OpenPi，实测光照变化与背景干扰下的泛化率。<br/>
          <strong>简历产出：</strong>全流程真机一镜到底视频 + 开源数据集 + 推理延迟优化报告。</p>
        </div>
        <div class="card card-accent-eu">
          <h3>项目四（前沿WAM杀手锏）：视频世界模型合成数据增强闭环</h3>
          <p class="small"><strong>工具链：</strong><span class="mono">Cosmos-Predict / Diffusion + Isaac Lab + VLA</span><br/>
          <strong>实操步骤：</strong>用物理仿真器渲染基础机器人操作轨迹与深度/分割图作为条件，输入开源世界生成模型批量扩增反光材质、杂乱桌面与极端光影视频数据，验证混合合成数据对下游VLA策略鲁棒性的提升。<br/>
          <strong>简历产出：</strong>直接命中2026顶级大厂与前沿实验室最核心的“World Model Data Engine”痛点。</p>
        </div>
      </div>

      <h2 style="margin-top:1.5mm;">新手进入物理AI与世界模型领域最易踩中的四大低ROI陷阱</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:24%;">常见低ROI误区</th>
            <th style="width:36%;">为什么会踩坑/浪费时间</th>
            <th style="width:40%;">高杠杆正确替代方案</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>只看Demo视频或调GPT API做语音机器人</strong></td>
            <td>把ChatGPT接入音箱/机械臂毫无物理AI技术壁垒，面试立刻被底层原理问穿</td>
            <td>老老实实攻克<strong>刚体动力学、CS285 RL、World Models与真机控制闭环</strong></td>
          </tr>
          <tr>
            <td><strong>完全忽视经典控制与状态估计</strong></td>
            <td>纯端到端VLA一旦高频抖动或发生碰撞保护，不会LQR/MPC/滤波器根本无法兜底</td>
            <td>精通<strong>MIT 6.8200 + Drake/MuJoCo</strong>，实现“上层VLA/世界模型 + 下层高频WBC”分层控制</td>
          </tr>
          <tr>
            <td><strong>无评测基准地盲目采集垃圾遥操数据</strong></td>
            <td>手收几千条轨迹却不做数据分布与失败归因分析，模型效果毫无提升还浪费数周</td>
            <td>用<strong>LeRobot标准化评测脚本</strong>先定定量Success Rate指标，再针对性做世界模型增强</td>
          </tr>
          <tr>
            <td><strong>尚未跑通仿真就高价购置复杂硬件</strong></td>
            <td>未掌握仿真测试与安全限幅就直接上昂贵真机，极易炸机损毁电机且调试效率极低</td>
            <td>遵循<strong>“MJX/Genesis仿真 → SO-ARM100千元真机 → 实验室/企业整机”</strong>三步梯度验证</td>
          </tr>
        </tbody>
      </table>
      <div class="thesis-box" style="margin-top:1.8mm;">
        <strong>简历包装铁律：</strong>物理AI面试官最想看到的不是“我调通了某开源模型”，而是<strong>“我在什么物理扰动/遮挡边界下评测了模型、暴露了什么Sim2Real失效模式、用什么控制或世界模型方法将成功率从X%提升到Y%”</strong>——并附带15秒一镜到底视频链接。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 16: CH05 FUTURE SHIFTS & CLOSING MANIFESTO ====================
    h, f = page_chrome("CHAPTER 05", "展望篇 (2/2)：2026–2035 五大范式转移、风险雷达与战略结语", 16)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 05 // 2026–2035 PARADIGM SHIFTS &amp; STRATEGIC MANIFESTO</span>
          <h1>面向 2035 的五大结构性演进、风险雷达与终极行动指令</h1>
        </div>
        <div class="tag">十年蓝海与结语</div>
      </div>

      <h2 class="blue">2026–2035 物理AI与世界模型五大不可逆结构性演进</h2>
      <div class="grid-2" style="margin-bottom:2mm;">
        <div class="card card-accent-us">
          <h3>演进 1：从“被动视频生成”走向“因果世界动作模型(WAM)”</h3>
          <p class="small">以Cosmos、Genie 3/4与JEPA为起点，世界模型将彻底摆脱“只图画面好看却违背物理守恒”的缺陷，演化为融合3D几何、力学预测与动作生成的统一物理直觉底座。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>演进 2：跨本体“通用大脑”与“硬件白牌量产”分工确立</h3>
          <p class="small">如同PC时代的Windows+Intel与海量OEM分工，Physical Intelligence/Skild/头部大模型平台提供跨本体通用大脑，中国制造集群将整机BOM压低至10万RMB以内实现百万台普及。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>演进 3：GPU可微多物理仿真终结“真机数据荒”</h3>
          <p class="small">Genesis、Isaac Lab与可微仿真将刚体、布料、流体与视触觉传感器全部搬进并行GPU，95%的技能探索与长尾容错将在虚拟世界完成，真机仅需少量对齐微调。</p>
        </div>
        <div class="card card-accent-eu">
          <h3>演进 4：触觉与力控多模态彻底解锁灵巧手工业闭环</h3>
          <p class="small">纯视觉难以完成插拔线束、精密装配与易碎品抓握。结合高密度视触觉阵列的世界模型将把工业柔性装配从“演示级”推进至99.9%产线可用度。</p>
        </div>
      </div>

      <div class="card card-accent-navy" style="margin-bottom:2mm;">
        <h3>演进 5：从工厂隔离区走向开放非结构化物理环境（物流、特种应急与家庭康养）</h3>
        <p class="small">2026–2028年商业ROI率先在汽车、3C、锂电产线与高危巡检跑通；2030年后，具备安全不确定性量化与长程世界记忆的具身系统将大规模进入养老护理、商业服务与家庭生活。</p>
      </div>

      <h2 style="margin-top:1.2mm;">职业与学术风险雷达：如何确保自己穿越周期？</h2>
      <table class="compact" style="margin-bottom:2.2mm;">
        <thead>
          <tr>
            <th style="width:24%;">潜在产业与技术风险</th>
            <th style="width:36%;">演化冲击路径</th>
            <th style="width:40%;">个体能力对冲策略（抗周期护城河）</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>一级市场估值出清与洗牌</strong></td>
            <td>2026下半年起资本向头部集中，缺乏量产订单与核心壁垒的腰部创业公司面临淘汰</td>
            <td>优先进入<strong>具备真实产线落地/平台底座的公司</strong>（或先读顶尖名校PhD储备高壁垒）</td>
          </tr>
          <tr>
            <td><strong>纯软件VLA vs 隐空间JEPA路线分叉</strong></td>
            <td>若某一模型架构被下一代统一WAM替代，死背单一开源框架API将迅速贬值</td>
            <td>锚定<strong>第一性原理（最优控制、状态空间模型、Sim2Real、可微物理）</strong>，做到跨框架迁移</td>
          </tr>
          <tr>
            <td><strong>端到端黑盒安全性与硬件寿命瓶颈</strong></td>
            <td>纯神经网络直接控制高扭矩电机在工业场景存在合规与安全红线</td>
            <td>兼具<strong>“上层AI策略 + 下层CBF/MPC安全约束与机电系统工程”</strong>双栖能力，永远稀缺</td>
          </tr>
        </tbody>
      </table>

      <div class="card card-accent-navy" style="margin-bottom:2.4mm;">
        <h3>本周即可启动的三步行动清单（ACTIONABLE CHECKLIST）</h3>
        <ul class="clean small">
          <li><strong>第1天（本周内）：</strong>收藏 <span class="mono">UC Berkeley CS285</span> 与 <span class="mono">MIT 6.8200</span> 课程主页，在本地Linux/WSL2成功安装 <span class="mono">MuJoCo</span> 与 <span class="mono">Genesis</span> 并跑通第一个机械臂仿真脚本。</li>
          <li><strong>第1个月：</strong>精读 <em>TD-MPC2</em>、<em>V-JEPA</em> 与 <em>Diffusion Policy</em> 三篇论文，用单卡跑通 <span class="mono">TD-MPC2</span> 或 <span class="mono">LeRobot</span> 基础示例并产出第一份带定量曲线的GitHub笔记。</li>
          <li><strong>第1个学期：</strong>在南科大跨修一门CSE/MEE交叉硬核课，进驻具身/控制相关实验室认领独立Sim2Real或World Model模块，并同步规划大三南山具身实习或海外暑研套磁。</li>
        </ul>
      </div>

      <div class="card-dark" style="padding:3.4mm 4.6mm;border-left:5px solid #D95D24;">
        <div style="font-size:9.6pt;font-weight:700;color:#FDBA74;margin-bottom:1.2mm;">战略结语 // THE PHYSICAL AI &amp; WORLD MODELS MANIFESTO</div>
        <p style="margin:0;font-size:8.4pt;line-height:1.5;color:#E2E8F0;">
          当数字世界的文本红利趋于饱和，<strong>物理AI与世界模型正在开启人类历史上规模最宏大的产业跃迁——让机器真正理解三维物理法则并重构实体生产力</strong>。对于站在控制、仿真、算法与深圳万亿制造走廊交汇点上的南科大自动化及理工科青年而言，这正是属于你们的黄金时代。少做焦虑的旁观者，多做每周交付代码、仿真曲线与真机视频的硬核系统构建者！
        </p>
      </div>
      {f}
    </section>
    """)

    audit_script = """
    <script>
      window.addEventListener('DOMContentLoaded', () => {
        const pages = document.querySelectorAll('.page');
        const report = [];
        pages.forEach((p, idx) => {
          report.push({
            page: idx + 1,
            scrollHeight: p.scrollHeight,
            clientHeight: p.clientHeight,
            overflowPx: p.scrollHeight - p.clientHeight
          });
        });
        const pre = document.createElement('pre');
        pre.id = 'page-audit-data';
        pre.style.display = 'none';
        pre.textContent = JSON.stringify(report);
        document.body.appendChild(pre);
      });
    </script>
    """

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>物理AI与世界模型领域产业、薪资、名校与自学全景白皮书（2026–2035）</title>
<style>
{CSS}
</style>
</head>
<body>
{''.join(pages)}
{audit_script}
</body>
</html>
"""
    return html


def main():
    parser = argparse.ArgumentParser(description="Compile 16-page Physical AI & World Models Whitepaper PDF.")
    parser.add_argument("--output", type=Path, default=OUT_PDF, help="Output PDF path.")
    parser.add_argument("--chrome-path", help="Explicit Chrome/Edge executable path.")
    parser.add_argument("--no-preview", action="store_true", help="Skip rendering per-page PNG previews.")
    args = parser.parse_args()

    out_pdf = args.output.resolve()
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    if not args.no_preview:
        PREVIEW_DIR.mkdir(parents=True, exist_ok=True)

    html = build_html()
    OUT_HTML.write_text(html, encoding="utf-8")
    print(f"[OK] Wrote HTML ({len(html):,} bytes) -> {OUT_HTML}")

    browser_exe = _find_browser_executable(args.chrome_path)
    if not browser_exe:
        raise FileNotFoundError("Could not find Chrome or Edge executable.")
    print(f"[INFO] Using browser: {browser_exe}")

    chrome_prof = SCRATCH_DIR / "_chrome_profile_pai_wm"
    chrome_prof.mkdir(parents=True, exist_ok=True)
    common_flags = [
        browser_exe,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        f"--user-data-dir={chrome_prof.resolve()}",
        "--window-size=794,1123",
    ]

    try:
        dom_res = subprocess.run(
            [*common_flags, "--dump-dom", OUT_HTML.resolve().as_uri()],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        m = re.search(r'<pre id="page-audit-data"[^>]*>(.*?)</pre>', dom_res.stdout, re.DOTALL)
        if not m:
            raise RuntimeError(f"Failed to read DOM audit output (rc={dom_res.returncode}): {dom_res.stderr[:400]}")
        overflow_report = json.loads(m.group(1))
        print("=== PAGE OVERFLOW AUDIT ===")
        has_overflow = False
        for item in overflow_report:
            ov = item["overflowPx"]
            status = "OK" if ov <= 1 else f"OVERFLOW +{ov}px!"
            if ov > 1:
                has_overflow = True
            print(f"  Page {item['page']:02d}: scroll={item['scrollHeight']} / client={item['clientHeight']} -> {status}")

        pdf_res = subprocess.run(
            [*common_flags, "--no-pdf-header-footer", f"--print-to-pdf={out_pdf}", OUT_HTML.resolve().as_uri()],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        if pdf_res.returncode != 0 or not out_pdf.exists():
            raise RuntimeError(f"Chrome PDF export failed (rc={pdf_res.returncode}): {pdf_res.stderr[:400]}")
        print(f"[OK] Generated PDF -> {out_pdf} ({out_pdf.stat().st_size:,} bytes)")

        import pymupdf

        doc = pymupdf.open(str(out_pdf))
        print(f"[INFO] PDF page count: {len(doc)}")
        if len(doc) != 16:
            print(f"[WARN] Expected 16 PDF pages, got {len(doc)}!")

        if not args.no_preview:
            for i, pg in enumerate(doc):
                pix = pg.get_pixmap(dpi=150)
                png_path = PREVIEW_DIR / f"page_{i+1:02d}.png"
                pix.save(str(png_path))
            print(f"[OK] Rendered {len(doc)} preview PNGs in {PREVIEW_DIR}")
        doc.close()

        if has_overflow:
            raise SystemExit(2)
    finally:
        shutil.rmtree(chrome_prof, ignore_errors=True)


if __name__ == "__main__":
    main()
