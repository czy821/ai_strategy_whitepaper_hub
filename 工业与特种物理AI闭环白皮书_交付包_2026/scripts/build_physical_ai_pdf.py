# -*- coding: utf-8 -*-
"""
Build script for the 16-page Focused Whitepaper PDF:
工业与特种物理AI闭环：高附加值产业格局、全栈架构与南科大自动化实战战略白皮书（2026–2035）
Uses headless Chrome/Edge (--print-to-pdf + --dump-dom overflow audit) and PyMuPDF for PNG QA.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import physical_ai_charts as pcharts
from styles import CSS

SCRATCH_DIR = Path(__file__).resolve().parent
ROOT_DIR = SCRATCH_DIR.parent
PREVIEW_DIR = ROOT_DIR / "preview_pages"
OUT_HTML = SCRATCH_DIR / "report_physical_ai.html"
DEFAULT_OUT_PDF = ROOT_DIR / "工业与特种物理AI闭环高附加值产业战略白皮书_2026.pdf"
OUT_PDF = Path(os.environ.get("PHYSICAL_AI_OUT_PDF") or DEFAULT_OUT_PDF)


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
      <div class="ph-right">工业与特种物理AI闭环高附加值产业战略白皮书（2026–2035）</div>
    </div>
    """
    footer = f"""
    <div class="page-footer">
      <div>PHYSICAL AI CLOSED-LOOP EDITION · 2026.11 · US / CHINA / SOUTH KOREA · SUSTECH AIM</div>
      <div class="pf-num">P.{page_num:02d} / {total_pages:02d}</div>
    </div>
    """
    return header, footer


def build_html() -> str:
    c1 = pcharts.svg_closed_loop_architecture()
    c2 = pcharts.svg_sector_value_matrix()
    c3 = pcharts.svg_extreme_env_specs()
    c4 = pcharts.svg_vam_pipeline()
    c5 = pcharts.svg_bom_and_tactile()
    c6 = pcharts.svg_roi_economics()
    c7 = pcharts.svg_ecosystem_comp()
    c8 = pcharts.svg_lab_heatmap()
    c9 = pcharts.svg_physical_ai_gantt()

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
          <div>FOCUSED INDUSTRY WHITEPAPER // VOL. 2026.11 — PHYSICAL AI CLOSED-LOOP</div>
          <div class="cover-pill">INDUSTRIAL &amp; SPECIAL-PURPOSE EDITION</div>
        </div>

        <div class="cover-hero">
          <div class="cover-kicker">WORLD ACTION MODELS · TACTILE DEXTERITY · EXTREME AUTONOMY · SIM2REAL</div>
          <h1 class="cover-title">
            工业与特种物理AI闭环：<br/>
            <span class="hl">高附加值产业</span>全景、全栈架构<br/>
            与南科大自动化实战战略白皮书
          </h1>
          <p class="cover-subtitle">
            告别“舞台跑跳与实验室摆拍”，深入2026–2035年壁垒最高、毛利最厚的$600B物理AI闭环战场——全景解构汽车/3C/半导体洁净产线闭环、防爆石化/矿山/核电/深海特种机器人、世界动作模型（WAM）、视触觉灵巧手、RaaS商业账与南科大自动化（AIM）全栈跃迁路径。
          </p>

          <div class="cover-pillars">
            <div class="cover-pillar">
              <div class="num">PILLAR 01 // INDUSTRIAL FLOOR</div>
              <div class="ttl">高精密产线制造闭环</div>
              <div class="desc">汽车总装分拣、3C柔性装配与半导体CoWoS先进封装洁净室移动操作单元（CMM）。</div>
            </div>
            <div class="cover-pillar amber">
              <div class="num">PILLAR 02 // EXTREME AUTONOMY</div>
              <div class="ttl">极端与特种高危闭环</div>
              <div class="desc">防爆石化(ATEX)、无GPS矿山井下、强辐射核电退役、高温消防与深海抗拒止ROV运维。</div>
            </div>
            <div class="cover-pillar teal">
              <div class="num">PILLAR 03 // TECH &amp; TALENT MOAT</div>
              <div class="ttl">双速率闭环×南科大杠杆</div>
              <div class="desc">WAM认知+1kHz力控+视触觉灵巧手+Sim2Real数据飞轮，叠加深圳南山15km具身走廊实战。</div>
            </div>
          </div>
        </div>

        <div class="cover-bottom">
          <div class="cover-stats">
            <div class="cover-stat"><div class="v">$600B</div><div class="l">2035 产业蓝海预测TAM</div></div>
            <div class="cover-stat"><div class="v">06</div><div class="l">高毛利垂直闭环赛道</div></div>
            <div class="cover-stat"><div class="v">09</div><div class="l">硬核工程与战略矢量图</div></div>
            <div class="cover-stat"><div class="v">1kHz</div><div class="l">实时力控与端侧闭环标准</div></div>
          </div>
          <div class="cover-sign">
            <div><strong style="color:#FFFFFF;">核心受众：</strong>南科大自动化(AIM)本科生 &amp; 物理AI系统建造者</div>
            <div>发布时间：2026年11月 · 实证、硬核、可落地</div>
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
          <span class="kicker">EXECUTIVE SUMMARY // WHY CLOSED-LOOP PHYSICAL AI WINS 2026–2035</span>
          <h1>执行摘要：穿透表演泡沫，锁定“工业与特种物理AI闭环”高附加值主战场</h1>
        </div>
        <div class="tag">核心战略总览</div>
      </div>

      <div class="thesis-box">
        <strong>第一性判断：</strong>2026年是物理AI（Physical AI）的分水岭——资本与客户不再为“后空翻或端茶倒水”买单，全行业正式进入<strong>“车间考勤与高危替代”</strong>的硬核闭环期。真正具备高毛利（45%–65%）与深护城河（90.8/100）的并非泛化消费本体，而是能够完成<strong>“多模态触觉感知 → 世界动作模型(WAM)实时规划 → 1kHz高频柔顺力控 → 真机失败回流Sim2Real飞轮”</strong>的工业制造与特种极端作业闭环系统。
      </div>

      <div class="grid-4" style="margin: 2.2mm 0 3mm 0;">
        <div class="kpi-box amber">
          <div class="kpi-val">~$600B</div>
          <div class="kpi-lbl">2035 闭环产业蓝海TAM</div>
          <div class="kpi-sub">VLA/具身软件26-45% CAGR扩张；触觉灵巧手+半导体AMHS+特种运维构成高溢价底座。</div>
        </div>
        <div class="kpi-box">
          <div class="kpi-val">20–30%</div>
          <div class="kpi-lbl">灵巧手占整机BOM权重</div>
          <div class="kpi-sub">多指触觉与六维力控是区分“摆拍样机”与“3C/汽车产线可用机”的第一物理咽喉。</div>
        </div>
        <div class="kpi-box teal">
          <div class="kpi-val">$25/hr</div>
          <div class="kpi-lbl">欧美汽车产线ROI临界点</div>
          <div class="kpi-sub">Figure 03@BMW与现代Atlas切入高强度工位；防爆/核电/晶圆厂凭避免停机实现更快回本。</div>
        </div>
        <div class="kpi-box navy">
          <div class="kpi-val">2400亿+</div>
          <div class="kpi-lbl">深圳机器人集群年产值</div>
          <div class="kpi-sub">南科大15km内集聚逐际(150亿估值)、优必选、众擎、越疆、大疆，具备全国最强实战转化红利。</div>
        </div>
      </div>

      <h2 class="blue">专刊结构导航（TABLE OF CONTENTS）</h2>
      <div class="card" style="padding: 1.8mm 4.2mm;">
        <div class="toc-item">
          <div class="toc-num">CH.01</div>
          <div>
            <div class="toc-title">闭环定义、中美韩三极博弈与六大高附加值垂直赛道深度解构</div>
            <div class="toc-sub">双速率三闭环总架构 · 六大蓝海价值矩阵 · 汽车总装/3C精密/半导体先进封装AMHS · 防爆石化/矿山/核电/消防/深海特种约束</div>
          </div>
          <div class="toc-pg">P.03 – P.06</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">CH.02</div>
          <div>
            <div class="toc-title">全栈核心技术壁垒与商业闭环经济账（硬件 × WAM × Sim2Real × 合规）</div>
            <div class="toc-sub">PLC→VLA→世界动作模型(GR00T 2/π₀.₇)与Thor端侧算力 · 灵巧手BOM与视触觉融合 · TCO每小时成本账与RaaS/认证护城河</div>
          </div>
          <div class="toc-pg">P.07 – P.09</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">CH.03</div>
          <div>
            <div class="toc-title">全球与深圳南山产业生态图谱、代表企业进展与岗位薪酬溢价实证</div>
            <div class="toc-sub">美/中(深港集群)/韩核心企业卡位 · 逐际动力/优必选/众擎/越疆/云深处/ANYbotics · 复合型工程师25%-45%薪酬溢价拆解</div>
          </div>
          <div class="toc-pg">P.10</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">CH.04</div>
          <div>
            <div class="toc-title">全球十大顶尖实验室深造矩阵 &amp; 南科大自动化(AIM)全栈实战路线图</div>
            <div class="toc-sub">ETH RSL/CMU RI/MIT/Stanford/KAIST十大实验室评分 · 南科大跨系课表与湾区杠杆 · 24-30个月控制+Sim2Real+VLA攻坚甘特图</div>
          </div>
          <div class="toc-pg">P.11 – P.13</div>
        </div>
        <div class="toc-item" style="border-bottom:none;">
          <div class="toc-num">CH.05</div>
          <div>
            <div class="toc-title">四大可落地工业/特种工程蓝图、十年三大拐点与反泡沫尽调清单</div>
            <div class="toc-sub">力位混合VLA装配/半导体洁净CMM/防爆无GPS巡检/Sim2Real数据工厂四大架构蓝图 · 避坑准则与建造者行动纲领</div>
          </div>
          <div class="toc-pg">P.14 – P.16</div>
        </div>
      </div>

      <div class="grid-3" style="margin-top:3mm;">
        <div class="card card-accent-us">
          <h3>何为真正的“闭环”？</h3>
          <p class="small">不是视觉识别后开环盲抓，而是包含<strong>力触实时反馈(1kHz)、物理因果预测(WAM)、安全边界兜底与产线异常数据自动回流迭代</strong>的完整工程系统。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>为何南科大AIM是天选起点？</h3>
          <p class="small">纯CS生不懂动力学与EtherCAT总线，传统机械生不懂CUDA与流匹配VLA；南科大自动化恰好卡在<strong>“控制+嵌入式+AI大模型”</strong>的三元交集。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>读完本白皮书立刻做什么？</h3>
          <p class="small">第1-2章建构技术与商业审美观；第4章对照课表与GitHub清单（Isaac Lab/LeRobot/openpi）本周开干；第5章直接作为实验室科研选题模板。</p>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 3: CH1 PART 1 - CLOSED LOOP ARCHITECTURE & US-CN-KR ====================
    h, f = page_chrome("CHAPTER 01", "物理AI闭环第一性原理与中美韩格局", 3)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 01 // FIRST PRINCIPLES OF INDUSTRIAL &amp; SPECIAL PHYSICAL AI</span>
          <h1>工业与特种物理AI闭环的第一性原理及中美韩三极竞合</h1>
        </div>
        <div class="tag">闭环架构与格局</div>
      </div>

      <p>与数字世界容忍“幻觉与重试”截然不同，工业制造与极端特种场景的每一次动作失败都对应着<strong>昂贵报废、产线停摆甚至人员设备安全事故</strong>。因此，真正有商业价值的物理AI必须构建<strong>“慢认知大脑 × 快力控小脑 × 离线Sim2Real飞轮”</strong>三层严密嵌套的工程闭环。</p>

      <div class="chart-wrap">
        {c1}
      </div>

      <h2 class="blue">中美韩在“工业与特种物理AI闭环”中的六维非对称卡位</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:16%;">产业链核心环节</th>
            <th style="width:28%;"><span class="badge b-us">美国 US</span>（部分含欧洲特种）</th>
            <th style="width:28%;"><span class="badge b-cn">中国 CN</span>（深圳/长三角核心）</th>
            <th style="width:28%;"><span class="badge b-kr">韩国 KR</span>（财阀垂直协同）</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>基础WAM模型与<br/>端侧算力底座</strong></td>
            <td>绝对霸权：NVIDIA <strong>Cosmos 3 / GR00T 2</strong> + <strong>Jetson Thor</strong> (2,070 FP4 TFLOPS)；PI <strong>π<sub>0</sub>/π<sub>0.7</sub></strong>；DeepMind Gemini Robotics。</td>
            <td>快速追赶并开源协同：华为昇腾具身算力、上海AI Lab InternData、宇树/智元/逐际全栈自研端到端VLA大脑。</td>
            <td>联合美方大模型（现代波士顿动力接入DeepMind），聚焦汽车/电子制造专有工艺数据集微调。</td>
          </tr>
          <tr>
            <td><strong>核心关节与<br/>触觉灵巧手供应链</strong></td>
            <td>设计顶尖但制造成本高昂（Figure/Atlas整机$9万-$10万+），高精滚柱丝杠与灵巧手供应链部分依赖亚太。</td>
            <td><strong>全球70%+量产降本霸权</strong>：空心杯电机、谐波/行星减速器、滚柱丝杠与视触觉方案快速国产化，整机压至$1.5万-$4万。</td>
            <td>依托精密机加与半导体传感器底座（三星/LG机电），高精密减速器与工业臂具备财阀内供优势。</td>
          </tr>
          <tr>
            <td><strong>工业制造场景<br/>(汽车/3C/半导体)</strong></td>
            <td><strong>Figure 03@BMW</strong>开启序列分拣；Tesla Optimus内部千台级实训，率先确立$25/hr商业ROI标尺。</td>
            <td>全球最密集3C与新能源产线试验场：<strong>众擎T800进驻立讯精密</strong>、优必选进新能源车厂、越疆深耕3C与半导体。</td>
            <td>“Team Korea”重工闭环：<strong>现代电动Atlas进驻HMGMA/RMAC</strong>；三星+Rainbow Robotics绑定晶圆厂AMHS。</td>
          </tr>
          <tr>
            <td><strong>极端特种机器人<br/>(防爆/矿山/核/海)</strong></td>
            <td>欧洲<strong>ETH/ANYbotics ANYmal X</strong>垄断ATEX防爆四足；波士顿动力Spot巡检与美军方无人排爆/深海AUV领先。</td>
            <td><strong>云深处(X30/M20S)</strong>在电力/矿山/消防/极端温差市占率亚洲领跑，轮足复合构型在非结构化地形爆发。</td>
            <td>聚焦核电站退役运维、造船厂自动焊接与防卫无人系统，政府主导高危工业替人专项。</td>
          </tr>
        </tbody>
      </table>

      <div class="thesis-box amber" style="margin-top:1.5mm;">
        <strong>战略家洞察：</strong>为什么“特种与工业专用闭环”在2026–2030年往往比“通用家庭人形”更赚钱？因为工业客户买的是<strong>确定性节拍、良率与停机规避</strong>，特种客户买的是<strong>法规禁入与生命安全刚需</strong>——只要解决1-2个卡脖子工艺闭环（如微连接器触觉插拔或Ex防爆区自动仪表巡检），即可享受高达50%+的软件与系统集成溢价。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 4: CH1 PART 2 - 6 VERTICAL SEGMENTS VALUE MATRIX ====================
    h, f = page_chrome("CHAPTER 01", "六大高附加值垂直赛道全景矩阵", 4)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">VERTICAL MARKET MAPPING // INDUSTRIAL &amp; EXTREME ENVIRONMENTS</span>
          <h1>高附加值细分赛道全景：六大工业与特种物理AI闭环价值矩阵</h1>
        </div>
        <div class="tag">六大高毛利赛道</div>
      </div>

      <p>将$600B物理AI蓝海拆解至具体工业与特种颗粒度，可清晰识别出6条商业闭环逻辑截然不同的黄金赛道。横轴代表规模化ROI落地速度，纵轴代表物理工艺/认证壁垒与毛利深度，气泡面积对应2035年潜在市场空间。</p>

      <div class="chart-wrap">
        {c2}
      </div>

      <div class="grid-3" style="margin-top:1.5mm;">
        <div class="card card-accent-us">
          <h3>赛道群 A：高产值离散制造闭环</h3>
          <p class="small"><strong>包含：汽车总装分拣 ($165B) + 3C柔性装配 ($135B)</strong><br/>核心痛点是“多品种小批量（High-Mix）”与柔性线束/排线/易碎件操作。传统刚性夹爪换线需数周，物理AI凭视触觉灵巧手与VLA可将换线压缩至小时级，率先在欧美汽车线边物流与华南3C产线跑通ROI。</p>
        </div>
        <div class="card card-accent-navy">
          <h3>赛道群 B：超洁净先进半导体制造</h3>
          <p class="small"><strong>包含：晶圆厂AMHS与CoWoS/HBM先进封装 ($95B)</strong><br/>2026年AI算力大爆发引爆全球先进封装扩产，AMHS市场直冲$6B+。前道300mm晶圆已高度标准化，而<strong>后道封装（异形基板、Chiplet微搬运、非标载具）</strong>正是洁净室移动操作单元(CMM)切入的最高毛利突破口。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>赛道群 C：高危极端特种自主作业</h3>
          <p class="small"><strong>包含：矿山防爆 ($85B) + 核电消防 ($62B) + 深海海工 ($58B)</strong><br/>本质是<strong>“不可替代性定价”</strong>：井下塌方、有毒气体、强辐射、浓烟高温与深海高压让人类无法进场。只要机器人能做到“无GPS/无通信离线自治 + ATEX/IP68/耐辐射封装”，客户对价格极不敏感。</p>
        </div>
      </div>

      <h2 class="blue" style="margin-top:2.5mm;">真假“物理AI闭环”的四大工业级试金石（淘汰90%泡沫项目）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:18%;">试金石维度</th>
            <th style="width:41%;">伪闭环 / 实验室演示级特征（避坑）</th>
            <th style="width:41%;">真闭环 / 工业与特种量产级特征（高附加值）</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>扰动恢复能力</strong></td>
            <td>料框位移2cm、光照变化或线缆微变形即失败，依赖人工复位。</td>
            <td><strong>在线重规划：</strong>来料杂乱堆叠或滑脱时，视觉-触觉实时闭环纠偏并完成插装。</td>
          </tr>
          <tr>
            <td><strong>连续考勤可靠性</strong></td>
            <td>剪辑50次取1次成功视频，单次连续运行不超过2小时。</td>
            <td><strong>双班制连续考勤：</strong>MTBF &gt; 2,000小时，Figure 02在BMW累计运行1,250+小时验证。</td>
          </tr>
          <tr>
            <td><strong>安全与环境合规</strong></td>
            <td>裸露线束、无力矩限幅碰撞保护、无防爆/防尘/ESD认证。</td>
            <td><strong>工业硬认证：</strong>具备ISO洁净等级、ATEX防爆腔体或功能安全双冗余急停回路。</td>
          </tr>
          <tr>
            <td><strong>经济账与数据飞轮</strong></td>
            <td>仅靠硬件一次性卖断，现场数据无法回流模型训练。</td>
            <td><strong>越用越聪明：</strong>现场失败录包自动触发Sim2Real回放微调，支持RaaS订阅溢价。</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 5: CH1 PART 3 - INDUSTRIAL VERTICALS DEEP DIVE ====================
    h, f = page_chrome("CHAPTER 01", "工业产线深度拆解：汽车、3C与半导体AMHS", 5)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">INDUSTRIAL DEEP DIVE // AUTOMOTIVE, 3C ELECTRONICS &amp; SEMICONDUCTOR FAB</span>
          <h1>工业制造三大黄金闭环：汽车总装、3C精密装配与半导体先进封装</h1>
        </div>
        <div class="tag">工业产线实战</div>
      </div>

      <p>在制造业中，并非所有工位都值得用高自由度物理AI改造。高附加值机会高度集中在<strong>“传统刚性专机搞不定、但人工成本高或良率波动大”</strong>的三类核心场景中——2026年全球头部玩家已在以下三大战场跑出明确范式。</p>

      <div class="grid-3">
        <div class="card card-accent-us">
          <h3><span class="badge b-us">汽车</span> 总装分拣与线边物流</h3>
          <ul class="clean small">
            <li><strong>BMW Spartanburg标杆：</strong>Figure 02在车身车间累计作业1,250+小时、辅助生产超3万辆汽车后，2026年升级部署<strong>Figure 03</strong>；搭载<strong>Helix 02</strong>端到端VLA，在走动拉动重型料车的同时完成杂乱零件序列分拣（Sequencing）。</li>
            <li><strong>现代×波士顿动力：</strong>全电动量产版<strong>Atlas</strong>（56自由度、2.3m臂展、50kg超大负载）接入DeepMind物理大模型，2026产能全部锁定现代RMAC与HMGMA汽车工厂。</li>
            <li><strong>中国车厂实训：</strong>优必选Walker S系、Tesla Optimus（千台级内部部署）加速攻克车身钣金上下料与线束插接。</li>
          </ul>
        </div>
        <div class="card card-accent-cn">
          <h3><span class="badge b-cn">3C电子</span> 柔性精密与微小件装配</h3>
          <ul class="clean small">
            <li><strong>刚性夹爪的绝对盲区：</strong>智能手机、AI服务器与可穿戴设备迭代周期以月计，FPC柔性排线、微间距连接器、曲面玻璃与异形泡棉极易被传统气动夹爪压碎或漏插。</li>
            <li><strong>2026产线落地进展：</strong><strong>众擎T800</strong>等机型已进入立讯精密真实产线执行接单、导航与物料配送；<strong>越疆(Dobot)、智元(AgiBot)、银河通用</strong>将“视觉引导+亚牛顿六维力控+双臂协同”引入3C锁附、插接与精密打磨。</li>
            <li><strong>高价值切入点：</strong>具备微滑移检测的视触觉灵巧手 + 1kHz导纳控制，将换线示教周期从数周压至半天。</li>
          </ul>
        </div>
        <div class="card card-accent-kr">
          <h3><span class="badge b-kr">半导体</span> 洁净室AMHS与先进封装</h3>
          <ul class="clean small">
            <li><strong>千亿AI算力背后的产线红利：</strong>全球半导体AMHS市场正从$3.6B冲向$6B+（亚太占50%-70%），300mm晶圆需求占近八成。</li>
            <li><strong>前道固定 vs 后道柔性缺口：</strong>前道晶圆厂由固定OHT天车主导；但<strong>CoWoS / HBM / Chiplet先进封装</strong>涉及大量异形基板、易碎中介层与非标载具，传统固定轨道难以全覆盖。</li>
            <li><strong>洁净移动操作器(CMM)：</strong>AMR底盘+ISO Class洁净认证低发尘协作臂+防静电(ESD)手爪+亚毫米激光对准，正成为台积电/三星/SK海力士封装线的新增刚需。</li>
          </ul>
        </div>
      </div>

      <h2 class="blue" style="margin-top:2.8mm;">三大工业制造闭环核心工程参数与商业对照表</h2>
      <table>
        <thead>
          <tr>
            <th style="width:15%;">工业垂直场景</th>
            <th style="width:22%;">核心工艺瓶颈与物理难点</th>
            <th style="width:24%;">关键闭环硬件/控制硬指标</th>
            <th style="width:21%;">2026代表企业与标杆案例</th>
            <th style="width:18%;">南科大自动化切入点</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>汽车总装与<br/>重型线边分拣</strong></td>
            <td>非结构化深框抓取、移动中全身协调平衡(WBC)、重负载抗冲击。</td>
            <td>负载15–50 kg；全身50+ DoF；动态步行+双臂力矩前馈耦合；视觉遮挡鲁棒性。</td>
            <td>Figure 03 (BMW)、电动Atlas (现代)、Tesla Optimus、优必选</td>
            <td>全身动力学控制(WBC)、人形移动操作Sim2Real</td>
          </tr>
          <tr>
            <td><strong>3C电子精密<br/>柔性装配</strong></td>
            <td>柔性体大变形建模(FPC/线束)、毫牛级插拔力控制、极高SKU换线频率。</td>
            <td>重复定位 ±0.02–0.05 mm；力控分辨率 &lt;0.1 N；1 kHz阻抗环 + 视触觉滑移检测。</td>
            <td>越疆 Dobot、众擎(立讯)、智元 AgiBot、银河通用</td>
            <td>六维力柔顺装配算法、视触觉VLA策略微调</td>
          </tr>
          <tr>
            <td><strong>半导体晶圆与<br/>先进封装AMHS</strong></td>
            <td>超洁净微粒管控、防静电ESD、微振动抑制(&lt;0.1g)、异形载具精准对接。</td>
            <td>ISO Class 3–4 洁净认证；超低出气材料；亚毫米视觉/激光伺服停靠；SECS/GEM协议。</td>
            <td>三星+Rainbow、村田/大福、越疆半导体线、台系封装厂</td>
            <td>高精度抑振控制、洁净AMR+臂协同SLAM与调度</td>
          </tr>
        </tbody>
      </table>

      <div class="thesis-box" style="margin-top:2mm;">
        <strong>工程铁律：</strong>在工业场景中，<strong>“通用双足”并非唯一解</strong>。在3C与半导体洁净室，<strong>“轮式底盘 + 升降柱 + 双臂力控 + 灵巧手”</strong>的轮臂复合构型往往比双足稳10倍、便宜50%、续航长4倍；只有在存在大量台阶、窄通道与人类工位共存的汽车/重工老厂房，双足人形才具备不可替代的形态优势。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 6: CH1 PART 4 - SPECIAL-PURPOSE EXTREME ROBOTS ====================
    h, f = page_chrome("CHAPTER 01", "特种物理AI深度拆解：矿山、防爆、核电、消防与深海", 6)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">EXTREME &amp; SPECIALIZED ROBOTICS // HAZARDOUS CLOSED-LOOP AUTONOMY</span>
          <h1>特种物理AI深度拆解：矿山、防爆石化、核电、消防与深海闭环</h1>
        </div>
        <div class="tag">特种极端闭环</div>
      </div>

      <p>如果说消费与通用人形是资本最拥挤的“红海”，那么<strong>特种极端物理AI则是极少被媒体喧嚣覆盖的“隐形暴利蓝海”</strong>。当作业环境存在易燃易爆气体、高辐射、剧毒浓烟、GPS/通信完全黑障或深海3000米高压时，任何依赖云端大模型遥控的方案都会瞬间失效——唯有<strong>端侧自主闭环</strong>才能存活。</p>

      <div class="chart-wrap">
        {c3}
      </div>

      <h2 class="blue">五大特种高壁垒闭环细分市场深度解析</h2>
      <div class="grid-2">
        <div class="card card-accent-kr" style="margin-bottom:2mm;">
          <h3>1. 防爆石化(ATEX) &amp; 矿山无GPS自主巡检</h3>
          <p class="small"><strong>标杆范式：</strong>瑞士<strong>ANYbotics ANYmal X</strong>成为全球首款通过防爆认证（Zone 1）的商业四足巡检机器人，已被Equinor等能源巨头用于海上油气平台与化工厂，并以<strong>24/7 Shift巡检服务订阅(RaaS)</strong>模式收费；国内<strong>云深处(DEEP Robotics)</strong>的绝影X30与山猫M20S轮足机器人，克服从极寒到吐鲁番50°C+高温及浓尘涉水，利用3D LiDAR-惯导紧耦合SLAM实现无GPS地下矿道与电网隧道全自主巡检。</p>
        </div>
        <div class="card card-accent-us" style="margin-bottom:2mm;">
          <h3>2. 核电强辐射退役 &amp; 高温应急消防救援</h3>
          <p class="small"><strong>标杆范式：</strong>在核反应堆退役（如福岛等高放射性非结构化区域）中，人员暴露时间被严格限制以分钟计，耐辐射多关节机械臂与水下履带机正加速融入物理AI视觉识别与自主分拣；在化工火灾与隧道坍塌中，耐高温重型履带机器人与穿烟长波红外无人机编队，可在断网环境下通过Mesh自组网协同完成火源定位、生命探测与阀门强行关断。</p>
        </div>
      </div>

      <table class="compact">
        <thead>
          <tr>
            <th style="width:16%;">特种垂直域</th>
            <th style="width:28%;">核心极客技术栈（为什么极难复制）</th>
            <th style="width:28%;">商业价值与定价逻辑（为什么高毛利）</th>
            <th style="width:28%;">给自动化工程师的科研/就业指向</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>防爆石化与能源巡检</strong></td>
            <td>本安型/隔爆腔体热设计；声学异响+红外热斑+气体多传感在线诊断闭环。</td>
            <td>单次非计划停机损失可达数百万美元；订阅制巡检数据流毛利超55%。</td>
            <td>ETH RSL / ANYbotics、云深处、七腾防爆机器人、国家电网/中海油无人巡检院。</td>
          </tr>
          <tr>
            <td><strong>深海ROV / USV与海工</strong></td>
            <td>浑浊水下抗GNSS拒止光视觉+多波束声呐融合；强洋流干扰下的悬浮机械臂力控。</td>
            <td>深海海缆修复、海上风电桩基运维、水雷排查与海底多金属结核智能采矿。</td>
            <td>南科大海洋/自动化交叉课题、MIT AeroAstro/Woods Hole、深之蓝/蓝鲸海工。</td>
          </tr>
          <tr>
            <td><strong>矿山与极端基建</strong></td>
            <td>轮足切换运动控制(平地轮速+废墟步态)；防尘穿雾毫米波雷达+边缘离线VLM语义报警。</td>
            <td>矿井安全法规强制“减人增安/少人则安”，政府与大型矿业集团CapEx刚性投入。</td>
            <td>轮足混合MPC/RL运控、极端退化环境多传感器SLAM、地下无人集群调度。</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 7: CH2 PART 1 - WAM, VLA & EDGE COMPUTE ====================
    h, f = page_chrome("CHAPTER 02", "核心技术栈(一)：世界动作模型与端侧实时算力", 7)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">TECH STACK DEEP DIVE I // WORLD ACTION MODELS (WAM) &amp; EDGE REAL-TIME COMPUTE</span>
          <h1>技术栈深水区(一)：从VLA到世界动作模型(WAM)与端侧实时推理</h1>
        </div>
        <div class="tag">具身智能大脑</div>
      </div>

      <p>工业与特种物理AI软件栈在2026年发生了一次决定性范式跃迁：业界发现单纯把视觉语言模型（VLM）微调成离散动作输出（早期VLA）并不懂得“物体受力后会如何倒下、液体会如何飞溅”。于是，<strong>联合预测未来物理视频与连续动作轨迹的“世界动作模型（World Action Model, WAM）”</strong>正式成为新一代工业具身底座。</p>

      <div class="chart-wrap">
        {c4}
      </div>

      <h2 class="blue">2026工业级闭环大脑四大关键工程突破</h2>
      <div class="grid-2">
        <div class="card card-accent-us" style="margin-bottom:2mm;">
          <h3>1. 世界预测 × 连续流匹配（Flow Matching）</h3>
          <p class="small"><strong>NVIDIA GR00T 2</strong>（基于Cosmos基础世界模型）在预测未来多帧物理视频的同时生成高频动作块，显著提升机械臂对遮挡与物理因果的常识判断；<strong>Physical Intelligence (π<sub>0</sub> / π<sub>0.7</sub>)</strong>则利用连续流匹配（Flow Matching）替代离散Tokenization，以高达50Hz平滑频率输出多自由度手指与双臂连续控制指令，完美适配穿线、折衣、精密插拔等接触密集任务。</p>
        </div>
        <div class="card card-accent-cn" style="margin-bottom:2mm;">
          <h3>2. 破解“真实工业数据荒”：第一视角与外骨骼迁移</h3>
          <p class="small">工厂不愿长期停线给你采遥操作数据。2026年主流破局法是<strong>“跨本体无真机预训练”</strong>：借助<strong>MANUS数据手套</strong>与<strong>GEAR DexUMI穿戴式外骨骼</strong>采集人类工匠的第一视角双手灵巧操作视频，直接迁移映射至21自由度工业灵巧手；配合上海AI Lab <strong>InternData</strong>与NVIDIA Cosmos合成物理视频，让新工位微调样本量暴降90%。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>3. 端侧极速推理：绝对不能依赖云端RTT</h3>
          <p class="small">在深矿、核设施与高频防撞产线，50ms的云端网络抖动就是一次撞机事故。<strong>NVIDIA Jetson AGX Thor (T5000)</strong>凭借2,070 FP4 TFLOPS端侧算力，加上TensorRT FP4/FP8量化与Action Chunking（动作块异步预测），使百亿级WAM/VLA模型得以100%运行在机器人本体内部，实现断网自治。</p>
        </div>
        <div class="card card-accent-navy">
          <h3>4. 自动化控制论与大模型的“快慢融合接口”</h3>
          <p class="small">最前沿的工业落地方案绝不用大模型直接输出电机PWM！而是采用<strong>System 2 (10-50Hz WAM语义与轨迹生成) + System 1 (1kHz C++/EtherCAT阻抗/MPC内环)</strong>。当WAM输出期望末端位姿与接触力参考轨迹后，底层控制器保证绝对动力学稳定、关节限位与力矩安全边界（CBF控制障碍函数）。</p>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 8: CH2 PART 2 - DEXTEROUS HANDS, TACTILE & SIM2REAL ====================
    h, f = page_chrome("CHAPTER 02", "核心技术栈(二)：触觉灵巧手与Sim2Real飞轮", 8)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">TECH STACK DEEP DIVE II // TACTILE DEXTEROUS HANDS &amp; SIM2REAL FLYWHEEL</span>
          <h1>技术栈深水区(二)：触觉灵巧手、高爆发执行器与Sim2Real数据飞轮</h1>
        </div>
        <div class="tag">手眼力触闭环</div>
      </div>

      <p>如果说WAM是“大脑”，那么<strong>占整机BOM成本20%–30%的多指触觉灵巧手</strong>与<strong>高爆发直线/旋转关节</strong>就是决定工业产线能否真正替代人手的“物理咽喉”。没有精细触觉反馈，机器人抓鸡蛋会捏碎、插FPC排线会折断、拧精密螺钉会滑牙。</p>

      <div class="chart-wrap">
        {c5}
      </div>

      <h2 class="blue">为什么“触觉+Sim2Real”是未来五年壁垒最深的工程矿脉？</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:18%;">核心攻坚模块</th>
            <th style="width:41%;">当前工业/特种产线卡脖子痛点</th>
            <th style="width:41%;">2026前沿工程解法与高价值方向</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>灵巧手驱动与<br/>微机电结构</strong></td>
            <td>手指空间极窄，集成15–21个自由度（如天机GENTO 21-DoF手）时，微空心杯电机发热、腱绳蠕变松弛、寿命短（难超百万次抓握）。</td>
            <td><strong>微型行星滚柱丝杠+连杆混动</strong>提升刚度与负载；模块化指尖快拆维护设计；基于电机电流环的“无传感器拟力估计”与力矩前馈补偿。</td>
          </tr>
          <tr>
            <td><strong>多模态视触觉与<br/>六维力融合</strong></td>
            <td>传统机器人在“手眼遮挡”下盲抓即废；纯视触觉(GelSight/DIGIT)硅胶易划伤老化，而纯压阻皮肤空间精度不足。</td>
            <td><strong>跨尺度异构融合：</strong>腕部高精度六维力/力矩传感器（测宏观接触碰撞）+ 指腹耐用磁电/高弹性视触觉皮肤（测微观滑移与纹理），输入统一编码器。</td>
          </tr>
          <tr>
            <td><strong>接触密集型<br/>Sim2Real仿真</strong></td>
            <td>刚体仿真极易出现穿透抖动，且柔性线缆、摩擦系数与硅胶形变的仿真与现实存在巨大Sim-to-Real Gap。</td>
            <td>利用<strong>Isaac Lab (PhysX 5)</strong>与<strong>MuJoCo MJX</strong>在GPU上实现万倍并行软体/触觉渲染，对摩擦、阻尼、质心偏移与视觉噪声施加大规模域随机化。</td>
          </tr>
          <tr>
            <td><strong>真机失败驱动<br/>数据飞轮</strong></td>
            <td>99%成功率在工业里等于不可用（每天产线停机几十次），最后1%长尾Corner Case极难靠纯仿真覆盖。</td>
            <td>建立<strong>“Shadow Mode影子录包 + 失败片段自动切分 → 仿真中复刻该故障几何场景扩增1000倍 → 强化学习RL微调回传”</strong>的产线自进化闭环。</td>
          </tr>
        </tbody>
      </table>

      <div class="thesis-box amber" style="margin-top:1.5mm;">
        <strong>产业趋势预判：</strong>全球触觉灵巧手市场正以16%–28% CAGR从2026年的约$1.1B迈向2035年的$3.0B–$4.8B。谁能把“20自由度+指尖触觉+抗百万次工业疲劳寿命”的手部总成BOM压到$2,000以内，谁就掌握了中国3C与全球制造业自动化替换的总开关。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 9: CH2 PART 3 - COMMERCIAL ROI, RAAS & COMPLIANCE MOATS ====================
    h, f = page_chrome("CHAPTER 02", "商业闭环、RaaS经济账与工业合规护城河", 9)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">UNIT ECONOMICS &amp; NON-ALGORITHMIC MOATS // HOW PHYSICAL AI MAKES MONEY</span>
          <h1>商业闭环真相：单位经济账（TCO）、RaaS模式与四大非算法护城河</h1>
        </div>
        <div class="tag">商业ROI与壁垒</div>
      </div>

      <p>许多纯AI学术团队做机器人创业之所以阵亡，是因为他们只关注“模型成功率”，却从未替工厂厂长或能源矿主算过一笔真实的<strong>资产折旧与全生命周期运营账（TCO）</strong>。2026年工业与特种物理AI正在形成极为冷静且残酷的商业筛选规则。</p>

      <div class="chart-wrap">
        {c6}
      </div>

      <h2 class="blue">超越代码的“四大非算法护城河”（决定谁能拿到大客户复购订单）</h2>
      <div class="grid-2">
        <div class="card card-accent-navy" style="margin-bottom:2.2mm;">
          <h3>护城河 01：行业准入级特种硬认证壁垒</h3>
          <p class="small">算法GitHub开源三个月就能被追平，但认证壁垒动辄构筑18–36个月护城河：石化油气区必须通过<strong>ATEX / IECEx防爆认证</strong>；半导体晶圆厂要求<strong>ISO Class 3/4微粒零析出与ESD防静电认证</strong>；人机混行车间必须满足<strong>ISO 10218 / ISO 13482功能安全与碰撞功率限制</strong>。跳过认证谈商业化全是空中楼阁。</p>
        </div>
        <div class="card card-accent-us" style="margin-bottom:2.2mm;">
          <h3>护城河 02：无缝接入工业现场总线与MES/PLC</h3>
          <p class="small">客户不会为了用你的机器人而重写整条产线的MES与PLC系统。真正能规模化交付的团队，必须彻底吃透<strong>EtherCAT、PROFINET、OPC-UA、Modbus及半导体SECS/GEM协议</strong>，使物理AI单元像一台即插即用的“高智商CNC数控机床”般接入工厂调度中枢与数字孪生系统。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>护城河 03：从卖硬件转向RaaS与数据流订阅</h3>
          <p class="small">单台特种四足或工业人形售价$3万–$12万，直接买断拉长客户审批周期。借鉴ANYbotics <strong>Shift</strong>模式，将硬件封装为<strong>按月/按工时付费的RaaS（机器人即服务）</strong>或“自动生成热斑/腐蚀/良率诊断报告的数据流”，可将毛利率从硬件制造的25%–35%抬升至55%+，并锁定长期续费。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>护城河 04：MTBF可靠性工程与极速维保体系</h3>
          <p class="small">在立讯或BMW产线，1台机器人故障停摆可能拖垮整条节拍线。头部团队已把<strong>预测性维护（关节温升/电流谐波异常预警）、5分钟模块化快换手爪/电池、以及云边协同远程接管（Tele-assist兜底极小概率死锁）</strong>作为标配——“99%自主闭环 + 1%远程秒级人工脱困”才是2026年最务实的商业终局。</p>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 10: CH3 - GLOBAL/SHENZHEN ECOSYSTEM & COMPENSATION ====================
    h, f = page_chrome("CHAPTER 03", "全球与湾区产业图谱、代表企业与薪酬溢价", 10)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">ECOSYSTEM BENCHMARK &amp; TALENT PREMIUM // US, SHENZHEN &amp; SOUTH KOREA</span>
          <h1>全球与深圳南山产业版图、核心企业动态及工程薪酬实证（2026）</h1>
        </div>
        <div class="tag">产业版图与薪酬</div>
      </div>

      <p>截至2026年11月，全球物理AI的人才与资本正呈现出剧烈的地理集聚：美国湾区主导基础大模型与高估值股权溢价，韩国以财阀重工内循环消化，而<strong>深圳（机器人总产值突破2,400亿元，全国第一）尤其是南山区，已成为全球工程密度最高、融资与量产闭环最快的具身硬科技极核</strong>。</p>

      <div class="chart-wrap">
        {c7}
      </div>

      <h2 class="blue">2026 工业与特种物理AI核心标的企业深度透视（重点覆盖南科大15km湾区集群）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:17%;">标的企业 / 坐标</th>
            <th style="width:24%;">2026最新融资 / 商业里程碑</th>
            <th style="width:31%;">核心工业 / 特种闭环技术卡位</th>
            <th style="width:28%;">对自动化人才的能力偏好与溢价</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>逐际动力 LimX</strong><br/><span class="badge b-cn">深圳南山</span></td>
            <td>2026年完成<strong>2亿美元B轮+近2亿美元Pre-IPO轮</strong>（估值150亿元），手握数千台海外批量订单推进IPO。</td>
            <td>全栈自研端到端具身大脑+三层运控架构；多形态轮足与双足平台在复杂地形与工业搬运稳居一线。</td>
            <td>极度看重C++实时控制、全身MPC/RL运控、Sim2Real泛化及端侧工程部署能力。</td>
          </tr>
          <tr>
            <td><strong>众擎机器人 SEER</strong><br/><span class="badge b-cn">深圳南山</span></td>
            <td>获京东/宁德时代等加注；2026年底推<strong>10亿元生态计划</strong>，<strong>T800进入立讯精密真实产线</strong>闭环作业。</td>
            <td>高爆发力本体关节+硬核Sim2Real运控算法；实现产线自主接单、导航、取料、配送全流程考勤。</td>
            <td>急需嵌入式驱动、动力学标定、真机数据闭环与VLA现场工程落地复合型研发。</td>
          </tr>
          <tr>
            <td><strong>优必选 &amp; 越疆</strong><br/><span class="badge b-cn">深圳南山</span></td>
            <td>优必选“人形第一股”三线放量；越疆深化港/A资本布局，协作臂+具身覆盖<strong>3C/汽车/半导体15+行业</strong>。</td>
            <td>优必选自建工业大模型(Thinker VLA)+汽车工厂实训；越疆主打高精协作与多负载柔性制造闭环。</td>
            <td>偏爱力控精密装配、视觉伺服、工业总线协议与多机协同产线集成工程师。</td>
          </tr>
          <tr>
            <td><strong>云深处 &amp; 宇树</strong><br/><span class="badge b-cn">杭州/国内</span></td>
            <td>云深处位列IDC工业机器狗营收前列；宇树G1/H系列($1.5万起)打破价格壁垒并入选NVIDIA GR00T参考本体。</td>
            <td>云深处深耕50°C+极温/矿山/电网/消防特种闭环(X30/M20S)；宇树构建全球性价比最高敏捷具身硬件底座。</td>
            <td>无GPS激光/视觉SLAM、复杂地形强化学习控制、极低延迟固件与硬件协同人才。</td>
          </tr>
          <tr>
            <td><strong>Figure / BD /<br/>ANYbotics / PI</strong><br/><span class="badge b-us">欧美</span></td>
            <td>Figure 03@BMW常态化运行(中位年薪$25.5万)；现代电动Atlas锁定HMGMA；ANYmal X交付防爆Shift服务。</td>
            <td><strong>Helix 02 / π<sub>0.7</sub> / GR00T 2</strong>定义全球WAM与长程灵巧操作范式；ANYbotics垄断防爆特种巡检。</td>
            <td>顶尖PhD/System工程师总包$30万-$65万+，看重顶会(RSS/CoRL/ICRA)与硬核开源履历。</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 11: CH4 PART 1 - GLOBAL TOP 10 LABS HEATMAP ====================
    h, f = page_chrome("CHAPTER 04", "全球顶尖工业与特种物理AI实验室矩阵", 11)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">GLOBAL GRADUATE &amp; LAB MATRIX // WHERE TO MASTER CLOSED-LOOP PHYSICAL AI</span>
          <h1>深造靶向：全球十大工业与特种物理AI顶尖实验室及硕博申请矩阵</h1>
        </div>
        <div class="tag">全球顶尖实验室</div>
      </div>

      <p>若立志成为工业与特种物理AI的下一代架构师，硕博阶段选对<strong>“兼具硬核动力学控制传统 + 前沿WAM大模型算力 + 真实工业/特种硬件平台”</strong>的实验室至关重要。以下矩阵剔除纯虚拟视觉组，专门锁定真实物理闭环的全球十大圣殿。</p>

      <div class="chart-wrap">
        {c8}
      </div>

      <h2 class="blue">美、欧、韩与校内核心靶向实验室及南科大自动化精准套磁清单</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:17%;">靶向院校 / 实验室</th>
            <th style="width:27%;">领衔PI与王牌工业/特种研究方向</th>
            <th style="width:25%;">对应项目与资助性价比</th>
            <th style="width:31%;">南科大自动化本科生申请与破冰攻略</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>ETH Zürich</strong><br/>RSL / ASL <span class="badge" style="background:#6D28D9;">特种第一</span></td>
            <td>Marco Hutter（四足与防爆特种机器人的全球圣殿，ANYbotics摇篮）、Roland Siegwart（地下/空中自主探索）。</td>
            <td>Robotics, Systems and Control (RSC) 硕士；学费极低(~1,500瑞郎/年)，PhD全薪极高。</td>
            <td><strong>极端特种首选！</strong>极其看重刚体动力学、ROS/C++工程及Isaac Lab/足式Sim2Real实战录像，强烈建议大三冲刺暑研。</td>
          </tr>
          <tr>
            <td><strong>CMU RI</strong><br/>机器人研究所 <span class="badge b-us">全能第一</span></td>
            <td>Deepak Pathak、Guanya Shi（全身灵巧与敏捷控制）、Nancy Pollard（手部触觉操作）、Sebastian Scherer（极限飞行/矿洞）。</td>
            <td>MSR（科研强，易转博）、MRSD（工程量产导向极契合工业界）、PhD全奖。</td>
            <td><strong>南科大最友好神校之一</strong>；MRSD适合冲硅谷/Figure/Tesla；MSR务必早套RI导师并展示真机闭环视频。</td>
          </tr>
          <tr>
            <td><strong>Stanford / MIT /<br/>UC Berkeley</strong></td>
            <td>Stanford (Karen Liu/Chelsea Finn/Fei-Fei Li)；MIT (Russ Tedrake/Pulkit Agrawal)；UCB (Sergey Levine/Ken Goldberg)。</td>
            <td>全奖PhD为主（$4万-$5万/年津贴）；UCB MEng 1年制工业跳板。</td>
            <td>需GPA 3.85+、ICRA/CoRL/RSS一作或知名开源(Isaac/LeRobot)重磅贡献+美校大牛暑研强推信。</td>
          </tr>
          <tr>
            <td><strong>UCSD / Georgia Tech</strong><br/><span class="badge b-us">高性价比强校</span></td>
            <td>UCSD Contextual Robotics（苏昊/王小龙，入选NVIDIA GR00T首批合作高校！）；GT IRIM（Aaron Young外骨骼/控制）。</td>
            <td>GT MS Robotics学费亲民且与南科大自控课程100%对齐；UCSD华人具身导师密集。</td>
            <td>极其认可南科大英文教学与早进组科研经历，是冲刺物理AI PhD与北美高薪工业界最稳健的黄金中坚梯队。</td>
          </tr>
          <tr>
            <td><strong>KAIST / SNU</strong><br/><span class="badge b-kr">亚洲全奖高地</span></td>
            <td>KAIST（HUBO人形团队、Physical AI Korea主办方、KIST联合实验室）；SNU（双足步态、触觉灵巧手与三星/现代产线合作）。</td>
            <td><strong>近乎100%全免学费+RA月津贴</strong>，全英文授课，零财务压力无缝对接国际顶会。</td>
            <td>看重控制数学基础+Sim2Real代码能力；直接邮件套磁教授即可，非常适合作为直博或中转欧美顶校的高ROI跳板。</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 12: CH4 PART 2 - SUSTECH AIM ASYMMETRIC PLAYBOOK ====================
    h, f = page_chrome("CHAPTER 04", "南科大自动化(AIM)专属破局：控制底座×物理AI全栈", 12)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">SUSTECH AIM ASYMMETRIC PLAYBOOK // TURNING AUTOMATION INTO AN UNFAIR ADVANTAGE</span>
          <h1>南科大自动化(AIM)专属破局：把“控制+机电”基因锻造成物理AI核心壁垒</h1>
        </div>
        <div class="tag">南科大定制杠杆</div>
      </div>

      <div class="thesis-box amber">
        <strong>认知纠偏：</strong>在工业与特种物理AI时代，纯计算机学生面对电机发热、非线性摩擦、接触抖动和EtherCAT丢包往往束手无策；而传统机械学生又写不出高质量PyTorch扩散策略与C++多线程架构。南科大<strong>自动化与智能制造学院（AIM，依托“控制科学与工程”081100一级学科及控制科学技术中心、设计智造中心）</strong>自带“全英文环境 + 早进组科研 + 深圳南山具身走廊”三重稀缺红利，是全国最容易跨界炼成“物理AI闭环全栈物种”的本科基地之一。
      </div>

      <h2 class="blue">1. 四步锻造“南科大AIM不对称全栈竞争力”</h2>
      <div class="grid-2">
        <div class="card card-accent-navy" style="margin-bottom:2mm;">
          <h3>杠杆一：课程重组——“自控底座 × CSE/MEE硬核跨选”</h3>
          <p class="small">在学透学院核心课（自动控制原理、现代控制理论、信号与系统、传感与检测、智能制造）的同时，务必跨系修读<strong>CSE（深度学习、计算机视觉、强化学习、操作系统/并发编程）</strong>与<strong>MEE（机器人学、机构学与精密制造）</strong>。特别推荐结合校内<strong>全驱系统控制理论思想（段广仁院士团队特色）</strong>与MPC/WBC，建立超越纯调参派的“非线性系统稳定性数学直觉”。</p>
        </div>
        <div class="card card-accent-us" style="margin-bottom:2mm;">
          <h3>杠杆二：提前18个月进组——瞄准学院具身与智控一线团队</h3>
          <p class="small">重点关注AIM学院<strong>ACT Lab（在世界人形机器人运动会、多模态灵巧手抓取、全双工交互与RL控制领域频获佳绩）</strong>、多智能体协同与无人系统课题组、以及CSE/MEE具身方向PI。大二下携带你复现好的1个<strong>Isaac Lab或LeRobot完整代码仓库</strong>去敲门，主动承担真机标定、力控底层驱动与数据采集管线——青年PI最缺“既懂焊线调PID又能写PyTorch”的靠谱本科生。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>杠杆三：收割“南山15公里产教融合走廊”</h3>
          <p class="small">从创园出发半小时通勤圈即覆盖<strong>逐际动力、众擎机器人、优必选、越疆、大疆、腾讯Robotics X及固高科技（校企联培深度合作方）</strong>。大三期间利用深圳独特地缘争取<strong>每周2-3天日常实习</strong>，哪怕先从产线数据回流、工控上位机、灵巧手耐久测试或仿真环境搭建做起，接触一次真实工业BOM与现场噪声，面试时即可碾压95%只跑过仿真玩具的同龄人。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>杠杆四：用英文视频Portfolio代替空洞简历</h3>
          <p class="small">物理AI是最适合用<strong>“硬核可视化证据”</strong>说话的领域。不要只写“熟悉ROS2和强化学习”，要在GitHub Pages置顶3个20秒一镜到底的真实闭环视频（不剪辑！）：① 仿真到真机零样本迁移过障碍；② 六维力控制插装弹性/精密件抗扰动恢复；③ 端侧Jetson离线帧率与延迟实测曲线。这样的个人主页对CMU/ETH导师和湾区独角兽VP具有绝对说服力。</p>
        </div>
      </div>

      <h2 class="blue" style="margin-top:2.2mm;">2. 三类工程物种能力对比：为什么工业界愿为“闭环全栈生”支付45%溢价？</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:17%;">技术能力层</th>
            <th style="width:26%;">纯软件 / 大模型转岗生</th>
            <th style="width:26%;">传统机械 / 工业PLC生</th>
            <th style="width:31%;">南科大AIM物理AI闭环全栈生（目标形态）</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>感知与WAM大脑</strong></td>
            <td>熟练微调VLM/VLA，但忽视图像延迟与物理形变约束。</td>
            <td>仅会固定阈值工业2D视觉，无法应对非结构化散乱来料。</td>
            <td><strong>打通π<sub>0</sub>/GR00T流匹配微调 + 视触觉/六维力异构输入 + TensorRT端侧加速。</strong></td>
          </tr>
          <tr>
            <td><strong>实时控制与机电</strong></td>
            <td>把真机当黑盒Gym环境，动辄引发关节震荡或撞机保护。</td>
            <td>精熟PLC梯形图与PID调参，但缺乏自适应与泛化策略。</td>
            <td><strong>精通1kHz C++/EtherCAT阻抗控制 + MPC/WBC全身动力学 + CBF安全兜底。</strong></td>
          </tr>
          <tr>
            <td><strong>系统闭环与落地</strong></td>
            <td>停留在仿真Demo或遥操作录包，难以过工业现场MTBF关。</td>
            <td>懂产线节拍与治具，但换线需数周人工重编，边际成本高。</td>
            <td><strong>能搭建Isaac Lab合成数据飞轮 + 真机失败回流闭环 + 对齐产线节拍与ROI账。</strong></td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 13: CH4 PART 3 - 24-30 MONTH ROADMAP & CURRICULUM ====================
    h, f = page_chrome("CHAPTER 04", "工业与特种物理AI硬核自学与实战路线图", 13)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CURRICULUM &amp; EXECUTION ROADMAP // 24–30 MONTH COMBAT PLAN</span>
          <h1>从大二小白到工业/特种物理AI主力：硬核资源矩阵与30个月作战图</h1>
        </div>
        <div class="tag">自学圣经与路线图</div>
      </div>

      <p>面向工业与特种闭环，学习必须严禁“只看网课不碰真机/仿真器”。以下甘特图与精选技术栈严格按照<strong>“先动力学与实时总线、再GPU大规模Sim2Real、后视触觉VLA与端侧量化”</strong>的工程因果顺序编排。</p>

      <div class="chart-wrap">
        {c9}
      </div>

      <h2 class="blue">2026 工业与特种物理AI核心开源栈、课程与必读论文精选表</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:14%;">技术模块</th>
            <th style="width:45%;">2026 硬核开源仓库 / 神课 / 教材（直击本质）</th>
            <th style="width:41%;">必须产出的可验收实战交付物（Deliverables）</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>动力学与<br/>实时控制底座</strong></td>
            <td>• <strong>MIT 6.8210</strong> (Russ Tedrake《欠驱动机器人》) &amp; <strong>Modern Robotics</strong><br/>• <strong>B站 DR_CAN</strong> (LQR/卡尔曼/MPC推导) &amp; 古月居ROS2<br/>• <span class="mono">stack-of-tasks/pinocchio</span> (C++刚体动力学)、<span class="mono">ros-controls/ros2_control</span></td>
            <td>手写C++四足/机械臂动力学正逆解与<strong>1kHz阻抗柔顺控制器</strong>，在真实低成本机械臂或电机平台上验证碰撞顺从与力矩限幅。</td>
          </tr>
          <tr>
            <td><strong>GPU仿真与<br/>Sim2Real RL</strong></td>
            <td>• <span class="mono">isaac-sim/IsaacLab</span> &amp; <span class="mono">leggedrobotics/legged_gym</span> (ETH神库)<br/>• <span class="mono">unitreerobotics/unitree_rl_gym</span> &amp; <span class="mono">google-deepmind/mujoco</span><br/>• <strong>ETH RSL《Robot Dynamics》</strong> &amp; <strong>UC Berkeley CS285</strong></td>
            <td>在单张RTX 4090上用PPO完成轮足/四足复杂楼梯盲走或机械臂抗扰抓取训练，加入摩擦/质心域随机化并实现<strong>零样本Sim2Real迁移</strong>。</td>
          </tr>
          <tr>
            <td><strong>WAM/VLA与<br/>视触觉操作</strong></td>
            <td>• <span class="mono">huggingface/lerobot</span>、<span class="mono">Physical-Intelligence/openpi</span> (π<sub>0</sub>)<br/>• <span class="mono">NVIDIA/Isaac-GR00T</span> &amp; <span class="mono">nvidia-cosmos</span><br/>• 必读：<em>Diffusion Policy</em>、<em>π<sub>0</sub></em>、<em>GR00T 2</em>、<em>GelSight视触觉系列</em></td>
            <td>用LeRobot/openpi复现柔性插拔或精密分拣任务，结合低成本触觉传感器完成盲视/遮挡下插装，并导出<strong>TensorRT FP8端侧推理延迟报告</strong>。</td>
          </tr>
          <tr>
            <td><strong>特种巡检与<br/>工程合规协议</strong></td>
            <td>• <span class="mono">hku-mars/FAST-LIO2</span> (紧耦合LiDAR-惯导无GPS SLAM经典)<br/>• 必读：<em>ANYmal Parkour / Perceptive Locomotion (ETH RSL)</em><br/>• 了解：EtherCAT实时内核(<span class="mono">PREEMPT_RT</span>)、IECEx防爆与ISO 13482安全规范</td>
            <td>在校园地下车库/楼梯/复杂昏暗走廊用手持或移动底盘跑通<strong>FAST-LIO2实时建图+路径规划闭环</strong>，形成可迁移至矿山/园区巡检的原型。</td>
          </tr>
        </tbody>
      </table>

      <div class="thesis-box" style="margin-top:1.5mm;">
        <strong>高效启动动作（本周即可执行）：</strong>不要等买齐几万元设备再开始！用学校实验室电脑或云端GPU跑通 <strong>MuJoCo / Isaac Lab</strong>，并用几百元舵机机械臂搭一套 <strong>LeRobot</strong> 桌面闭环——先跑通最小闭环，再逐步升级到六维力传感器、灵巧手与四足真机。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 14: CH5 PART 1 - 4 ACTIONABLE ARCHITECTURE BLUEPRINTS ====================
    h, f = page_chrome("CHAPTER 05", "四大可落地工业与特种闭环系统架构蓝图", 14)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">ENGINEERING BLUEPRINTS // FOUR PRODUCTION-GRADE CLOSED-LOOP ARCHITECTURES</span>
          <h1>工程实战模板：四大高附加值工业与特种物理AI闭环系统蓝图</h1>
        </div>
        <div class="tag">系统架构蓝图</div>
      </div>

      <p>为了帮助研发团队与南科大同学直接把理念转化为可落地的科研课题或工程原型，本章沉淀出四套已在2026年一线场景得到验证的<strong>生产级闭环系统架构蓝图</strong>，明确拆解每一套系统的传感输入、双环控制与安全兜底边界。</p>

      <div class="grid-2">
        <div class="card card-accent-cn" style="margin-bottom:2.4mm;">
          <h3>蓝图 A：汽车/3C多指灵巧手“力-位混合VLA”装配单元</h3>
          <ul class="clean small">
            <li><strong>核心场景：</strong>FPC排线插接、线束分拣、异形件精密组装。</li>
            <li><strong>慢闭环 (20–50Hz)：</strong>双目腕部相机+指尖视触觉特征图输入π<sub>0.7</sub>/GR00T 2微调模型，输出未来0.3s连续末端位姿与期望接触力曲线。</li>
            <li><strong>快闭环 (1kHz C++ RTOS)：</strong>经由EtherCAT读取六维腕力与关节编码器，运行导纳/阻抗控制器跟踪接触力，一旦超过阈值(如&gt;15N)毫秒级柔顺退让，杜绝压碎精密器件。</li>
          </ul>
        </div>
        <div class="card card-accent-us" style="margin-bottom:2.4mm;">
          <h3>蓝图 B：半导体先进封装“洁净室移动操作单元 (CMM)”</h3>
          <ul class="clean small">
            <li><strong>核心场景：</strong>CoWoS/HBM封装车间异形晶圆盒/基板跨机台自动上下料。</li>
            <li><strong>硬件约束：</strong>全封闭正压/负压微粒抑制腔体（ISO Class 3-4）、导电防静电涂层、低振动全向AMR底盘。</li>
            <li><strong>双级精定位闭环：</strong>宏观2D/3D LiDAR SLAM导航至机台±10mm区域 → 腕部激光位移+视觉基准点闭环伺服，实现<strong>±0.05mm对准与&lt;0.1g微振抑制抓取</strong>，并与厂内MES通过SECS/GEM握手。</li>
          </ul>
        </div>
        <div class="card card-accent-kr" style="margin-bottom:2.4mm;">
          <h3>蓝图 C：无GPS矿山/防爆化工“离线自主四足/轮足巡检系统”</h3>
          <ul class="clean small">
            <li><strong>核心场景：</strong>井下巷道监测、海上平台/炼化厂Ex防爆区24/7自动巡检。</li>
            <li><strong>抗拒止感知闭环：</strong>3D LiDAR + IMU + 毫米波雷达紧耦合（FAST-LIO架构），完全脱离GPS与Wi-Fi建图；腿足RL感知运控实时识别湿滑油污、格栅铁网与碎石塌方。</li>
            <li><strong>业务诊断闭环：</strong>机械臂搭载声学麦克风阵列+红外热像仪+气体探头，端侧轻量视觉模型自动识别跑冒滴漏与仪表读数异常，本地缓存待回传。</li>
          </ul>
        </div>
        <div class="card card-accent-navy" style="margin-bottom:2.4mm;">
          <h3>蓝图 D：基于Isaac Lab的“产线失败驱动Sim2Real数据工厂”</h3>
          <ul class="clean small">
            <li><strong>核心痛点解决：</strong>破解真机试错昂贵与99%→99.99%长尾良率爬坡难题。</li>
            <li><strong>闭环流水线：</strong>① 真机遇到滑脱/卡死时触发Shadow Buffer自动录制前5秒全传感器(图像+力觉+关节扭矩)ROS Bag；② 自动反演故障物体位姿并导入USD仿真场景；③ 在GPU集群生成1,000组光照/摩擦/偏位扰动合成数据；④ 增量RL/Flow Matching微调后灰度OTA推送至产线验证。</li>
          </ul>
        </div>
      </div>

      <h2 class="blue">四大工程蓝图关键接口与实时性预算对照（Real-Time Budget）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:20%;">闭环子系统</th>
            <th style="width:16%;">运行频率/延迟</th>
            <th style="width:26%;">标准物理通信/软件接口</th>
            <th style="width:38%;">绝对安全冗余机制（Fail-Safe边界）</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>底层力矩/阻抗伺服环</strong></td>
            <td><span class="mono">1–2 kHz (&lt;1 ms)</span></td>
            <td>Linux PREEMPT_RT + EtherCAT / CAN-FD</td>
            <td>硬件Watchdog看门狗 + 关节电流/力矩硬限幅 + 急停双通道继电器</td>
          </tr>
          <tr>
            <td><strong>全身平衡 / SLAM状态估计</strong></td>
            <td><span class="mono">200–500 Hz</span></td>
            <td>Pinocchio / C++共享内存 / ROS2 Zero-Copy</td>
            <td>多传感器互检（IMU失真或LiDAR退化时自动降速悬停/驻立）</td>
          </tr>
          <tr>
            <td><strong>WAM / VLA 认知与动作规划</strong></td>
            <td><span class="mono">10–50 Hz (20-80ms)</span></td>
            <td>Jetson Thor TensorRT FP4/FP8 + Action Chunk</td>
            <td>CBF控制障碍函数过滤危险轨迹（越过工作包络即被底层截断）</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 15: CH5 PART 2 - EVOLUTION, RISKS & DUE DILIGENCE ====================
    h, f = page_chrome("CHAPTER 05", "2026–2035演进三大拐点、核心风险与避坑评估", 15)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">2026–2035 TRAJECTORY &amp; RISK RADAR // SEPARATING REAL MOATS FROM HYPE</span>
          <h1>未来十年演进三大拐点、五大产业风险及项目/择业尽调清单</h1>
        </div>
        <div class="tag">拐点与反泡沫</div>
      </div>

      <p>任何高成长硬科技赛道在爆发前夜都会伴随剧烈估值泡沫与路线分化。站在2026年末展望未来十年，识别出真正的时间节点与工程陷阱，能让你在择业、科研选题与投资判断上避开90%的无效消耗。</p>

      <h2 class="blue">1. 2026–2035 工业与特种物理AI闭环三大确定性演进拐点</h2>
      <div class="grid-3">
        <div class="card card-accent-cn">
          <div class="mono" style="font-size:7.6pt; color:#D95D24; font-weight:700;">WAVE 01 // 2026–2027</div>
          <h3>车间考勤与特种RaaS验证期</h3>
          <p class="small">半结构化汽车分拣、3C上下料与防爆/电力巡检率先实现规模化双班考勤；硬件价格下探，行业淘汰掉所有“只做演示视频、无真实客户复购订单”的本体公司。</p>
        </div>
        <div class="card card-accent-us">
          <div class="mono" style="font-size:7.6pt; color:#1D4ED8; font-weight:700;">WAVE 02 // 2028–2030</div>
          <h3>触觉灵巧手降本与WAM泛化奇点</h3>
          <p class="small">20-DoF耐疲劳视触觉灵巧手BOM跨过工业甜蜜点；跨本体世界动作模型实现“新工厂换线&lt;2小时零代码适应”，半导体后道封装与精密3C装配大规模替代刚性专机。</p>
        </div>
        <div class="card card-accent-kr">
          <div class="mono" style="font-size:7.6pt; color:#0F766E; font-weight:700;">WAVE 03 // 2031–2035</div>
          <h3>异构集群自主工厂与无人极限作业</h3>
          <p class="small">工厂内出现“1名人类系统架构师协同调度50台轮臂/人形/AMHS机器”的自治态；深海海工、核设施运维与高危矿山全面迈向常态化无人闭环，构筑$600B超级产业。</p>
        </div>
      </div>

      <h2 style="margin-top:2.5mm;">2. 必须警惕的五大工业/特种物理AI伪需求与工程陷阱</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:20%;">高频陷阱类型</th>
            <th style="width:42%;">典型错误表象（为什么会死在半路）</th>
            <th style="width:38%;">理性破局对策</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>陷阱一：唯人形形态论</strong></td>
            <td>在平坦洁净室内强行用高成本双足去做轮式+机械臂能做得更快更稳的事，白白牺牲载荷与续航。</td>
            <td>坚持<strong>任务第一性</strong>：按场景选轮臂复合、四足、履带或双足，不迷信单一形态。</td>
          </tr>
          <tr>
            <td><strong>陷阱二：忽略节拍与MTBF</strong></td>
            <td>动作看似酷炫但单次循环耗时是人手的3倍，或连续工作半天电机过热报警。</td>
            <td>研发第一天就锚定<strong>节拍(Cycle Time)与热冗余</strong>，把MTBF纳入核心KPI。</td>
          </tr>
          <tr>
            <td><strong>陷阱三：无失败回流闭环</strong></td>
            <td>依赖雇佣百人遥操作团队手工采集死板动作，模型上线后无法从产线异常中自进化。</td>
            <td>构建低成本第一视角人类示教+真实产线Failure自动触发Sim2Real扩增管线。</td>
          </tr>
          <tr>
            <td><strong>陷阱四：低估合规认证周期</strong></td>
            <td>产品做好才发现防爆、ESD洁净或功能安全不过关，被迫整机推倒重做硬件腔体。</td>
            <td><strong>合规左移：</strong>在立项结构设计(ID/ME)阶段即冻结ATEX/ISO认证边界。</td>
          </tr>
          <tr>
            <td><strong>陷阱五：伪端侧伪闭环</strong></td>
            <td>演示时后台藏着5张云端4090与工程师手柄遥控（Wizard of Oz），无法断网自治。</td>
            <td>所有核心演示与考核强制<strong>拔掉网线、纯端侧算力实时运行</strong>并公开延迟曲线。</td>
          </tr>
        </tbody>
      </table>

      <div class="card-dark" style="margin-top:2mm; padding:3mm 4mm;">
        <div style="font-size:9pt; font-weight:700; color:#F59E0B; margin-bottom:1.2mm;">★ 个人择业 / 选实验室“六问尽调清单”（面试前必问）</div>
        <p class="small" style="margin:0;">① 你们目前有多少台机器在<strong>真实工厂/极端现场连续双班考勤</strong>，MTBF是多少小时？ ② 末端执行器用刚性夹爪还是带<strong>力觉/触觉反馈的灵巧手</strong>？ ③ 你们的<strong>WAM/VLA推理是否100%运行在端侧芯片</strong>，控制频率几Hz？ ④ 现场失败案例如何自动回流到<strong>Sim2Real微调</strong>？ ⑤ 客户买单算的是替人账、良率账还是避免停机账？ ⑥ 我进组后能否接触到<strong>真机硬件与底层C++控制链路</strong>？</p>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 16: CH5 PART 3 - ACTION MATRIX & MANIFESTO ====================
    h, f = page_chrome("CHAPTER 05", "十年行动纲领与建造者结语", 16)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">ACTION MANIFESTO // 2026–2035 STRATEGIC POSITIONING FOR BUILDERS</span>
          <h1>工业与特种物理AI闭环五年-十年行动纲领与战略结语</h1>
        </div>
        <div class="tag">行动纲领与结语</div>
      </div>

      <p>工业与特种物理AI不是转瞬即逝的软件风口，而是横跨2026–2035年的<strong>重资产、硬物理、长周期工业革命</strong>。对站在深圳南山起跑线上的南科大自动化青年而言，以下五条细分切入姿态决定了你十年后在产业金字塔中的生态位高度。</p>

      <h2 class="blue">五大高护城河细分切入姿态总览表（选定一条，深扎三年）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:20%;">高壁垒细分靶点</th>
            <th style="width:14%;">爆发窗口 / 潜力</th>
            <th style="width:36%;">核心技术卡位与稀缺能力组合</th>
            <th style="width:30%;">推荐深造 / 职业落地去向</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>1. 多指触觉灵巧手与<br/>视触觉力控系统</strong></td>
            <td><span class="mono">2027–2030</span><br/><strong>BOM占20-30%</strong></td>
            <td>微机械结构 + 视触觉/六维力融合 + 1kHz阻抗柔顺控制 + 精密插拔VLA。</td>
            <td>Stanford SAIL / CMU RI / 逐际/众擎/越疆/PI/天机等核心灵巧操作团队。</td>
          </tr>
          <tr>
            <td><strong>2. 工业WAM端侧引擎<br/>与快慢双环架构</strong></td>
            <td><span class="mono">2026–2029</span><br/><strong>软件26-45% CAGR</strong></td>
            <td>Flow Matching策略 + TensorRT FP4/FP8端侧部署 + EtherCAT/CBF安全控制集成。</td>
            <td>NVIDIA Isaac/GR00T团队、Figure、华为2012/昇腾具身、UC Berkeley BAIR。</td>
          </tr>
          <tr>
            <td><strong>3. 半导体先进封装与<br/>3C洁净移动单元(CMM)</strong></td>
            <td><span class="mono">2027–2031</span><br/><strong>AMHS冲$6B+</strong></td>
            <td>ISO洁净/ESD机械防护 + 亚毫米激光视觉伺服 + 微振动抑制 + SECS/GEM调度。</td>
            <td>KAIST/SKKU半导体机器人联合体、三星/SK海力士AMHS、大湾区半导体装备龙头。</td>
          </tr>
          <tr>
            <td><strong>4. 极端特种四足/轮足<br/>与拒止环境自治</strong></td>
            <td><span class="mono">2026–2032</span><br/><strong>毛利55%+ RaaS</strong></td>
            <td>防爆(Ex)/IP68/耐辐射设计 + 无GPS紧耦合LIO-SLAM + 复杂废墟MPC/RL运控。</td>
            <td>ETH Zürich RSL / ANYbotics、云深处、国家能源/海洋特种无人装备研究院。</td>
          </tr>
          <tr>
            <td><strong>5. 接触密集型Sim2Real<br/>合成数据与评测基建</strong></td>
            <td><span class="mono">2026–2030</span><br/><strong>全行业卖铲人</strong></td>
            <td>Isaac Lab / MuJoCo软体接触物理对齐 + 大规模域随机化 + 自动化真机失败回放。</td>
            <td>MIT CSAIL / UCSD、上海AI Lab、大厂具身仿真底座及工业数字孪生独角兽。</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-3" style="margin:2.8mm 0 3mm 0;">
        <div class="card card-accent-us">
          <h3>给大二/大三同学的第一指令</h3>
          <p class="small">别再把时间耗在纯软件刷题或与本专业无关的浅层应用中。本学期立刻把 <strong>C++实时控制 + Isaac Lab仿真 + 一台真实机械臂/底盘</strong> 串成你的第一个物理闭环。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>用好深圳的物理世界密度</h3>
          <p class="small">北京有大模型密度，硅谷有资本与标准密度，而<strong>深圳南山拥有全球独一无二的硬件供应链与15分钟通勤可达的具身量产一线</strong>——走出去进车间，不要只坐在宿舍屏幕前。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>跨界才是最深的护城河</h3>
          <p class="small">未来十年最值钱的不是“只懂AI”或“只懂机械”，而是能够把<strong>物理规律（微分方程/力学）与智能表征（WAM/RL）在真实钢铁躯体上无缝缝合</strong>的系统架构师。</p>
        </div>
      </div>

      <div class="card-dark" style="margin-top:2.5mm; padding:4.2mm 5mm; border-left:4px solid #D95D24;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:2mm;">
          <div style="font-size:10.8pt; font-weight:900; color:#FFFFFF; letter-spacing:0.02em;">建造者结语：去触碰真实的摩擦力、扭矩与现场噪音</div>
          <div class="mono" style="font-size:7.4pt; color:#FDBA74;">CLOSED-LOOP PHYSICAL AI // RATIONAL &amp; RELENTLESS</div>
        </div>
        <p style="font-family:'Noto Serif CJK SC', serif; font-size:8.65pt; color:#E2E8F0; line-height:1.65; margin:0;">
          数字世界的智能已经趋于丰裕，而真实物理世界的每一个微米公差、每一牛顿接触力、每一处矿井粉尘与晶圆洁净度要求，依然无比诚实且冷酷。正因为物理定律无法被“提示词工程”绕过，<strong>工业与特种物理AI闭环</strong>才成为未来十年极少数能够容纳深厚工程复利、避开低维内卷的高附加值圣杯。当你站在南科大自动化学院的实验室里，一边调试着1kHz的EtherCAT力控环，一边微调着运行在端侧芯片上的世界动作模型，你就在亲手缝合硅基智能与物理文明的最后一道裂谷。<strong>敬畏物理约束，拥抱闭环飞轮——去成为让机器在真实世界中可靠运转的定义者。</strong>
        </p>
      </div>
      {f}
    </section>
    """)

    audit_script = """
    <script>
    (function() {
      const pages = Array.from(document.querySelectorAll('.page'));
      const report = pages.map((el, idx) => ({
        page: idx + 1,
        clientHeight: el.clientHeight,
        scrollHeight: el.scrollHeight,
        overflowPx: el.scrollHeight - el.clientHeight
      }));
      const pre = document.createElement('pre');
      pre.id = 'page-audit-data';
      pre.style.display = 'none';
      pre.textContent = JSON.stringify(report);
      document.body.appendChild(pre);
    })();
    </script>
    """

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>工业与特种物理AI闭环：高附加值产业格局、全栈架构与南科大自动化实战战略白皮书（2026–2035）</title>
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
    parser = argparse.ArgumentParser(description="Compile 16-page Industrial & Special Physical AI Closed-Loop Whitepaper PDF.")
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

    chrome_prof = SCRATCH_DIR / "_chrome_profile_physical_ai"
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
        # 1. Run DOM overflow audit via --dump-dom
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

        # 2. Export PDF via headless Chrome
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

        # 3. Verify page count & render PNG previews via PyMuPDF
        import fitz

        doc = fitz.open(str(out_pdf))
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
