# -*- coding: utf-8 -*-
"""
Build script for the 16-page Executive Strategy Whitepaper & Sophomore Growth Roadmap:
AI4DESE与认知数字孪生跃迁：南科大郑晓晨课题组调研、高附加值产业与大二自动化成长战略白皮书（2026–2035）
"""
import argparse
import os
import shutil
import subprocess
from pathlib import Path

import charts
from styles import CSS

SCRATCH_DIR = Path(__file__).resolve().parent
ROOT_DIR = SCRATCH_DIR.parent
PREVIEW_DIR = ROOT_DIR / "preview_pages"
OUT_HTML = SCRATCH_DIR / "report.html"
DEFAULT_OUT_PDF = ROOT_DIR / "南科大郑晓晨课题组调研与大二自动化成长战略白皮书_2026.pdf"
OUT_PDF = Path(os.environ.get("WHITEPAPER_OUT_PDF") or DEFAULT_OUT_PDF)


def _find_browser_executable(explicit_path: str | None = None) -> str | None:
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
      <div class="ph-right">南科大郑晓晨课题组调研与大二自动化成长战略白皮书（2026–2035）</div>
    </div>
    """
    footer = f"""
    <div class="page-footer">
      <div>AI4DESE RESEARCH &amp; CAREER INTELLIGENCE · SUSTECH AIM · 2026.11</div>
      <div class="pf-num">P.{page_num:02d} / {total_pages:02d}</div>
    </div>
    """
    return header, footer


def build_html() -> str:
    c1 = charts.svg_radar_zheng_pillars()
    c2 = charts.svg_ai4mbse_architecture()
    c3 = charts.svg_industry_bubble()
    c4 = charts.svg_salary_benchmarks()
    c5 = charts.svg_career_scissor()
    c6 = charts.svg_skill_tree()
    c7 = charts.svg_uni_heatmap()
    c8 = charts.svg_roadmap_gantt()
    c9 = charts.svg_cybernetic_loop()

    pages: list[str] = []

    # ==================== P.01 COVER ====================
    pages.append("""
    <div class="page cover-page">
      <div class="cover-grid-bg"></div>
      <div class="cover-accent-stripe"></div>
      <div class="cover-glow"></div>
      <div class="cover-glow-2"></div>
      <div class="cover-inner">
        <div>
          <div class="cover-top-meta">
            <span>SUSTECH AIM · AI4DESE LAB STRATEGY DOSSIER</span>
            <span class="cover-pill">2026–2035 专属成长战略白皮书</span>
          </div>
          <div class="cover-hero">
            <div class="cover-kicker">ADVISOR INTELLIGENCE // HIGH-VALUE INDUSTRIES // SOPHOMORE ROADMAP</div>
            <h1 class="cover-title">
              AI4DESE 与<span class="hl">认知数字孪生</span>跃迁：<br/>
              郑晓晨课题组调研、高附加值产业<br/>
              与南科大自动化大二成长战略
            </h1>
            <p class="cover-subtitle">
              面向已选定<strong>南方科技大学自动化与智能制造学院 郑晓晨教授</strong>为学术导师的大二学生：
              系统解构 AI4DESE 实验室论文谱系与技术底座，锚定低空经济 eVTOL、国产工业软件、
              智能制造数字孪生与具身智能系统工程等高壁垒赛道，制定从大二到大四及未来十年的可落地跃迁路径。
            </p>
          </div>
          <div class="cover-pillars">
            <div class="cover-pillar">
              <div class="num">PILLAR 01 // 导师与科研解构</div>
              <div class="ttl">AI4MBSE × 工业本体 × CDT</div>
              <div class="desc">深入拆解 UPM→EPFL→南科大 学术脉络，以及 IJPR/JMS/CAIE 论文与 Design-on-Graph 前沿范式。</div>
            </div>
            <div class="cover-pillar amber">
              <div class="num">PILLAR 02 // 高附加值产业</div>
              <div class="ttl">适航 · 工业软件 · 孪生闭环</div>
              <div class="desc">聚焦 2026–2035 需求井喷的 eVTOL/航空、CAx/SysML v2、半导体 CDT 与高薪复合架构师岗位。</div>
            </div>
            <div class="cover-pillar teal">
              <div class="num">PILLAR 03 // 阶梯式成长</div>
              <div class="ttl">课程 × L1–L3项目 × 全球深造</div>
              <div class="desc">将南科大自动化培养方案与开源硬核项目、导师 1v1 协同、EPFL/ETH/北美顶校及大厂 Offer 打通。</div>
            </div>
          </div>
        </div>
        <div class="cover-bottom">
          <div class="cover-stats" style="gap:5mm;">
            <div class="cover-stat"><div class="v">50+ 篇</div><div class="l">郑晓晨教授国际论文积累</div></div>
            <div class="cover-stat"><div class="v">4 层</div><div class="l">AI4MBSE×CDT 技术闭环</div></div>
            <div class="cover-stat"><div class="v">6 项</div><div class="l">L1→L3 阶梯式硬核项目</div></div>
            <div class="cover-stat"><div class="v">36 个月</div><div class="l">大二至大四执行甘特图</div></div>
          </div>
          <div class="cover-sign" style="white-space:nowrap;">
            <strong>编制基准：2026年11月</strong><br/>
            适用对象：南科大自动化大二本科生<br/>
            密级：个人战略执行手册（16页）
          </div>
        </div>
      </div>
    </div>
    """)

    # ==================== P.02 EXECUTIVE SUMMARY ====================
    h, f = page_chrome("01", "执行摘要与核心战略判断", 2)
    pages.append(f"""
    <div class="page">
      {h}
      <div class="sec-banner">
        <div><span class="kicker">EXECUTIVE SUMMARY // ASYMMETRIC LEVERAGE</span><h1>为什么大二选定郑晓晨教授是一次高胜率的“非对称押注”？</h1></div>
        <div class="tag">CORE THESIS</div>
      </div>
      <div class="grid-4" style="margin-bottom:2.5mm;">
        <div class="kpi-box"><div class="kpi-val">AI4DESE</div><div class="kpi-lbl">数字工程与系统工程实验室</div><div class="kpi-sub">融合 AI、MBSE、本体与数字孪生</div></div>
        <div class="kpi-box amber"><div class="kpi-val">EPFL→SUSTech</div><div class="kpi-lbl">国际化顶尖科研谱系</div><div class="kpi-sub">欧盟 H2020 与 IOF 国际标准核心圈</div></div>
        <div class="kpi-box teal"><div class="kpi-val">40–80万</div><div class="kpi-lbl">国内 3–5 年复合架构师年薪</div><div class="kpi-sub">eVTOL 适航 / 工业软件 / CDT 溢价</div></div>
        <div class="kpi-box navy"><div class="kpi-val">L1 → L3</div><div class="kpi-lbl">大二起步阶梯式工程路线</div><div class="kpi-sub">从 SysML/Neo4j 直达顶刊与 Offer</div></div>
      </div>
      <div class="thesis-box">
        <strong>核心判断：</strong>大模型（LLM）正在快速吞噬“纯编码/简单调包/单点控制”的边际价值，但工业界对<strong>“物理系统约束 + 形式化系统工程（MBSE）+ 领域知识图谱（Ontology）+ 智能体推理（GraphRAG）”</strong>的交叉需求正在爆发。郑晓晨教授课题组恰恰站在这一时代交汇点上。
      </div>
      <h2 class="blue">一、大二阶段选定学术导师的三大杠杆效应</h2>
      <div class="grid-3">
        <div class="card card-accent-us">
          <h3>1. 避开内卷红海，抢占高壁垒赛道</h3>
          <p class="small">传统自动化本科生多扎堆于纯视觉调参、常规嵌入式或单机控制算法，同质化严重。AI4DESE 切入的是<strong>复杂系统顶层定义权（MBSE + 语义本体 + 认知孪生）</strong>，在航空、eVTOL、半导体产线与工业软件领域具备极高准入门槛。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>2. 课程与科研的“无缝同构”</h3>
          <p class="small">南科大自动化大二的 <strong>C++/数据结构、电路与信号</strong> 以及大三的 <strong>自控/现控、综合系统设计</strong>，可直接作为 AI4DESE 课题组原型系统的物理控制与软件底座，实现“一鱼多吃”（高 GPA + 大创 + 论文 + 毕设）。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>3. 兼顾顶尖深造与高薪工业界</h3>
          <p class="small">郑老师拥有 <strong>UPM 博士 + EPFL 博士后 + 国际工业本体组织（IOF）组长</strong> 的深厚欧洲与国际学术网络，既能强力托举 EPFL/ETH/TUM/北美名校深造，其工程技术栈也直接对口大湾区高薪研发岗位。</p>
        </div>
      </div>
      <h2>二、本白皮书的阅读与执行导航（P.03–P.16）</h2>
      <div class="toc-item"><div class="toc-num" style="width:20mm;white-space:nowrap;">P.03–05</div><div><div class="toc-title">导师学术谱系、代表作拆解与 AI4DESE 四层技术栈</div><div class="toc-sub">梳理 2018–2026 核心论文（IJPR/JMS/CAIE/Design-on-Graph）与技术闭环</div></div><div class="toc-pg">科研底座</div></div>
      <div class="toc-item"><div class="toc-num" style="width:20mm;white-space:nowrap;">P.06–07</div><div><div class="toc-title">强相关高附加值未来产业图谱与国内外薪酬穿透</div><div class="toc-sub">低空经济 eVTOL、国产工业软件、半导体 CDT、具身智能系统工程与十年剪刀差</div></div><div class="toc-pg">产业方向</div></div>
      <div class="toc-item"><div class="toc-num" style="width:20mm;white-space:nowrap;">P.08–12</div><div><div class="toc-title">大二自我发展总纲、优质自学资源与 L1–L3 硬核项目</div><div class="toc-sub">南科大课程映射、4大技术栈书单课单、6个从易到难的项目清单与导师互动 SOP</div></div><div class="toc-pg">能力跃迁</div></div>
      <div class="toc-item"><div class="toc-num" style="width:20mm;white-space:nowrap;">P.13–16</div><div><div class="toc-title">全球深造与高薪就业双轨规划、3年甘特图与 30 天行动清单</div><div class="toc-sub">EPFL/ETH/GT/清北华五矩阵、大湾区产业落点、2026–2029 执行节奏与闭环控制</div></div><div class="toc-pg">生涯落地</div></div>
      {f}
    </div>
    """)

    # ==================== P.03 ADVISOR PROFILE ====================
    h, f = page_chrome("02", "导师全景画像与学术谱系", 3)
    pages.append(f"""
    <div class="page">
      {h}
      <div class="sec-banner">
        <div><span class="kicker">FACULTY DOSSIER // PROF. XIAOCHEN ZHENG</span><h1>郑晓晨教授（AI4DESE实验室负责人）学术画像与资源网络</h1></div>
        <div class="tag">ADVISOR PROFILE</div>
      </div>
      <div class="grid-2" style="margin-bottom:2mm;">
        <div class="card card-accent-navy">
          <h3>基本信息与职务头衔</h3>
          <ul class="clean small">
            <li><strong>所在院系：</strong>南方科技大学 自动化与智能制造学院（原系统设计与智能制造学院）</li>
            <li><strong>职称头衔：</strong>助理教授、副研究员、博士生导师；广东省、深圳市特聘人才</li>
            <li><strong>实验室：</strong>数字工程与系统工程实验室（<strong>AI4DESE</strong>）负责人</li>
            <li><strong>学术兼职：</strong>国际工业本体组织（IOF）工作组组长、中国复杂装备 MBSE 联盟委员、中国图学学会数字化专委会委员、国际工程资产管理学会（ISEAM）会员</li>
          </ul>
        </div>
        <div class="card card-accent-us">
          <h3>教育与海外顶尖科研履历</h3>
          <ul class="clean small">
            <li><strong>2019 博士：</strong>西班牙马德里理工大学（UPM）— 工业工程与物联网方向</li>
            <li><strong>2019–2022 博士后：</strong>瑞士洛桑联邦理工学院（<strong>EPFL</strong>）可持续制造实验室（ICT4SM），师从欧洲工业本体与数字孪生权威 <strong>Dimitris Kiritsis</strong> 教授</li>
            <li><strong>2023–至今 南科大：</strong>独立建组 AI4DESE，承担国家自然科学基金、省市基础研究及航空航天/智能汽车/工业软件企业横向课题</li>
            <li><strong>国际合作：</strong>深度参与 EU Horizon 2020 项目，与 EPFL、空客（Airbus）生态伙伴及 Merck Serono 保持长期联合研究</li>
          </ul>
        </div>
      </div>
      <div class="chart-wrap">{c1}</div>
      <h2>课题组三大核心优势（对本科生的真实含金量）</h2>
      <table class="compact">
        <thead><tr><th style="width:22%;">维度</th><th style="width:42%;">AI4DESE 实验室真实生态</th><th style="width:36%;">对大二本科生的直接价值</th></tr></thead>
        <tbody>
          <tr><td><strong>1. 标准化与工业界对接极深</strong></td><td>深度参与 IOF-Core 国际本体标准及中国复杂装备 MBSE 联盟，课题直面航空制造、汽车 E/E 架构、制药 Quality 4.0 等真实工业场景。</td><td>做的不是“玩具 Demo”，而是符合工业级规范（SysML v2 / OWL / ARP4754A）的真系统，简历含金量极高。</td></tr>
          <tr><td><strong>2. 前沿 AI 与系统工程融合</strong></td><td>2025–2026 年迅速切入 <strong>AI4MBSE 与 GraphRAG（Design-on-Graph）</strong>，将大模型推理与严谨的工程图谱结合，处于国际第一梯队。</td><td>既能学到硬核的系统工程与控制，又能紧跟 LLM/Agent/GraphRAG 最前沿，论文产出周期快、创新点清晰。</td></tr>
          <tr><td><strong>3. 导师育人投入度高</strong></td><td>年轻海归博导处于学术上升期，亲自指导本科生毕设与科研训练（已有多名南科大本科生在其指导下获优秀本科毕设推荐）。</td><td>大二早进组容易获得 1v1 指导机会，且其 EPFL/欧盟人脉对未来申请欧陆名校（EPFL/ETH/TUM）具有极强推荐信杠杆。</td></tr>
        </tbody>
      </table>
      {f}
    </div>
    """)

    # ==================== P.04 KEY PAPERS ====================
    h, f = page_chrome("03", "核心论文图谱与演进路线", 4)
    pages.append(f"""
    <div class="page">
      {h}
      <div class="sec-banner">
        <div><span class="kicker">PUBLICATION MAPPING // 2018–2026</span><h1>郑晓晨教授代表性论文精读图谱与研究演进逻辑</h1></div>
        <div class="tag">LITERATURE</div>
      </div>
      <p class="small">郑晓晨教授累计发表国际学术论文 50 余篇。若想在第一次导师组会或 1v1 交流中脱颖而出，大二学生无需盲目泛读全部论文，而应按<strong>“理论奠基 → 本体工程 → 产业落地 → AI4MBSE/GraphRAG 跃迁”</strong>四阶段精读以下 6 篇核心文献：</p>
      <table class="compact">
        <thead><tr><th style="width:8%;">年份</th><th style="width:20%;">期刊 / 会议</th><th style="width:36%;">论文标题与核心作者</th><th style="width:36%;">核心贡献与本科生精读抓手</th></tr></thead>
        <tbody>
          <tr>
            <td><strong>2022</strong></td>
            <td><em>Int. J. of Production Research</em> (JCR Q1)</td>
            <td><strong>The emergence of cognitive digital twin: vision, challenges and opportunities</strong><br/><span class="muted">X. Zheng, J. Lu, D. Kiritsis</span></td>
            <td><strong>[必读 #1 奠基作]</strong> 高被引代表作。定义了数字孪生向“认知数字孪生（CDT）”演进的三阶段与语义推理框架。重点读懂 CDT 与传统 DT 的本质区别。</td>
          </tr>
          <tr>
            <td><strong>2022</strong></td>
            <td><em>Frontiers in Manufacturing Tech.</em></td>
            <td><strong>RMPFQ: A quality-oriented knowledge modelling method for manufacturing systems</strong><br/><span class="muted">X. Zheng, P. Petrali, J. Lu, D. Kiritsis</span></td>
            <td>提出面向制造质量的 <strong>RMPFQ</strong>（资源-物料-工艺-功能-质量）本体建模法，对齐 BFO 与 IOF-Core 工业本体，是构建工业知识图谱的标准模板。</td>
          </tr>
          <tr>
            <td><strong>2023</strong></td>
            <td><em>Journal of Manufacturing Systems</em> (JCR Q1)</td>
            <td><strong>An ontology-based engineering system to support aircraft manufacturing system design</strong><br/><span class="muted">R. Arista, X. Zheng, J. Lu, F. Mas</span></td>
            <td><strong>[必读 #2 工程落地]</strong> 将本体工程与 MBSE 引入飞机制造系统设计，打通不同学科工具链之间的数据孤岛（Digital Thread）。</td>
          </tr>
          <tr>
            <td><strong>2025</strong></td>
            <td><em>Int. J. of Pharmaceutics</em></td>
            <td><strong>A semantic-driven approach for maintenance digitalization in the pharmaceutical industry</strong><br/><span class="muted">J. Wu, X. Zheng, M. Madlena, D. Kiritsis</span></td>
            <td>与 EPFL 及药企 Merck Serono 合作，验证了语义模型在严苛合规制造（Quality 4.0）预测性维护中的落地闭环。</td>
          </tr>
          <tr>
            <td><strong>2026</strong></td>
            <td><em>Computers &amp; Industrial Engineering</em> (JCR Q1)</td>
            <td><strong>Artificial intelligence for model-based systems engineering: A scoping review</strong><br/><span class="muted">Z. Song, Y. Tan, J. Chen, Q. Xu, X. Zheng</span></td>
            <td><strong>[必读 #3 最新综述]</strong> 全面梳理 LLM、机器学习与知识图谱赋能 MBSE 生命周期（需求、架构、验证）的现状与空白，直接指明未来论文选题方向。</td>
          </tr>
          <tr>
            <td><strong>2026</strong></td>
            <td><em>Springer Book Chapter</em></td>
            <td><strong>Design-on-Graph: A GraphRAG-Based Method to Support Manufacturing System Design</strong><br/><span class="muted">Z. Song, Y. Tan, J. Chen, R. Arista, X. Zheng</span></td>
            <td>课题组最新代表性方法论：用 <strong>GraphRAG</strong> 将非结构化文本需求转化为结构化图谱与制造系统设计方案，抑制大模型幻觉。</td>
          </tr>
        </tbody>
      </table>
      <div class="grid-2" style="margin-top:2mm;">
        <div class="card card-accent-us">
          <h3>早期跨界积累（2018–2021）</h3>
          <ul class="clean small">
            <li><em>Sensors (2018)</em>：工业 4.0 人体活动识别深度学习预处理对比（时序传感数据）。</li>
            <li><em>JMIR (2019)</em>：基于 IoT 与分布式账本（IOTA）的安全健康数据共享架构。</li>
            <li><em>HLA + GOPPRR (2021)</em>：无人机-舰船着陆场景的异构数字孪生语义集成。</li>
          </ul>
        </div>
        <div class="card card-accent-cn">
          <h3>给大二同学的“论文精读三问法”</h3>
          <ul class="clean small">
            <li><strong>Q1 痛点：</strong>这篇论文解决的是工程中哪一段“信息断层”（如需求→架构，或设计→运维）？</li>
            <li><strong>Q2 工具链：</strong>它用了什么本体（OWL/IOF）、什么图库（Neo4j）、什么建模语言（SysML/KARMA）？</li>
            <li><strong>Q3 切入点：</strong>如果把其中人工建模或规则查询的环节换成 <strong>LLM + GraphRAG</strong>，我能复现或改进哪一步？</li>
          </ul>
        </div>
      </div>
      {f}
    </div>
    """)

    # ==================== P.05 TECHNICAL STACK ====================
    h, f = page_chrome("04", "AI4DESE 技术栈深度拆解", 5)
    pages.append(f"""
    <div class="page">
      {h}
      <div class="sec-banner">
        <div><span class="kicker">LAB TECH STACK // AI4MBSE + CDT</span><h1>AI4DESE 实验室四大技术支柱与工程闭环拆解</h1></div>
        <div class="tag">ARCHITECTURE</div>
      </div>
      <div class="chart-wrap">{c2}</div>
      <div class="grid-2">
        <div class="card card-accent-us">
          <h3>支柱 A：MBSE 与 SysML v2（系统定义语言）</h3>
          <p class="small">传统工程依赖 Word/PDF 文档，需求变更极易引发设计冲突。<strong>MBSE</strong> 用形式化模型替代文档作为“单一真实数据源（SSOT）”。新一代标准 <strong>SysML v2</strong> 引入了原生文本语法（Textual Notation）和标准化 REST API，使其天生对 <strong>Python 脚本生成与 LLM 代码推理</strong> 极其友好——这正是本科生切入 AI4MBSE 的最佳技术抓手。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>支柱 B：工业本体与语义图谱（消除歧义）</h3>
          <p class="small">机械工程师说的“轴”与电气工程师说的“负载”在计算机眼里必须有精确语义对齐。课题组依托 <strong>BFO（基本形式本体）与 IOF-Core（工业本体铸造厂）</strong>，使用 OWL/RDF 构建领域知识图谱并存入 <strong>Neo4j</strong>，配合 SHACL 规则引擎和 SPARQL 查询，在系统制造前即可自动发现逻辑矛盾。</p>
        </div>
        <div class="card card-accent-navy">
          <h3>支柱 C：认知数字孪生（CDT）与联合仿真</h3>
          <p class="small">普通数字孪生只是“3D 可视化监控”，而 <strong>认知数字孪生</strong> 具备跨生命周期的记忆、推理与自主决策能力。在工程实现上，它需要打通 <strong>ROS 2 / MQTT 实时遥测流</strong> 与 <strong>MATLAB Simulink / NVIDIA Omniverse</strong> 物理仿真器，让虚拟模型随物理实体退化或工况变化而动态演化。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>支柱 D：AI4MBSE 与 GraphRAG 智能体</h3>
          <p class="small">纯向量 RAG 在复杂工程中常因丢失拓扑依赖而产生幻觉。课题组提出的 <strong>Design-on-Graph</strong> 范式，先将工程规范抽取为图结构，再通过 <strong>GraphRAG + 多智能体（LangGraph）</strong> 进行多跳图遍历推理，实现“自然语言需求 → SysML 模型 → 仿真验证”的端到端自动化。</p>
        </div>
      </div>
      <div class="thesis-box amber" style="margin-top:2.2mm;">
        <strong>自动化本科生的独特优势：</strong>纯计算机背景的学生往往不懂控制律、传感器噪声、机电耦合与适航安全约束；而南科大自动化学生拥有扎实的物理系统直觉，一旦补齐“SysML v2 + Neo4j + GraphRAG”工程栈，便能成为工业界最稀缺的<strong>“懂物理世界的 AI 系统架构师”</strong>。
      </div>
      {f}
    </div>
    """)

    # ==================== P.06 HIGH-VALUE INDUSTRIES ====================
    h, f = page_chrome("05", "强相关高附加值未来产业", 6)
    pages.append(f"""
    <div class="page">
      {h}
      <div class="sec-banner">
        <div><span class="kicker">HIGH-VALUE INDUSTRIES // 2026–2035</span><h1>与郑晓晨课题组强相关的五大高附加值未来产业图谱</h1></div>
        <div class="tag">INDUSTRIES</div>
      </div>
      <div class="chart-wrap">{c3}</div>
      <table class="compact">
        <thead><tr><th style="width:19%;">高附加值产业</th><th style="width:31%;">为什么强依赖 AI4MBSE + CDT？</th><th style="width:28%;">核心企业与大湾区/国内落点</th><th style="width:22%;">核心切入岗位</th></tr></thead>
        <tbody>
          <tr>
            <td><strong>1. 低空经济与 eVTOL / 航空航天</strong></td>
            <td>民航 CAAC/EASA 适航取证（ARP4754A / DO-178C）强制要求全链路需求可追溯与虚实试飞验证，MBSE 与数字孪生是刚性准入门槛。</td>
            <td>小鹏汇天、峰飞航空、亿航智能、沃兰特、大疆行业应用、商飞、中航工业系</td>
            <td>MBSE 系统架构师、适航数字化工程师、飞行仿真孪生工程师</td>
          </tr>
          <tr>
            <td><strong>2. 国产工业软件 (CAx / PLM / SysML)</strong></td>
            <td>信创替代与“工业软件 AI 化”双重驱动，自主可控的研发设计软件（SysML v2 建模器、几何/语义内核、数字主线平台）处于高速国产化窗口期。</td>
            <td>华为工业软件/2012实验室、中望软件、华天软件、数码大方、航空工业青云/金航</td>
            <td>工业软件算法/架构师、AI4MBSE 工具链研发、知识图谱引擎研发</td>
          </tr>
          <tr>
            <td><strong>3. 半导体与高端制造数字孪生</strong></td>
            <td>晶圆厂（Fab）及光刻/刻蚀等高端装备结构极度复杂，单次停机损失百万级，亟需基于本体与时序遥测的认知数字孪生实现预测性维护（PdM）。</td>
            <td>华为海思/昇腾产线、中芯国际、北方华创、新凯来、迈瑞医疗高端产线</td>
            <td>智能制造数字孪生架构师、Omniverse 仿真工程师、工业 AI 专家</td>
          </tr>
          <tr>
            <td><strong>4. 具身智能与复杂机器人系统</strong></td>
            <td>人形机器人与特种机器人从 Demo 走向工厂落地，需要严格的软硬件系统架构定义（SysML）、多模态语义本体以及 Sim2Real 闭环验证平台。</td>
            <td>优必选、宇树科技、智元机器人、逐际动力、腾讯 Robotics X、大疆</td>
            <td>机器人系统架构师、Sim2Real 仿真平台研发、具身智能 V&amp;V 工程师</td>
          </tr>
          <tr>
            <td><strong>5. 智能汽车 E/E 架构与功能安全</strong></td>
            <td>汽车向“中央计算+区域控制”SOA 架构演进，ISO 26262 功能安全与整车 OTA 高度依赖 MBSE 模型驱动开发与云端数字孪生测试。</td>
            <td>比亚迪、华为车 BU/引望、蔚来、小鹏、理想、博世/大陆本土研发中心</td>
            <td>整车 E/E 系统架构师、功能安全 MBSE 专家、自动驾驶仿真孪生研发</td>
          </tr>
        </tbody>
      </table>
      {f}
    </div>
    """)

    # ==================== P.07 COMPENSATION BENCHMARKS ====================
    h, f = page_chrome("06", "全球与国内核心岗位薪酬穿透", 7)
    pages.append(f"""
    <div class="page">
      {h}
      <div class="sec-banner">
        <div><span class="kicker">COMPENSATION &amp; VALUE SCISSOR // 2026–2035</span><h1>国内外关联岗位薪酬穿透与十年期职业价值剪刀差</h1></div>
        <div class="tag">COMPENSATION</div>
      </div>
      <div class="chart-wrap">{c4}</div>
      <div class="chart-wrap">{c5}</div>
      <div class="grid-3">
        <div class="card card-accent-cn">
          <h3>国内应届生起薪锚点（2026）</h3>
          <p class="small">传统机械/控制硕士起薪多在 <strong>18–26 万</strong>；但若简历具备 <strong>SysML v2 / GraphRAG / 数字孪生仿真</strong> 完整项目或顶刊论文，切入 eVTOL、华为工业软件或头部机器人公司，起薪普遍跃升至 <strong>28–42 万+（SSP 可达 50 万+）</strong>。</p>
        </div>
        <div class="card card-accent-us">
          <h3>欧美市场稀缺性溢价</h3>
          <p class="small" style="text-align:left;">北美航空防务（Boeing / Lockheed / Anduril）、工业 AI 平台及科技大厂中，兼具 <strong>MBSE/Ontology + LLM/GraphRAG</strong> 的人才极度稀缺，Senior 工程师总包普遍在 <strong>$220k–$320k</strong>，Staff 架构师可达 <strong>$420k+</strong>。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>为什么越老越值钱？</h3>
          <p class="small">纯软件 CRUD 工程师在 35 岁面临替代焦虑，而<strong>复杂系统架构师（Systems Architect）与适航/工业数字孪生专家</strong>依赖跨学科经验积累与领域本体沉淀，属于典型的<strong>复利型高壁垒职业</strong>。</p>
        </div>
      </div>
      {f}
    </div>
    """)

    # ==================== P.08 SOPHOMORE MASTERPLAN ====================
    h, f = page_chrome("07", "南科大自动化大二成长总纲", 8)
    pages.append(f"""
    <div class="page">
      {h}
      <div class="sec-banner">
        <div><span class="kicker">SUSTECH AIM INTEGRATION // SOPHOMORE STRATEGY</span><h1>南科大自动化大二起步：培养方案与 AI4DESE 科研同构总纲</h1></div>
        <div class="tag">MASTERPLAN</div>
      </div>
      <div class="thesis-box">
        <strong>核心原则——“一鱼多吃，拒绝割裂”：</strong>不要把“修学分/保 GPA”和“做科研/自学”当成两件互相抢时间的苦差事。南科大自动化与智能制造学院以<strong>项目制（PBL）与多学科交叉</strong>著称，大二下至大四的每一门核心课都能直接喂养 AI4DESE 课题组项目。
      </div>
      <h2>南科大自动化课程体系 × AI4DESE 科研能力映射表</h2>
      <table class="compact">
        <thead><tr><th style="width:16%;">学期阶段</th><th style="width:30%;">南科大自动化核心课程</th><th style="width:28%;">对应 AI4DESE 技术栈对齐</th><th style="width:26%;">一鱼多吃高阶产出</th></tr></thead>
        <tbody>
          <tr>
            <td><strong>大二上/下</strong><br/>(筑基期)</td>
            <td>电路与电子技术、信号与系统、C/C++程序设计、数据结构与算法、线性代数/概率论、综合系统设计 I</td>
            <td>用 Python/C++ 夯实面向对象与图算法（BFS/DFS/最短路直接对应知识图谱遍历）；在《综合系统设计 I》中引入 SysML 架构图。</td>
            <td>GPA 稳居前 15%（≥3.7/4.0）；完成 L1 级开源小项目并挂载 GitHub。</td>
          </tr>
          <tr>
            <td><strong>大三上</strong><br/>(融合期)</td>
            <td>自动控制原理、微机原理与嵌入式系统、传感器与智能检测、机器人感知与智能</td>
            <td>将传感器/单片机遥测数据通过 MQTT/ROS 2 接入 Neo4j，构建物理装备的实时状态图谱与异常检测闭环。</td>
            <td>申报国家级/省级大创项目；承接郑老师组内论文的数据/图谱/仿真实验模块。</td>
          </tr>
          <tr>
            <td><strong>大三下</strong><br/>(分化期)</td>
            <td>现代控制理论、机器学习系统设计、计算机视觉、工业互联网及应用、综合系统设计 II</td>
            <td>在《综合系统设计 II》中直接做“LLM+GraphRAG 驱动的数字孪生/MBSE 原型系统”，与课题组研究完全合流。</td>
            <td>产出第一篇 SCI/EI 合作论文（一作/二作）或顶会 Workshop；准备暑研/实习。</td>
          </tr>
          <tr>
            <td><strong>大四全学年</strong><br/>(收割期)</td>
            <td>毕业设计（Capstone Design）、专业前沿选修</td>
            <td>毕业设计直接衔接高阶 L3 课题（如 eVTOL/智能制造产线认知数字孪生），冲击南科大优秀本科毕业设计。</td>
            <td>锁定 EPFL/ETH/北美顶校 Offer 或国内外保研/高薪企业 SSP Offer。</td>
          </tr>
        </tbody>
      </table>
      <h2>大二阶段必须守住的“三条底线”</h2>
      <div class="grid-3">
        <div class="card card-accent-us"><h3>底线 1：GPA 不可失守</h3><p class="small">无论走海外名校（EPFL/ETH/US）还是国内保研，大二数理与专业基础课权重极大。建议将 <strong>GPA ≥ 3.70/4.0</strong> 作为硬性约束，不因盲目熬夜做工程而挂科或拉低均分。</p></div>
        <div class="card card-accent-cn"><h3>底线 2：代码规范与英文文献</h3><p class="small">从大二起强迫自己用英文写 GitHub README、读英文一手标准（SysML v2 Spec / IOF-Core）和英文顶刊，这会直接决定你大三写英文论文和申请海外名校的上限。</p></div>
        <div class="card card-accent-kr"><h3>底线 3：先做工程贡献，再谈科研宏图</h3><p class="small">大二进组最忌讳“只想发大文章却不愿写基础代码”。主动帮师兄师姐清洗数据、写 Neo4j 可视化脚本、跑通 GraphRAG baseline，是赢得导师信任的最快路径。</p></div>
      </div>
      {f}
    </div>
    """)

    # ==================== P.09 SELF-STUDY RESOURCES ====================
    h, f = page_chrome("08", "优质自学资源全栈清单", 9)
    pages.append(f"""
    <div class="page">
      {h}
      <div class="sec-banner">
        <div><span class="kicker">CURATED LEARNING STACK // ZERO NOISE</span><h1>高性价比优质自学资源全栈清单（课程 · 书籍 · 开源框架 · 标准）</h1></div>
        <div class="tag">RESOURCES</div>
      </div>
      <div class="chart-wrap">{c6}</div>
      <table class="compact">
        <thead><tr><th style="width:18%;">能力轨道</th><th style="width:28%;">顶级公开课 / 视频课</th><th style="width:28%;">权威教材 / 官方文档</th><th style="width:26%;">必练开源仓库与工具</th></tr></thead>
        <tbody>
          <tr>
            <td><strong>Track A<br/>系统工程与 MBSE</strong></td>
            <td>• MIT OpenCourseWare: <em>Engineering Systems</em><br/>• OMG SysML v2 官方培训系列 (YouTube/B站搬运)</td>
            <td>• <em>INCOSE Systems Engineering Handbook (5th Ed.)</em><br/>• <em>SysML Distilled</em> (Lenny Delligatti)<br/>• OMG SysML v2 Textual Notation Spec</td>
            <td>• <strong>SysML-v2-Release</strong> (GitHub 官方 Pilot)<br/>• <strong>SysIDE</strong> (VS Code SysML v2 插件)<br/>• Cameo Systems Modeler / Capella</td>
          </tr>
          <tr>
            <td><strong>Track B<br/>本体与知识图谱</strong></td>
            <td>• Stanford <strong>CS520</strong>: Knowledge Graphs<br/>• Neo4j <strong>GraphAcademy</strong> (免费认证课，极佳)</td>
            <td>• <em>Building Ontologies with Basic Formal Ontology (BFO)</em><br/>• W3C OWL 2 &amp; SPARQL 1.1 官方指南</td>
            <td>• <strong>IOF-Core</strong> (GitHub Industrial Ontology Foundry)<br/>• <strong>Protégé</strong> (斯坦福开源本体编辑器)<br/>• <strong>Neo4j</strong> + Python <code>rdflib</code> / <code>pyshacl</code></td>
          </tr>
          <tr>
            <td><strong>Track C<br/>大模型与 GraphRAG</strong></td>
            <td>• Stanford <strong>CS224N</strong> (NLP) &amp; CS324 (LLM)<br/>• DeepLearning.AI: <em>Knowledge Graphs for RAG</em></td>
            <td>• 郑晓晨课题组 <em>AI for MBSE Scoping Review</em> (2026) &amp; <em>Design-on-Graph</em> 论文</td>
            <td>• <strong>Microsoft GraphRAG</strong> (GitHub)<br/>• <strong>LlamaIndex</strong> (PropertyGraphIndex)<br/>• <strong>LangGraph</strong> (多智能体状态机编排)</td>
          </tr>
          <tr>
            <td><strong>Track D<br/>控制与数字孪生</strong></td>
            <td>• 台大/哈工大《自动控制原理》+ Brian Douglas (Control)<br/>• 鱼香ROS: <strong>ROS 2</strong> 零基础实战</td>
            <td>• <em>Modern Robotics</em> (Kevin Lynch, 免费PDF)<br/>• NVIDIA Omniverse &amp; Isaac Sim 官方文档</td>
            <td>• <strong>ROS 2 Humble / Jazzy</strong> + Gazebo<br/>• <strong>Eclipse Ditto</strong> / MQTT / OPC-UA<br/>• MATLAB / Simulink + Python 接口</td>
          </tr>
        </tbody>
      </table>
      {f}
    </div>
    """)

    # ==================== P.10 PROJECTS L1-L2 ====================
    h, f = page_chrome("09", "阶梯式硬核项目实战（L1–L2）", 10)
    pages.append(f"""
    <div class="page">
      {h}
      <div class="sec-banner">
        <div><span class="kicker">HANDS-ON PROJECTS // LEVEL 1 TO LEVEL 2</span><h1>从易到难的硬核项目实战：入门筑基（L1）→ 进阶融合（L2）</h1></div>
        <div class="tag">PROJECTS L1–L2</div>
      </div>
      <p class="small"><strong>项目设计原则：</strong>拒绝“Hello World”式调包，每一个项目都必须产出<strong>可运行代码 + 架构文档 + 量化评测结果</strong>，并直接对齐郑晓晨教授课题组的技术栈。</p>
      <div class="grid-2" style="margin-bottom:2.2mm;">
        <div class="card card-accent-kr">
          <h3>L1-P1：SysML v2 文本建模与依赖图自动解析器</h3>
          <p class="small"><span class="badge b-kr">大二寒假 · 2–3周</span> <span class="badge b-slate">入门筑基</span></p>
          <ul class="clean small">
            <li><strong>目标：</strong>使用 VS Code + SysIDE，用 <strong>SysML v2 文本语法</strong>对一款四旋翼无人机或智能小车进行完整系统建模（需求、结构、接口、状态机）。</li>
            <li><strong>工程实现：</strong>编写 Python 脚本调用 SysML v2 REST API 或正则/AST 解析器，将模型中的 Part/Port/Requirement 关系自动抽取并渲染为交互式依赖拓扑图。</li>
            <li><strong>核心收获：</strong>彻底掌握下一代系统工程语言 SysML v2，具备把“工程文档”代码化的能力。</li>
          </ul>
        </div>
        <div class="card card-accent-kr">
          <h3>L1-P2：基于 RMPFQ 本体的工业设备故障知识图谱</h3>
          <p class="small"><span class="badge b-kr">大二春季 · 3–4周</span> <span class="badge b-slate">入门筑基</span></p>
          <ul class="clean small">
            <li><strong>目标：</strong>精读郑老师 2022 年 <em>RMPFQ</em> 论文，在 Protégé 中构建一个简化版工业设备本体（对齐 IOF-Core 核心类），并用开源轴承/数控机床故障数据集填充实例。</li>
            <li><strong>工程实现：</strong>将 OWL/RDF 三元组导入 <strong>Neo4j</strong>，编写 10 条典型 Cypher/SPARQL 推理查询（如“某型号主轴温升异常可能关联哪些上游工艺参数与备件？”）。</li>
            <li><strong>核心收获：</strong>掌握语义网（OWL/RDF/SHACL）与图数据库实战，能直接胜任课题组知识图谱基础工作。</li>
          </ul>
        </div>
      </div>
      <div class="grid-2">
        <div class="card card-accent-us">
          <h3>L2-P3：自然语言需求 → SysML v2 的 GraphRAG 生成器</h3>
          <p class="small"><span class="badge b-us">大二暑假 · 6–8周</span> <span class="badge b-navy">进阶融合 · 核心必做</span></p>
          <ul class="clean small">
            <li><strong>目标：</strong>复现并扩展课题组 2026 年 <em>Design-on-Graph</em> 思想，打造一个“输入航空/汽车子系统英文需求文档，自动输出合规 SysML v2 模型”的智能体流水线。</li>
            <li><strong>工程实现：</strong>(1) 用 LLM 从需求文本抽取实体与关系构建 Neo4j 领域图；(2) 基于 <strong>GraphRAG / LlamaIndex</strong> 检索关联设计模式；(3) 使用 <strong>LangGraph</strong> 设计“生成→SysIDE 语法校验→自修复”多智能体闭环；(4) 对比纯 Prompt、普通 Vector RAG 与 GraphRAG 的语法通过率与需求覆盖率。</li>
            <li><strong>核心收获：</strong>这是你进入课题组核心研发团队的“投名状”，实验对比数据可直接作为学术论文的消融实验基础。</li>
          </ul>
        </div>
        <div class="card card-accent-cn">
          <h3>L2-P4：ROS 2 + Isaac Sim 认知数字孪生闭环</h3>
          <p class="small"><span class="badge b-cn">大三秋季 · 6–8周</span> <span class="badge b-navy">进阶融合 · 控制结合</span></p>
          <ul class="clean small">
            <li><strong>目标：</strong>打通南科大自动化最核心的“物理控制”与课题组“认知孪生”，构建一个具备异常自愈能力的移动机器人/机械臂数字孪生原型。</li>
            <li><strong>工程实现：</strong>(1) 在 ROS 2 + Gazebo（或 NVIDIA Isaac Sim）中运行带 PID/MPC 控制的机器人；(2) 实时采集关节力矩/电池温度遥测流写入 Neo4j 时序-语义图谱；(3) 人为注入“电机过热/传感器漂移”故障，触发 GraphRAG 智能体结合设备本体推理根因，并动态下发降额运行指令。</li>
            <li><strong>核心收获：</strong>完美展示“自动化控制 + 认知数字孪生”的不可替代性，非常适合作为大创项目或保研/出国面试的现场 Demo。</li>
          </ul>
        </div>
      </div>
      <div class="thesis-box" style="margin-top:2.2mm;">
        <strong>工程交付标准：</strong>以上 4 个项目均需建立规范的 GitHub 仓库（含 <code>README.md</code> 架构图、<code>docker-compose.yml</code> 一键启动脚本、单元测试与演示视频），为大三冲刺 L3 科研项目与高含金量实习打下坚实的“可验证资产”。
      </div>
      {f}
    </div>
    """)

    # ==================== P.11 PROJECTS L3 & EVALUATION ====================
    h, f = page_chrome("10", "阶梯式硬核项目实战（L3科研级）", 11)
    pages.append(f"""
    <div class="page">
      {h}
      <div class="sec-banner">
        <div><span class="kicker">RESEARCH-GRADE PROJECTS // LEVEL 3</span><h1>高阶科研与产业突破（L3）：论文产出、大创与毕设一体化</h1></div>
        <div class="tag">PROJECTS L3</div>
      </div>
      <p class="small">进入大三下学期，你已具备扎实的工程与领域积累，此时应将精力聚焦于 1–2 个 <strong>L3 级科研级项目</strong>，直接对接郑晓晨教授的国自然/企业横向课题与高水平期刊（<em>IJPR / JMS / CAIE / Computers in Industry</em>）投稿需求。</p>
      <div class="grid-2" style="margin-bottom:2.4mm;">
        <div class="card card-accent-cn">
          <h3>L3-P5：面向低空 eVTOL / 航空产线的“设计-运维”数字主线多智能体平台</h3>
          <p class="small"><span class="badge b-cn">大三下–大四上 · 4–6个月</span> <span class="badge b-navy">冲击 SCI 一区论文</span></p>
          <ul class="clean small">
            <li><strong>科学问题：</strong>航空/eVTOL 系统设计阶段（MBSE 模型）与后期测试/运维阶段（传感器日志与故障工单）存在严重语义断层，传统规则引擎难以处理跨阶段非结构化知识。</li>
            <li><strong>创新方案：</strong>基于 <strong>IOF-Core 工业本体</strong> 构建统一数字主线（Digital Thread）知识底座；设计多智能体协同框架（需求分析 Agent、SysML 建模 Agent、SHACL 合规验证 Agent、FMEA 故障推理 Agent），在开源无人机/eVTOL 飞控与动力子系统上验证全流程可追溯性与推理准确率。</li>
            <li><strong>预期产出：</strong>1 篇一作或共一 JCR Q1 期刊论文（或 IEEE CASE/ICRA Workshop），同步支撑南科大“综合系统设计 II”与国家级大创结题。</li>
          </ul>
        </div>
        <div class="card card-accent-us">
          <h3>L3-P6：SysML v2 形式化验证与 Simulink/Omniverse 协同仿真插件</h3>
          <p class="small"><span class="badge b-us">大三下–大四上 · 4–6个月</span> <span class="badge b-navy">工业软件/毕设优选</span></p>
          <ul class="clean small">
            <li><strong>产业痛点：</strong>国内航空、汽车主机厂引入 MBSE 后，普遍面临“架构师画完 SysML 图，控制工程师还要在 Simulink 里重搭一遍模型”的割裂现状。</li>
            <li><strong>创新方案：</strong>开发一套基于本体映射与大模型辅助的 <strong>SysML v2 → Simulink / Omniverse 模型自动转换与联合仿真验证插件</strong>。当上层系统需求或参数修改时，自动触发底层仿真重跑并返回安全裕度（Safety Margin）报告。</li>
            <li><strong>预期产出：</strong>极高含金量的开源工业软件工具链原型 + 软件著作权/发明专利，可直接作为<strong>南科大优秀本科毕业设计</strong>，也是面试华为工业软件、eVTOL 主机厂的王牌作品。</li>
          </ul>
        </div>
      </div>
      <h2>L1 → L3 项目全周期评估与避坑矩阵</h2>
      <table class="compact">
        <thead><tr><th style="width:14%;">项目等级</th><th style="width:22%;">核心技术栈</th><th style="width:24%;">可验证硬核交付物</th><th style="width:20%;">职业/深造对齐度</th><th style="width:20%;">常见避坑指南</th></tr></thead>
        <tbody>
          <tr><td><strong>L1 筑基</strong><br/>(P1, P2)</td><td>SysML v2, Protégé, OWL, Neo4j, Python</td><td>GitHub Repo + 领域本体文件 (.owl) + 10组 Cypher 查询</td><td>课题组入组门槛、基本功证明</td><td>切忌只看不练；本体类定义先求小而精，别贪大求全。</td></tr>
          <tr><td><strong>L2 融合</strong><br/>(P3, P4)</td><td>GraphRAG, LangGraph, ROS 2, Gazebo/Isaac Sim</td><td>完整闭环系统 + 消融实验数据表 + 3分钟高清演示视频</td><td>大创核心立项、暑研/大厂实习敲门砖</td><td>不要只套一个 ChatGPT API 壳；必须有结构化图谱校验与真实仿真数据。</td></tr>
          <tr><td><strong>L3 科研级</strong><br/>(P5, P6)</td><td>IOF-Core, 多智能体协同, SHACL, Simulink/Omniverse</td><td>SCI/EI 论文投稿 + 开源插件/工具链 + 软著/专利 + 优秀毕设</td><td>EPFL/ETH/北美顶校 PhD 申请、头部企业 SSP Offer</td><td>尽早与郑老师对齐 Baseline 与数据集，避免闭门造车导致创新点偏离。</td></tr>
        </tbody>
      </table>
      {f}
    </div>
    """)

    # ==================== P.12 WORKING WITH PROF ZHENG ====================
    h, f = page_chrome("11", "导师互动与课题组生存指南", 12)
    pages.append(f"""
    <div class="page">
      {h}
      <div class="sec-banner">
        <div><span class="kicker">LAB PLAYBOOK // PROF. XIAOCHEN ZHENG</span><h1>学术导师协同 SOP：如何在 AI4DESE 课题组快速建立高信任度？</h1></div>
        <div class="tag">LAB PLAYBOOK</div>
      </div>
      <p class="small">南科大本科生学术导师制的核心价值在于“早进组、真科研”。选定郑晓晨教授作为导师后，大二阶段最关键的是完成从“被动听课的学生”到“可靠的初级科研协作者”的角色切换。</p>
      <div class="grid-2" style="margin-bottom:2.2mm;">
        <div class="card card-accent-us">
          <h3>一、首次 1v1 导师面谈（Meeting #1）标准议程</h3>
          <ul class="clean small">
            <li><strong>会前准备（3天）：</strong>精读 P.04 列出的 3 篇核心论文（IJPR 2022、JMS 2023、CAIE 2026 综述），整理 1 页纸的读书笔记与 2–3 个具体技术疑问。</li>
            <li><strong>展示自身底色：</strong>简要汇报大一/大二上 GPA、编程能力（Python/C++）及自动化核心课进度，表明自己愿意从基础工程模块做起。</li>
            <li><strong>明确三个请求：</strong>① 申请旁听课题组每周/双周组会（Group Meeting）；② 询问目前师兄师姐正在推进的项目中，是否有急需人手的数据清洗、图谱构建或代码复现子任务；③ 请导师推荐 1–2 本入门必读教材或开源仓库。</li>
          </ul>
        </div>
        <div class="card card-accent-cn">
          <h3>二、大二本科生最受欢迎的“高价值贡献位”</h3>
          <ul class="clean small">
            <li><strong>1. 工程基建与代码复现：</strong>博士生/硕士生往往忙于构思理论与写论文，非常需要靠谱的本科生帮忙复现最新顶会 Baseline（如 Microsoft GraphRAG、SysML v2 解析脚本）。</li>
            <li><strong>2. 本体/图谱可视化与前端 Demo：</strong>利用 Python + Streamlit / React + Neo4j Browser，把课题组的枯燥三元组变成直观可交互的演示系统，极大助力项目结题与基金汇报。</li>
            <li><strong>3. 实验评测与消融数据整理：</strong>严谨设计自动化测试脚本，统计不同 Prompt、不同图谱深度下的准确率与延迟指标，直接贡献论文的实验章节（顺理成章获得共同作者署名）。</li>
          </ul>
        </div>
      </div>
      <h2>三、与导师高效沟通的“黄金四原则”</h2>
      <div class="grid-4">
        <div class="kpi-box"><div class="kpi-val">1 页纸</div><div class="kpi-lbl">汇报先给结论与图表</div><div class="kpi-sub">发邮件/汇报永远附带简洁的进度截图、报错日志与自己的 2 个备选方案，不做“伸手党”。</div></div>
        <div class="kpi-box amber"><div class="kpi-val">双周对齐</div><div class="kpi-lbl">固定节奏不失联</div><div class="kpi-sub">即使期中考试周没推进科研，也要提前发一条简短消息报备，保持极高的职业可靠性。</div></div>
        <div class="kpi-box teal"><div class="kpi-val">真问题</div><div class="kpi-lbl">紧扣课题组真实项目</div><div class="kpi-sub">把课程大作业（综合系统设计 I/II）与课题组方向绑定，让导师看到你的长期投入决心。</div></div>
        <div class="kpi-box navy"><div class="kpi-val">早积累</div><div class="kpi-lbl">为大三推荐信蓄力</div><div class="kpi-sub">一封来自 EPFL 博士后背景、且真实共事过 2 年的导师强推信，在海外名校申请中价值连城。</div></div>
      </div>
      <div class="thesis-box amber" style="margin-top:2.4mm;">
        <strong>提醒：</strong>不要害怕在大二时问出“看起来很基础的问题”。真正让导师反感的不是基础薄弱，而是<strong>“答应的任务石沉大海”</strong>或<strong>“没有自己尝试就来问”</strong>。带着你跑通一半的代码和检索过的文献去请教，郑老师一定会非常欣赏你的执行力。
      </div>
      {f}
    </div>
    """)

    # ==================== P.13 GRADUATE SCHOOL MATRIX ====================
    h, f = page_chrome("12", "全球顶级深造名校矩阵", 13)
    pages.append(f"""
    <div class="page">
      {h}
      <div class="sec-banner">
        <div><span class="kicker">CAREER TRACK A // GLOBAL PHD &amp; MASTER MATRIX</span><h1>未来生涯规划（轨道 A）：全球顶级深造矩阵与导师人脉杠杆</h1></div>
        <div class="tag">GRADUATE MATRIX</div>
      </div>
      <div class="chart-wrap">{c7}</div>
      <div class="grid-3">
        <div class="card card-accent-kr">
          <h3>欧洲大陆：性价比与人脉最高</h3>
          <p class="small"><strong>首选：EPFL（瑞士洛桑联邦理工）、ETH Zurich、TU Munich（慕尼黑工大）、TU Delft</strong>。<br/>郑晓晨教授曾在 EPFL ICT4SM 实验室从事多年博士后研究，与欧洲智能制造、工业本体（IOF）及数字孪生学派联系极为紧密。欧陆顶尖理工科硕士/直博学费极低且科研实力雄厚，是 AI4DESE 课题组本科生最具“非对称优势”的深造通道。</p>
        </div>
        <div class="card card-accent-us">
          <h3>北美名校：工业界转化率之王</h3>
          <p class="small"><strong>首选：Georgia Tech (ISyE / AE)、MIT (SDM)、CMU (RI / SE)、UMich、Stanford</strong>。<br/>美国在航空航天 MBSE（如佐治亚理工航空与系统工程全美第一）、机器人与 AI 系统架构领域产业生态最庞大。申请策略应突出 <strong>“AI4MBSE + GraphRAG + 物理仿真”</strong> 的独特交叉标签，避开纯 CS 申请的惨烈红海。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>亚洲顶尖与国内保研：高性价比通道</h3>
          <p class="small"><strong>首选：KAIST（韩国科学技术院，ISysE / 机械 / 机器人）、NUS / NTU、清华/上交/浙大/南科大直博</strong>。<br/><strong>KAIST</strong> 全英文授课且硕博普遍免学费并发放高额奖学金，其工业与系统工程（ISysE）及智能制造/半导体产线数字孪生方向与 AI4DESE 高度契合；国内保研与新二校则在粤港澳大湾区与长三角产业转化上具备天然优势。</p>
        </div>
      </div>
      <div class="thesis-box" style="margin-top:2.2mm;">
        <strong>深造申请硬指标基准（大三结束前达成）：</strong>GPA ≥ 3.70/4.0（专业前 15%）；托福 ≥ 100（口语 ≥ 22）或雅思 ≥ 7.0；GRE ≥ 325（申北美/ETH 建议）；至少 1 篇正式发表或 Under Review 的高水平论文 + 1 段海外暑研（如大三暑假通过郑老师推荐赴 EPFL 或欧洲合作组交换）。
      </div>
      {f}
    </div>
    """)

    # ==================== P.14 INDUSTRY & ENTREPRENEURSHIP ====================
    h, f = page_chrome("13", "高薪工业界与创业路径", 14)
    pages.append(f"""
    <div class="page">
      {h}
      <div class="sec-banner">
        <div><span class="kicker">CAREER TRACK B // INDUSTRY &amp; VENTURE</span><h1>未来生涯规划（轨道 B）：高薪工业界跃迁与硬科技创业路径</h1></div>
        <div class="tag">INDUSTRY TRACK</div>
      </div>
      <p class="small">无论是硕士/博士毕业后进入工业界，还是本科毕业直接在大湾区高科技企业历练，你的核心竞争力在于<strong>“能用 AI 与语义工具链重构复杂物理系统的研发与运维流程”</strong>。以下为 3 年、5 年、10 年的三阶段职业跃迁路径：</p>
      <table class="compact">
        <thead><tr><th style="width:16%;">职业阶段</th><th style="width:26%;">典型目标岗位与企业</th><th style="width:32%;">核心护城河与工作内容</th><th style="width:26%;">预期薪酬与成就锚点</th></tr></thead>
        <tbody>
          <tr>
            <td><strong>0–3 年<br/>起步期</strong><br/>(2029–2032)</td>
            <td>• eVTOL/航空 MBSE 工程师<br/>• 工业软件 AI 工具链研发<br/>• 机器人系统与仿真工程师<br/><em>(小鹏汇天/华为/大疆/峰飞)</em></td>
            <td>负责将产品需求转化为 SysML v2/Simulink 模型；开发内部 GraphRAG 知识库与自动化合规检查脚本；搭建 Omniverse/ROS 2 数字孪生测试床。</td>
            <td>国内 <strong>28–45万</strong> RMB/年<br/>北美 <strong>$150k–$210k</strong>/年<br/>主导 1–2 个子系统数字主线落地。</td>
          </tr>
          <tr>
            <td><strong>3–6 年<br/>跃升期</strong><br/>(2032–2035)</td>
            <td>• 复杂系统/E&amp;E 架构师<br/>• 认知数字孪生平台负责人<br/>• 适航数字化专家<br/><em>(主机厂/工业软件独角兽)</em></td>
            <td>主导整机/整厂级的跨学科系统架构设计；制定企业级工业本体（Ontology）标准与 AI4MBSE 研发规范；带队攻克 CAAC/ISO 功能安全认证闭环。</td>
            <td>国内 <strong>50–85万+</strong> RMB/年<br/>北美 <strong>$230k–$340k</strong>/年<br/>成为公司核心技术骨干。</td>
          </tr>
          <tr>
            <td><strong>6–10 年<br/>定义期</strong><br/>(2035+)</td>
            <td>• 首席系统架构师 / 总师<br/>• 工业 AI / 垂直 CAx 创业者<br/>• 顶尖高校教职 / 研究院院长</td>
            <td>掌握大型复杂装备全生命周期定义权；或基于 AI4MBSE、垂类工业本体与数字孪生中间件孵化工业软件创业公司，服务低空/半导体/新能源制造客户。</td>
            <td>国内 <strong>100万+</strong> 含期权股权<br/>北美 <strong>$400k–$600k+</strong><br/>具备行业标准话语权。</td>
          </tr>
        </tbody>
      </table>
      <div class="grid-2" style="margin-top:2mm;">
        <div class="card card-accent-cn">
          <h3>大湾区地利优势（南科大主场红利）</h3>
          <p class="small">深圳及大湾区集聚了全国最密集的低空经济产业链（大疆、小鹏汇天、丰翼）、国产工业软件攻坚力量（华为体系、中望等）以及机器人本体集群。在大三、大四期间，你可以极低成本参加大湾区产业论坛与头部企业实习，将学术研究直接转化为产业认知。</p>
        </div>
        <div class="card card-accent-us">
          <h3>潜在科研成果转化（创业期权）</h3>
          <p class="small">南科大高度鼓励硬科技成果转化。如果 L3 阶段开发的 <strong>“GraphRAG 驱动的 SysML v2 建模与适航验证插件”</strong> 或 <strong>“特定产线认知数字孪生底座”</strong> 在企业横向中验证有效，未来完全有机会依托南科大资产公司或大湾区创投生态走向商业化。</p>
        </div>
      </div>
      {f}
    </div>
    """)

    # ==================== P.15 3-YEAR GANTT ROADMAP ====================
    h, f = page_chrome("14", "大二至大四三年战略甘特图", 15)
    pages.append(f"""
    <div class="page">
      {h}
      <div class="sec-banner">
        <div><span class="kicker">EXECUTION TIMELINE // 2026.11–2029.06</span><h1>南科大自动化大二至大四（36个月）分阶段执行甘特图</h1></div>
        <div class="tag">ROADMAP</div>
      </div>
      <div class="chart-wrap">{c8}</div>
      <table class="compact">
        <thead><tr><th style="width:18%;">时间窗口</th><th style="width:27%;">学业与课程重心</th><th style="width:30%;">AI4DESE 科研与项目里程碑</th><th style="width:25%;">阶段验收硬指标</th></tr></thead>
        <tbody>
          <tr>
            <td><strong>大二上/寒假</strong><br/>(2026.11–2027.02)</td>
            <td>稳住数理、电路、C++/数据结构 GPA；完成首次导师 1v1 面谈。</td>
            <td>精读郑老师 3 篇代表作；完成 <strong>L1-P1 (SysML v2 解析器)</strong>；旁听组会。</td>
            <td>GPA ≥ 3.7；GitHub 上线第一个 SysML v2 开源小工具。</td>
          </tr>
          <tr>
            <td><strong>大二春季</strong><br/>(2027.03–2027.06)</td>
            <td>信号与系统、电子技术、《综合系统设计 I》（尝试融入 SysML 架构）。</td>
            <td>完成 <strong>L1-P2 (RMPFQ 故障知识图谱)</strong>；协助组内师兄师姐处理图谱/数据子任务。</td>
            <td>Neo4j + OWL 实战跑通；正式成为课题组活跃核心本科生。</td>
          </tr>
          <tr>
            <td><strong>大二暑假</strong><br/>(2027.07–2027.08)</td>
            <td>集中攻克英文学术写作与托福/雅思基础词汇（不占用学期核心课时间）。</td>
            <td>全力攻坚 <strong>L2-P3 (Design-on-Graph / GraphRAG 生成器)</strong>；立项大创项目。</td>
            <td>跑通 GraphRAG vs Vector RAG 消融实验；大创成功立项。</td>
          </tr>
          <tr>
            <td><strong>大三学年</strong><br/>(2027.09–2028.06)</td>
            <td>自控、现控、嵌入式、机器人感知、机器学习、《综合系统设计 II》。</td>
            <td>秋：<strong>L2-P4 (ROS 2 认知数字孪生闭环)</strong>；春：启动 <strong>L3 科研级课题</strong>并撰写英文论文初稿。</td>
            <td>论文投稿（JCR Q1 或顶会）；考出托福 ≥ 100 / GRE ≥ 325。</td>
          </tr>
          <tr>
            <td><strong>大三暑假</strong><br/>(2028.07–2028.09)</td>
            <td>确定深造（欧陆/北美/保研）或直接就业主线，打磨文书/CV。</td>
            <td>通过郑老师推荐赴 <strong>EPFL/海外合作组暑研</strong>，或进入头部 eVTOL/工业软件/机器人企业实习。</td>
            <td>收获 1 封强力海外推荐信或大厂转正实习经历；论文进入审稿/录用。</td>
          </tr>
          <tr>
            <td><strong>大四全学年</strong><br/>(2028.10–2029.06)</td>
            <td>完成保研/海外网申面试；高质量完成毕业设计（冲击校级优秀毕设）。</td>
            <td>将 L3 项目收尾并开源，沉淀为南科大本科毕业设计成果，完成知识交接。</td>
            <td>收割目标名校 PhD/Master Offer 或高薪 SSP Offer，顺利毕业！</td>
          </tr>
        </tbody>
      </table>
      {f}
    </div>
    """)

    # ==================== P.16 CYBERNETIC LOOP & 30-DAY CHECKLIST ====================
    h, f = page_chrome("15", "个人成长闭环控制与行动清单", 16)
    pages.append(f"""
    <div class="page">
      {h}
      <div class="sec-banner">
        <div><span class="kicker">CYBERNETIC GROWTH LOOP // NEXT 30 DAYS</span><h1>将自动控制原理用于自我管理：闭环迭代系统与未来 30 天行动清单</h1></div>
        <div class="tag">ACTION PLAN</div>
      </div>
      <div class="chart-wrap">{c9}</div>
      <h2>大二学生最易踩的三大战略误区（负反馈纠偏）</h2>
      <div class="grid-3" style="margin-bottom:2.2mm;">
        <div class="card card-accent-cn"><h3>误区 1：变成“纯 Prompt 调包侠”</h3><p class="small">只调 OpenAI API 写聊天机器人没有壁垒。必须坚持<strong>“控制与物理仿真 + 形式化 SysML/本体 + GraphRAG”</strong>的硬核底座，让工业界看到你不可替代的系统工程深度。</p></div>
        <div class="card card-accent-us"><h3>误区 2：闭门造车，久不与导师同步</h3><p class="small">害怕“没做出完美结果不敢见导师”是大忌。保持每两周一次的轻量级同步（哪怕只有 3 个进展和 1 个卡点），能帮你节省数周的无效试错时间。</p></div>
        <div class="card card-accent-kr"><h3>误区 3：只顾科研而丢掉核心课 GPA</h3><p class="small">南科大课程强度大，GPA 一旦低于 3.5，后续保研和申欧陆顶尖名校都会受阻。务必用时间块（Time-blocking）保障期末月与核心课的绝对优先级。</p></div>
      </div>
      <h2>未来 30 天立即行动清单（Next 30 Days Action Checklist）</h2>
      <table class="compact">
        <thead><tr><th style="width:14%;">时间节点</th><th style="width:48%;">具体可执行动作（Action Items）</th><th style="width:38%;">完成标志（Definition of Done）</th></tr></thead>
        <tbody>
          <tr><td><strong>Week 1</strong></td><td>下载并精读郑晓晨教授 3 篇核心论文（IJPR 2022 CDT、JMS 2023 航空本体、CAIE 2026 AI4MBSE 综述）。</td><td>输出 1 份结构化笔记（含每篇痛点、方法、工具链与 3 个待请教问题）。</td></tr>
          <tr><td><strong>Week 2</strong></td><td>向郑老师发送预约邮件，进行首次 1v1 学术导师面谈，申请旁听 AI4DESE 课题组例会。</td><td>完成首次 1v1 交流，明确自己大二下学期可切入的组内辅助工程模块。</td></tr>
          <tr><td><strong>Week 3</strong></td><td>本地搭建开发环境：VS Code + SysIDE（SysML v2）、Protégé、Neo4j Desktop、Python/Git 工作流。</td><td>成功运行 SysML v2 官方示例与 Neo4j Cypher 入门查询，建立个人学习 GitHub 库。</td></tr>
          <tr><td><strong>Week 4</strong></td><td>正式启动 <strong>L1-P1（SysML v2 无人机/小车建模与 Python 解析）</strong>，并同步制定下学期选课与 GPA 保障计划。</td><td>完成首个子系统的 SysML v2 文本建模并提交第一次 Git Commit，开启闭环迭代！</td></tr>
        </tbody>
      </table>
      <div class="card-dark" style="margin-top:2mm;">
        <p class="small" style="margin:0;"><strong style="color:#F59E0B;">结语：</strong>站在 2026 年的起点，你手握南科大自动化新工科平台与郑晓晨教授 AI4DESE 课题组两张稀缺好牌。以物理系统为根基，以形式化建模与认知数字孪生为杠杆，坚持“小步快跑、闭环反馈”，三年后的你必将站在低空经济、工业软件与智能制造时代的最前沿。</p>
      </div>
      {f}
    </div>
    """)

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"/>
<title>南科大郑晓晨课题组调研与大二自动化成长战略白皮书（2026–2035）</title>
<style>
{CSS}
</style>
</head>
<body>
{''.join(pages)}
</body>
</html>
"""
    return html


def main():
    parser = argparse.ArgumentParser(description="Compile 16-page Prof. Zheng AI4DESE Strategy Whitepaper PDF.")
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

    chrome_exe = _find_browser_executable(args.chrome_path)
    if not chrome_exe:
        raise RuntimeError("No Chromium/Chrome/Edge executable found on system.")

    print(f"[INFO] Using browser: {chrome_exe}")
    cmd = [
        chrome_exe,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        f"--print-to-pdf={out_pdf}",
        OUT_HTML.resolve().as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if res.returncode != 0 or not out_pdf.exists():
        raise RuntimeError(f"Chrome print-to-pdf failed (rc={res.returncode}): {res.stderr}")

    import fitz  # PyMuPDF
    doc = fitz.open(str(out_pdf))
    page_count = len(doc)
    print(f"[OK] Generated PDF -> {out_pdf} ({out_pdf.stat().st_size:,} bytes, {page_count} pages)")
    if page_count != 16:
        print(f"[WARN] Expected 16 pages, got {page_count}! Check for page overflow.")
    else:
        print("=== PAGE COUNT AUDIT: 16 / 16 PAGES -> OK ===")

    if not args.no_preview:
        for i, page in enumerate(doc):
            pix = page.get_pixmap(dpi=135)
            png_path = PREVIEW_DIR / f"page_{i+1:02d}.png"
            pix.save(str(png_path))
        print(f"[OK] Rendered {page_count} preview PNGs in {PREVIEW_DIR}")
    doc.close()


if __name__ == "__main__":
    main()
