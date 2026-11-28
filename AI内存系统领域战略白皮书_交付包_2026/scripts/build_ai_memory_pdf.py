# -*- coding: utf-8 -*-
"""
Build script for the 16-page Focused Whitepaper PDF:
AI内存系统领域全景战略白皮书：产业格局、薪酬透视、全球名校实验室与硬核自学指南（2026–2035）
Uses headless Chrome/Edge (--print-to-pdf + --dump-dom overflow audit) and PyMuPDF for 150 DPI PNG QA.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import ai_memory_charts as mcharts
from styles import CSS

SCRATCH_DIR = Path(__file__).resolve().parent
ROOT_DIR = SCRATCH_DIR.parent
PREVIEW_DIR = ROOT_DIR / "preview_pages"
OUT_HTML = SCRATCH_DIR / "report_ai_memory.html"
DEFAULT_OUT_PDF = ROOT_DIR / "AI内存系统领域产业薪资名校与自学全景白皮书_2026.pdf"
OUT_PDF = Path(os.environ.get("AI_MEMORY_OUT_PDF") or DEFAULT_OUT_PDF)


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
      <div class="ph-right">AI内存系统领域战略白皮书（2026–2035）</div>
    </div>
    """
    footer = f"""
    <div class="page-footer">
      <div>AI MEMORY SYSTEMS INTELLIGENCE · 2026.11 · US / EU / CN / KR · SUSTECH AIM</div>
      <div class="pf-num">P.{page_num:02d} / {total_pages:02d}</div>
    </div>
    """
    return header, footer


def build_html() -> str:
    c1 = mcharts.svg_memory_hierarchy_wall()
    c2 = mcharts.svg_memory_industry_shares_and_market()
    c3 = mcharts.svg_kv_inference_memory_stack()
    c4 = mcharts.svg_memory_tech_evolution_timeline()
    c5 = mcharts.svg_memory_salary_benchmarks()
    c6 = mcharts.svg_memory_comp_structure_ppp()
    c7 = mcharts.svg_global_memory_labs_heatmap()
    c8 = mcharts.svg_self_study_skill_tree()
    c9 = mcharts.svg_sustech_memory_gantt()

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
          <span>STRATEGIC RESEARCH WHITEPAPER // AI MEMORY SYSTEMS</span>
          <span class="cover-pill">2026.11 BASELINE · 2035 HORIZON</span>
        </div>

        <div class="cover-hero">
          <div class="cover-kicker">INDUSTRY LANDSCAPE · COMPENSATION · GLOBAL LABS · SELF-STUDY ROADMAP</div>
          <h1 class="cover-title">
            AI内存系统领域<br/>
            <span class="hl">产业、薪资、名校与自学</span><br/>
            全景战略白皮书
          </h1>
          <p class="cover-subtitle">
            系统剖析 HBM4/SOCAMM2/CXL 3.1 硬件底座、Dynamo-NIXL/LMCache/Mooncake/3FS 推理内存软件栈，以及中美韩欧高薪岗位分布、全球 12 大顶尖实验室选校指南与南科大自动化本科 30 个月硬核自学实战路线（2026–2035）。
          </p>

          <div class="cover-pillars">
            <div class="cover-pillar">
              <div class="num">PILLAR 01 // 产业与技术栈</div>
              <div class="ttl">HBM4 × CXL 3.1 × KV软件栈</div>
              <div class="desc">拆解韩系83% HBM寡头、Astera Labs/澜起CXL互连生态，与分离式推理KV缓存存储系统全链路。</div>
            </div>
            <div class="cover-pillar amber">
              <div class="num">PILLAR 02 // 薪酬实证穿透</div>
              <div class="ttl">中美韩三大岗位族总包对标</div>
              <div class="desc">基于Levels.fyi与2026校社招口径，穿透NVIDIA/Micron/Astera/SK海力士/澜起/国内Infra真实回报。</div>
            </div>
            <div class="cover-pillar teal">
              <div class="num">PILLAR 03 // 名校与自学圣经</div>
              <div class="ttl">全球12大实验室 × 开源靶场</div>
              <div class="desc">深度评测ETH/UIUC/Berkeley/KAIST/清华等实验室，配套课程、书籍、Ramulator2/3FS实战清单。</div>
            </div>
          </div>
        </div>

        <div class="cover-bottom">
          <div class="cover-stats">
            <div class="cover-stat"><div class="v">04</div><div class="l">存储层级与软件栈</div></div>
            <div class="cover-stat"><div class="v">09</div><div class="l">全矢量工程图表</div></div>
            <div class="cover-stat"><div class="v">12+</div><div class="l">美欧韩中顶尖实验室</div></div>
            <div class="cover-stat"><div class="v">2035</div><div class="l">十年技术与职业视窗</div></div>
          </div>
          <div class="cover-sign">
            <div><strong style="color:#FFFFFF;">面向读者：</strong>南方科技大学 自动化与智能制造学院 (AIM) 本科生及AI Infra研究者</div>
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
          <span class="kicker">EXECUTIVE SUMMARY // WHY AI MEMORY SYSTEMS DOMINATE 2026–2035</span>
          <h1>执行摘要：当“存储墙”成为AI第一瓶颈，人才如何精准卡位？</h1>
        </div>
        <div class="tag">核心战略总览</div>
      </div>

      <div class="thesis-box">
        <strong>核心战略判断：</strong>2026年AI基础设施的核心矛盾已从“FLOPS算力匮乏”全面转向<strong>“AI内存系统（带宽、容量、池化与KV调度）”</strong>。长上下文推理、慢思考（Test-Time Scaling）与Agent并发导致Decode阶段超70%时间卡在访存。掌握<strong>“DRAM/HBM物理与CXL互连 + 分布式KV存储引擎（Mooncake/LMCache/NIXL/3FS）”</strong>的跨层人才，正享受全球半导体与AI Infra领域最高的薪资溢价与学术红利。
      </div>

      <div class="grid-4" style="margin: 2mm 0 2.8mm 0;">
        <div class="kpi-box teal">
          <div class="kpi-val">83%</div>
          <div class="kpi-lbl">韩系掌控全球HBM营收</div>
          <div class="kpi-sub">SK海力士(50%)+三星(33%)卡位咽喉；HBM4单价翻倍至~$31.5/GB。</div>
        </div>
        <div class="kpi-box">
          <div class="kpi-val">$27–80万</div>
          <div class="kpi-lbl">美系AI内存架构师总包</div>
          <div class="kpi-sub">NVIDIA/Micron/Astera Labs核心内存与CXL架构师享巨额RSU复利。</div>
        </div>
        <div class="kpi-box amber">
          <div class="kpi-val">0.15</div>
          <div class="kpi-lbl">国内AI Infra/存储供需比</div>
          <div class="kpi-sub">7家大厂抢1位KV缓存/存储系统工程师，清北上交华科名校组供不应求。</div>
        </div>
        <div class="kpi-box navy">
          <div class="kpi-val">12大实验室</div>
          <div class="kpi-lbl">美欧韩中顶尖学术坐标</div>
          <div class="kpi-sub">ETH SAFARI、UIUC、Berkeley SkyLab、KAIST CAMELab与清华MADSys全景拆解。</div>
        </div>
      </div>

      <h2 class="blue">白皮书结构导航（TABLE OF CONTENTS — 聚焦产业、薪资、名校、自学）</h2>
      <div class="card" style="padding: 1.8mm 4mm;">
        <div class="toc-item">
          <div class="toc-num">CH.01</div>
          <div>
            <div class="toc-title">产业全景：AI“存储墙”第一性原理、硬件寡头格局与软件定义KV生态</div>
            <div class="toc-sub">四级存储剪刀差 · HBM4/SOCAMM2/CXL 3.1市场规模 · NVIDIA Dynamo-NIXL/LMCache/Mooncake/3FS全链路 · 2035技术演进与国产化机会</div>
          </div>
          <div class="toc-pg">P.03 – P.06</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">CH.02</div>
          <div>
            <div class="toc-title">薪酬透视：2026中美韩AI内存系统三大岗位族总包、股权结构与PPP实证</div>
            <div class="toc-sub">Levels.fyi与国内大厂/IC龙头真实锚点（NVIDIA/Micron/Astera/SK海力士/澜起/长鑫/字节）· RSU与OP分红池机制 · 税后PPP购买力校正</div>
          </div>
          <div class="toc-pg">P.07 – P.08</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">CH.03</div>
          <div>
            <div class="toc-title">名校矩阵：美国、欧洲(ETH)、韩国(KAIST/SNU)与中国顶尖内存系统实验室深度调研</div>
            <div class="toc-sub">UIUC/CMU/Berkeley/Stanford/MIT/Gatech项目拆解 · 12大王牌实验室五维热力图 · 选校决策树与PI套磁实战蓝本</div>
          </div>
          <div class="toc-pg">P.09 – P.11</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">CH.04</div>
          <div>
            <div class="toc-title">自学圣经：权威教材、全球神课、顶会论文地图、开源工具树与南科大AIM实战路线</div>
            <div class="toc-sub">Onur Mutlu/CS149/CS336/mlsysbook精选 · Ramulator2/CXLMemSim/Triton/vLLM/Mooncake/3FS四层技能树 · 南科大30个月甘特图</div>
          </div>
          <div class="toc-pg">P.12 – P.14</div>
        </div>
        <div class="toc-item" style="border-bottom:none;">
          <div class="toc-num">CH.05</div>
          <div>
            <div class="toc-title">项目落地方案与2026–2035战略风险对冲</div>
            <div class="toc-sub">四大零GPU至集群级黄金实操项目Blueprint · 新手避坑指南 · 未来十年五大范式转移与行动纲领</div>
          </div>
          <div class="toc-pg">P.15 – P.16</div>
        </div>
      </div>

      <div class="thesis-box amber" style="margin-top:2.5mm;">
        <strong>阅读与使用建议：</strong>若你正在选方向与评估投资回报，请精读 <strong>CH.01–CH.02（P.03–P.08）</strong>；若你计划大三申请美欧韩硕博或国内保研，重点对照 <strong>CH.03（P.09–P.11）</strong> 锁定靶向导师；若你今晚就要开始写代码与做科研积木，请直接翻到 <strong>CH.04–CH.05（P.12–P.15）</strong> 按清单打卡。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 3: CH01 INDUSTRY PART 1 - MEMORY WALL & HIERARCHY ====================
    h, f = page_chrome("CHAPTER 01", "产业篇 (1/4)：AI存储墙第一性原理与四级内存架构", 3)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 01 // INDUSTRY FIRST PRINCIPLES &amp; MEMORY HIERARCHY</span>
          <h1>AI“存储墙”第一性原理：为什么内存系统决定了大模型TCO上限？</h1>
        </div>
        <div class="tag">产业底座分析</div>
      </div>

      <p>过去二十年，AI加速器峰值算力（FLOPS）每两年提升约20倍，而DRAM/HBM内存带宽每两年仅提升约2倍，“硬件算存剪刀差”持续扩大。在大模型进入<strong>长上下文（128K–2M Tokens）、推理期慢思考（Test-Time Scaling）与多智能体高并发</strong>阶段后，系统瓶颈已全面从计算转移至数据搬运与KV Cache容量管理。</p>

      <div class="chart-wrap">
        {c1}
      </div>

      <h2 class="blue">大模型两阶段（Prefill vs. Decode）截然不同的内存系统诉求</h2>
      <div class="grid-2" style="margin-bottom:2mm;">
        <div class="card card-accent-us">
          <h3>Prefill（首字计算阶段）：算力受限但“写KV带宽”敏感</h3>
          <p class="small">一次性并行处理数万Token提示词，计算密度高（Compute-Bound），但会瞬间生成海量KV Cache张量。若缺乏<strong>MLA（多头潜在注意力压缩）</strong>或高速前缀缓存复用（LMCache/RadixCache），首字延迟（TTFT）将急剧恶化，重复计算吞噬整个集群算力。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>Decode（自回归生成阶段）：极致内存带宽与容量受限</h3>
          <p class="small">每生成一个Token都必须将数百GB模型权重与不断膨胀的KV Cache从HBM搬运至片上SRAM计算，算存比（FLOPs/Byte）极低。<strong>70%以上的耗时耗费在等待内存搬运</strong>；一旦Batch增大，单卡HBM容量立刻见底，迫使系统向<strong>CXL池化与NVMe卸载</strong>扩展。</p>
        </div>
      </div>

      <table class="compact">
        <thead>
          <tr>
            <th style="width:18%;">内存层级</th>
            <th style="width:18%;">典型带宽与延迟</th>
            <th style="width:20%;">单节点容量量级</th>
            <th style="width:22%;">核心技术瓶颈</th>
            <th style="width:22%;">高附加值破壁路径</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>L0 片上SRAM / TMEM</strong></td>
            <td class="mono">20–80 TB/s · &lt;1ns</td>
            <td class="mono">50–150 MB / 芯片</td>
            <td>SRAM微缩停滞、漏电功耗高</td>
            <td>FlashAttention算子融合、数字SRAM-CIM</td>
          </tr>
          <tr>
            <td><strong>L1 HBM4 / GDDR7</strong></td>
            <td class="mono">8–16 TB/s · ~100ns</td>
            <td class="mono">192–288 GB / 卡</td>
            <td>TSV良率、热密度与2×代际涨价</td>
            <td>4nm定制逻辑Base Die、HBM-PIM近存</td>
          </tr>
          <tr>
            <td><strong>L2 CXL 3.1 / SOCAMM2</strong></td>
            <td class="mono">0.4–1.2 TB/s · 170–300ns</td>
            <td class="mono">2–16 TB / 节点池</td>
            <td>跨机架缓存一致性与PCIe/CXL拥塞</td>
            <td>Astera Scorpio/Leo交换、Mooncake池化</td>
          </tr>
          <tr>
            <td><strong>L3 全闪NVMe / 3FS</strong></td>
            <td class="mono">0.1–0.4 TB/s · 10–80μs</td>
            <td class="mono">PB级 / 集群共享</td>
            <td>内核FUSE上下文切换开销大</td>
            <td>USRBIO用户态旁路、GPUDirect Storage</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 4: CH01 INDUSTRY PART 2 - HARDWARE OLIGOPOLY & MARKET ====================
    h, f = page_chrome("CHAPTER 01", "产业篇 (2/4)：HBM4寡头、CXL 3.1池化与SOCAMM2硬件格局", 4)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 01 // HARDWARE MEMORY ECOSYSTEM &amp; 2035 TAM</span>
          <h1>硬件内存产业全景：HBM4双雄争霸、CXL 3.1互连爆发与SOCAMM2导入</h1>
        </div>
        <div class="tag">硬件产业链</div>
      </div>

      <p>2026年全球AI硬件内存产业链呈现<strong>“韩国卡位HBM制造咽喉、美国主导CXL协议与高端内存控制器、中国依托DRAM扩产与内存接口芯片实现关键节点突破”</strong>的三极分工。HBM4将位宽从1024-bit翻倍至2048-bit并引入4nm/5nm定制逻辑Base Die，彻底改写了存储芯片与逻辑代工的产业边界。</p>

      <div class="chart-wrap">
        {c2}
      </div>

      <h2 class="blue">AI内存硬件三大核心赛道标杆企业与技术卡位矩阵（2026最新实证）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:17%;">细分硬件赛道</th>
            <th style="width:27%;">全球核心玩家与最新进展 (2026)</th>
            <th style="width:28%;">技术演进核心壁垒</th>
            <th style="width:28%;">中国产业链位置与突破口</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>HBM4/4E<br/>与定制Base Die</strong></td>
            <td><span class="badge b-kr">KR</span> <strong>SK海力士(50%)</strong>联合TSMC量产Rubin HBM4；<br/><span class="badge b-kr">KR</span> <strong>三星(33%)</strong>靠4nm自研底片冲击38%；<br/><span class="badge b-us">US</span> <strong>美光(18%)</strong>主打高能效HBM3E/4</td>
            <td>2048-bit超宽TSV与混合键合良率；Base Die从传统DRAM工艺转向FinFET逻辑代工（集成PHY/BIST/近存路由）</td>
            <td>先进制程与EUV受限下，<strong>长鑫存储(CXMT)</strong>稳步推进DDR5/LPDDR5X产能与HBM技术攻关；<strong>华为昇腾超节点</strong>以系统级高速互联弥补单卡HBM代差</td>
          </tr>
          <tr>
            <td><strong>CXL 3.1/3.2<br/>池化与控制器</strong></td>
            <td><span class="badge b-us">US</span> <strong>Astera Labs</strong>推出<strong>Leo X-Series</strong>（专攻Agent KV卸载）与<strong>Leo 2</strong>（PCIe 6/CXL 3.2）+ Scorpio交换机；三星CMM-D、Marvell</td>
            <td>多头设备(MHD)硬件缓存一致性、170–300ns跨主机池化延迟控制、Switch Fabric拥塞调度</td>
            <td><span class="badge b-cn">CN</span> <strong>澜起科技</strong>稳居全球内存接口芯片(RCD/DB/CKD)及CXL MXC控制器第一梯队，直接参与全球服务器内存生态定价</td>
          </tr>
          <tr>
            <td><strong>SOCAMM2 /<br/>LPDDR5X &amp; GDDR7</strong></td>
            <td>SK海力士/三星/美光同步推进<strong>SOCAMM2</strong>服务器模块化低功耗内存，配合NVIDIA Vera Rubin CPU侧大内存扩展</td>
            <td>高密度紧凑模组散热、信号完整性(SI/PI)与超高频DDR5/LPDDR5X时钟驱动芯片</td>
            <td>端侧AI PC/手机与国产AI服务器同步导入高带宽LPDDR5X/CAMM2，带动国产内存封测与信号调理芯片放量</td>
          </tr>
        </tbody>
      </table>

      <div class="card card-accent-navy" style="margin-top:1.5mm;">
        <h3>产业关键洞察：为什么“CXL互联与内存接口芯片”是硬件界利润率最高的隐形冠军？</h3>
        <p class="small">相比动辄百亿美元晶圆厂重资产投入的DRAM IDM制造，<strong>Fabless内存接口与CXL交换控制器厂商（如美国Astera Labs、中国澜起科技）</strong>毛利率常年高达60%–70%以上。随着AI服务器单机内存容量向TB级跃升，信号完整性重定时器（Retimer）、MXC主控芯片与Switch芯片的ASP随PCIe 6.0 / CXL 3.2同步倍增，是硬件工程师ROI最高的切入点之一。</p>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 5: CH01 INDUSTRY PART 3 - SOFTWARE KV STACK ====================
    h, f = page_chrome("CHAPTER 01", "产业篇 (3/4)：软件定义KV内存全链路", 5)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 01 // SOFTWARE-DEFINED AI MEMORY &amp; KV CACHE STACK</span>
          <h1>系统软件破壁：从单卡显存迈向集群级“分层KV内存操作系统”</h1>
        </div>
        <div class="tag">软件Infra核心</div>
      </div>

      <p>当物理HBM受限于成本与封装面积时，2025–2026年全球AI基础设施最惊艳的突破来自<strong>系统软件层对集群内存的重新组织</strong>。以<strong>NVIDIA Dynamo + NIXL、LMCache、清华/月之暗面Mooncake、DeepSeek 3FS</strong>为代表的开源与工业标准，正在将分散的HBM、CPU DRAM与NVMe SSD虚拟化为统一的“AI记忆池”。</p>

      <div class="chart-wrap">
        {c3}
      </div>

      <h2 class="blue">2026 生产级AI推理内存四大核心组件深度拆解</h2>
      <div class="grid-2">
        <div class="card card-accent-us">
          <h3>1. NVIDIA Dynamo 与 NIXL（统一异构内存传输基座）</h3>
          <p class="small"><strong>定位：</strong>Dynamo是NVIDIA开源的分布式推理编排引擎，核心内置<strong>KV Block Manager (KVBM)</strong>；<strong>NIXL (Inference Transfer Library)</strong> 则提供极简点对点内存传输抽象，自动在NVLink、InfiniBand RDMA、RoCE与NVMe GPUDirect Storage间路由KV张量，并已原生支持Mooncake传输引擎插件。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>2. Mooncake（清华MADSys × 月之暗面 KVCache中心化调度）</h3>
          <p class="small"><strong>定位：</strong>FAST'25最佳论文代表作。彻底推翻“算力中心化”调度，提出以<strong>KVCache为中心的Prefill/Decode分离架构（Mooncake Store）</strong>。把集群内所有服务器的闲置CPU内存、SSD与RDMA网卡整合为全局分布式KV池，在保证TTFT与TPOT SLA前提下吞吐量数倍跃升。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>3. LMCache（“预计算一次，随处复用”分层KV引擎）</h3>
          <p class="small"><strong>定位：</strong>UC Berkeley等高校与社区推动的开源KV缓存中间件，已作为主力缓存层集成进vLLM与NVIDIA Dynamo。支持将任意重复上下文的KV块按Token粒度切分，智能路由卸载至CPU RAM、Redis、GDS本地盘或<strong>Mooncake / DeepSeek 3FS</strong>远端池，消除多轮重复Prefill。</p>
        </div>
        <div class="card card-accent-navy">
          <h3>4. DeepSeek 3FS &amp; MLA（存储旁路 + 算法压降双管齐下）</h3>
          <p class="small"><strong>定位：</strong><strong>MLA（Multi-head Latent Attention）</strong>通过低秩联合压缩将每Token KV Cache显存占用压降一个数量级；<strong>3FS (Fire-Flyer File System)</strong> 则通过<strong>USRBIO用户态环形I/O</strong>完全绕开Linux内核FUSE开销，与LMCache 3FS Connector结合榨干PB级全闪SSD集群带宽。</p>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 6: CH01 INDUSTRY PART 4 - TIMELINE & LOCALIZATION ====================
    h, f = page_chrome("CHAPTER 01", "产业篇 (4/4)：2026–2035技术演进图与国产替代战略窗口", 6)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 01 // 10-YEAR EVOLUTION &amp; CHINA LOCALIZATION WINDOW</span>
          <h1>2026–2035 AI内存系统演进路线图与六大高毛利职业切入点</h1>
        </div>
        <div class="tag">十年产业演进</div>
      </div>

      <div class="chart-wrap">
        {c4}
      </div>

      <h2 class="blue">AI内存系统六大核心工程方向：技术壁垒、代表公司与国产替代机会</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:18%;">工程岗位方向</th>
            <th style="width:28%;">核心工作内容与技术壁垒</th>
            <th style="width:27%;">海外标杆雇主</th>
            <th style="width:27%;">国内高确定性雇主与红利</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>1. HBM/DRAM/PIM<br/>架构与逻辑设计</strong></td>
            <td>HBM4 Base Die逻辑、SRAM/3D-DRAM存算宏、Refresh/RowHammer可靠性架构</td>
            <td>SK Hynix、Samsung DS、Micron、NVIDIA、AMD</td>
            <td>长鑫存储、华为海思、亿铸科技、后摩智能（国产替代2–3×溢价）</td>
          </tr>
          <tr>
            <td><strong>2. CXL/UCIe 高速互连<br/>与控制器开发</strong></td>
            <td>CXL 3.1/3.2协议栈、SerDes PHY、缓存一致性Switch与内存池化控制器RTL/验证</td>
            <td>Astera Labs、Broadcom、Marvell、Rambus</td>
            <td>澜起科技、华为2012/海思、壁仞/摩尔线程等国产超节点芯片厂</td>
          </tr>
          <tr>
            <td><strong>3. 推理KV Cache<br/>与调度系统Infra</strong></td>
            <td>vLLM/SGLang内存分页调度、Prefill/Decode分离、LMCache/Mooncake分层缓存</td>
            <td>OpenAI、Anthropic、xAI、Google、NVIDIA Dynamo</td>
            <td>DeepSeek、字节Seed、阿里云、腾讯混元、月之暗面、硅基流动</td>
          </tr>
          <tr>
            <td><strong>4. 分布式存储<br/>与RDMA/NVMe引擎</strong></td>
            <td>3FS/USRBIO用户态I/O、io_uring、InfiniBand/RoCE零拷贝、GPUDirect Storage</td>
            <td>NVIDIA NIXL、Meta AI Infra、AWS EFA、CoreWeave</td>
            <td>华为存储/鲲鹏、字节火山引擎、阿里云盘古/CPFS、焱融科技</td>
          </tr>
          <tr>
            <td><strong>5. 内存感知编译器<br/>与GPU Kernel优化</strong></td>
            <td>Triton/CUTLASS算子融合、Tensor Memory调度、量化与稀疏访存重排</td>
            <td>NVIDIA、Modular、Anthropic Performance Team</td>
            <td>华为CANN/毕昇编译器、字节/腾讯AI编译器组、国产GPU软件栈</td>
          </tr>
          <tr>
            <td><strong>6. 系统性能建模<br/>与软硬协同仿真</strong></td>
            <td>Ramulator 2.0 / Gem5 / CXLMemSim周期精确建模，主导下一代芯片PPA定义</td>
            <td>NVIDIA Architecture、Google TPU、Meta MTIA</td>
            <td>各大厂体系结构研究院（华为海思体系部、阿里达摩院/平头哥）</td>
          </tr>
        </tbody>
      </table>

      <div class="thesis-box" style="margin-top:1.5mm;">
        <strong>中国工程师的结构性机遇：</strong>在先进EUV与HBM4受限的约束下，中国被迫走出了两条极具含金量的创新道路——<strong>向上靠系统软件（Mooncake/3FS/MLA）极致压榨有限显存与SSD带宽</strong>，以及<strong>横向靠超节点高速互联（UnifiedBus）与CXL接口芯片（澜起）突破单卡内存天花板</strong>。这两类人才在国内几乎不受模型应用层内卷影响，属于典型的“越老越吃香”硬资产。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 7: CH02 COMPENSATION PART 1 ====================
    h, f = page_chrome("CHAPTER 02", "薪资篇 (1/2)：2026中美韩AI内存系统薪资实证", 7)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 02 // 2026 CROSS-BORDER COMPENSATION BENCHMARK</span>
          <h1>薪资透视：中美韩 AI 内存系统三大岗位族总包实证对比</h1>
        </div>
        <div class="tag">薪酬实证数据</div>
      </div>

      <p>与容易受风口波动影响的浅层应用开发不同，AI内存系统横跨半导体设计与高性能分布式系统两大高壁垒领地。基于<strong>Levels.fyi 2026年11月最新提交数据、SK海力士劳资利润分配实况、以及国内2026届秋招/社招一线核实口径</strong>，以下对标三大核心岗位族。</p>

      <div class="chart-wrap">
        {c5}
      </div>

      <h2 class="blue">2026 中美韩代表企业真实总包（Total Comp）精确锚点表</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:19%;">标杆企业与地区</th>
            <th style="width:27%;">对应AI内存系统核心岗位</th>
            <th style="width:24%;">2026 实证总包区间</th>
            <th style="width:30%;">薪酬构成与核心涨薪逻辑</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="badge b-us">US</span> <strong>NVIDIA</strong></td>
            <td>AI/Systems/Memory Architect (IC3–IC6)</td>
            <td class="mono"><strong>$265K – $600K+</strong><br/><span class="small">IC4约$340–410K; IC5达$405–511K+</span></td>
            <td>高Base + 前置归属(Front-loaded)巨额RSU与年度增发，架构师中位$270K–$340K+</td>
          </tr>
          <tr>
            <td><span class="badge b-us">US</span> <strong>Micron 美光</strong></td>
            <td>MTS / Principal Memory Architect / HBM Firmware</td>
            <td class="mono"><strong>$240K – $718K</strong><br/><span class="small">体系架构师均值$516K–$718K</span></td>
            <td>HBM3E/HBM4需求引爆存储厂估值，核心Silicon/Memory Architect突破传统芯片薪资天花板</td>
          </tr>
          <tr>
            <td><span class="badge b-us">US</span> <strong>Astera Labs</strong></td>
            <td>CXL/PCIe Engineer → Principal Technologist</td>
            <td class="mono"><strong>$224K – $800K</strong><br/><span class="small">Principal级别$360K–$485K–$800K</span></td>
            <td>AI服务器CXL/PCIe连接绝对龙头，股权与期权弹性极高，紧缺Memory Subsystem专家</td>
          </tr>
          <tr>
            <td><span class="badge b-kr">KR</span> <strong>SK海力士 / 三星</strong></td>
            <td>HBM4/CXL核心研发 (韩国总部 / 美研所)</td>
            <td class="mono"><strong>1.1–4.5亿 KRW</strong><br/><span class="small">折$7.8–32万; 美研高级岗$160–320K+</span></td>
            <td>SK海力士取消PS奖金上限，锁定<strong>10%营业利润全员分红</strong>，触发韩国存储工程师造富潮</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">CN</span> <strong>澜起科技</strong></td>
            <td>内存接口/CXL MXC芯片设计、验证与底层软件</td>
            <td class="mono"><strong>40–65万+ RMB</strong><br/><span class="small">应届硕博起步; 资深叠加股权更高</span></td>
            <td>全球内存接口芯片寡头级Fabless，现金流极充沛，A股芯片设计人均创利与年终奖标杆</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">CN</span> <strong>长鑫存储 (CXMT)</strong></td>
            <td>DRAM芯片研发、先进封装与工艺整合</td>
            <td class="mono"><strong>30–45万+ RMB</strong><br/><span class="small">应届硕博常规; 资深专家包更高</span></td>
            <td>国产DRAM绝对主力，科创板与扩产周期下研发投入巨大，合肥/京/沪多地布局</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">CN</span> <strong>DeepSeek/字节/华为</strong></td>
            <td>KV Cache池化、3FS存储与推理引擎架构师</td>
            <td class="mono"><strong>45–280万 RMB</strong><br/><span class="small">应届顶博/天才少年可达100万+</span></td>
            <td>受<strong>0.15极低供需比</strong>拉动，精通vLLM/Mooncake/RDMA/CUDA的骨干享30%–50%跳槽溢价</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 8: CH02 COMPENSATION PART 2 ====================
    h, f = page_chrome("CHAPTER 02", "薪资篇 (2/2)：薪酬结构、税后PPP与“软硬剪刀差”套利", 8)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 02 // PAY STRUCTURE, OP BONUS POOLS &amp; PPP REALITY</span>
          <h1>穿透名义美元：股权复利、韩系OP分红池与税后PPP真实购买力</h1>
        </div>
        <div class="tag">薪酬结构拆解</div>
      </div>

      <p>跨国职业规划绝不能只看汇率换算后的名义总包。2026年中美韩AI内存领域存在着三种截然不同的财富分配机制，配合当地边际税率、居住成本与行业供需剪刀差，决定了工程师真实的资产积累速度。</p>

      <div class="chart-wrap">
        {c6}
      </div>

      <h2 class="blue">必须看透的四大薪酬结构性真相与个体套利策略</h2>
      <div class="grid-2" style="margin-bottom:2mm;">
        <div class="card card-accent-us">
          <h3>真相一：美国溢价来自“平台RSU复利”，非普通硅谷码农</h3>
          <p class="small">美国全行业软件/硬件工程师中位总包仅约$16万–$18万，但在<strong>NVIDIA、Astera Labs、Micron、Anthropic</strong>等AI内存/算力核心节点，50%–65%总包由RSU股权构成，3–5年骨干即可跳升至$31万–$45万+。赴美留学的ROI完全取决于能否通过硬核系统能力挤入前10%平台。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>真相二：韩国出现罕见的“硬件暴富、纯软偏低”剪刀差</h3>
          <p class="small">韩国普通AI软件岗总包仅约$6.2万–$9.0万（约0.85–1.25亿韩元），但存储半导体领域正在经历超级周期：SK海力士取消分红上限并锁定10%营业利润分红池后，HBM研发骨干实际年包远超同资历韩国软件工程师2倍以上。<strong>去韩国读博/工作，锁定KAIST/SNU→HBM/CXL硬件链路回报率最高。</strong></p>
        </div>
        <div class="card card-accent-cn">
          <h3>真相三：中国“74% PPP购买力”与0.15供需比的含金量</h3>
          <p class="small">虽然中国骨干工程师名义美元总包约为硅谷的42%，但扣除加州高额联邦+州税（综合约35%–40%）及高昂房租生活成本后，深圳/上海核心AI Infra与澜起等头部IC骨干的<strong>税后真实购买力（PPP）已达硅谷的74%</strong>，且拥有全球最充沛的国产超节点与大规模集群练兵场景。</p>
        </div>
        <div class="card card-accent-navy">
          <h3>真相四：警惕“假AI开发”贬值，拥抱“硬件+系统”交叉复合</h3>
          <p class="small">2026年单纯调API、微调开源权重或写浅层前端的岗位已出现严重通缩；而能够看懂<strong>DRAM物理时序、编写Triton算子、调优RDMA/3FS I/O路径、定位CXL内存泄露</strong>的工程师几乎没有替代品，在任何周期下都稳居薪酬哑铃最顶端的10%。</p>
        </div>
      </div>

      <div class="thesis-box amber">
        <strong>个人职业财富公式：</strong>长期净资产增速 = <strong>核心技术栈稀缺度（越接近存储墙与I/O底层越稀缺）× 平台利润池乘数（RSU / 10% OP池 / 头部Fabless股权）× 所在区域税后PPP留存率</strong>。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 9: CH03 UNIVERSITIES PART 1 - US TOP LABS ====================
    h, f = page_chrome("CHAPTER 03", "名校篇 (1/3)：美国顶尖大学AI内存系统项目与王牌实验室调研", 9)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 03 // GLOBAL ELITE GRADUATE PROGRAMS — UNITED STATES</span>
          <h1>美国顶尖大学 AI 内存系统研究生项目（MS / PhD）与王牌课题组全景</h1>
        </div>
        <div class="tag">美国名校矩阵</div>
      </div>

      <p>美国在AI内存系统研究上呈现出<strong>“系统软件（加州系/CMU）+ 硬件体系结构与PIM（UIUC/Gatech/UT Austin）”</strong>双轮驱动的统治力。申请时切忌只看US News综排，必须精准匹配在<strong>ISCA / MICRO / HPCA / ASPLOS / OSDI / SOSP / MLSys</strong>持续产出内存系统代表作的实验室。</p>

      <table class="compact">
        <thead>
          <tr>
            <th style="width:15%;">顶尖大学与项目</th>
            <th style="width:24%;">AI内存系统核心PI与实验室</th>
            <th style="width:29%;">主攻细分方向与代表开源/论文成果</th>
            <th style="width:32%;">南科大本科生申请策略与切入点</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>UIUC</strong><br/><span class="small">CS (MS/PhD)<br/>ECE (MS/PhD)</span></td>
            <td><strong>Saugata Ghose</strong> (SAFARI系)<br/><strong>Nam Sung Kim</strong> (AMD Chair)<br/><strong>Josep Torrellas</strong></td>
            <td>DRAM物理与PIM、HBM-PIM、CXL内存池化、SSD-GPU协同、数据中心缓存一致性</td>
            <td><span class="badge b-us">全美内存圣地</span> 极其看重体系结构与硬件仿真功底；基于<strong>Ramulator 2.0</strong>做HBM/CXL扩展极易获UIUC导师青睐</td>
          </tr>
          <tr>
            <td><strong>UC Berkeley</strong><br/><span class="small">EECS (MS/PhD)<br/>MEng EECS</span></td>
            <td><strong>SkyLab</strong> (Ion Stoica)<br/><strong>SLICE Lab</strong> (Asanović / Sophia Shao)</td>
            <td><strong>vLLM / LMCache / 分离式推理</strong>系统软件、RISC-V开源芯片与AI加速器内存层级</td>
            <td>全美软件定义KV Cache与开源AI Infra风暴眼；向<strong>vLLM / LMCache</strong>提交高质量PR是最硬敲门砖</td>
          </tr>
          <tr>
            <td><strong>Stanford</strong><br/><span class="small">CS / EE (MS/PhD)</span></td>
            <td><strong>Christos Kozyrakis</strong><br/><strong>Mark Horowitz</strong><br/><strong>Kunle Olukotun</strong></td>
            <td>Warehouse-Scale CXL内存池化、VLSI低功耗DRAM电路、数据流(Dataflow)加速器内存架构</td>
            <td>竞争极激烈，优先争取大三暑研（UGVR或独立套磁）；需兼备顶会一作或极强软硬全栈系统履历</td>
          </tr>
          <tr>
            <td><strong>CMU</strong><br/><span class="small">ECE (MS/PhD)<br/>CS / PDL</span></td>
            <td><strong>Parallel Data Lab (PDL)</strong><br/><strong>Nathan Beckmann / Brandon Lucia</strong></td>
            <td>分布式存储系统、智能缓存淘汰策略、非易失内存与间歇计算体系结构</td>
            <td>CMU MSCS/MS-ECE是赴美高ROI黄金跳板；PDL与工业界(NVIDIA/Meta)存储组绑定极深</td>
          </tr>
          <tr>
            <td><strong>MIT CSAIL</strong><br/><span class="small">EECS (PhD直博为主)</span></td>
            <td><strong>Vivienne Sze / Song Han</strong><br/><strong>Joel Emer / Daniel Sanchez</strong></td>
            <td>稀疏/量化加速器(Eyeriss/SpArch)、数据流映射(Timeloop)、硬件缓存分区与调度</td>
            <td>MIT极重第一性原理与数学+硬件协同（如量化压缩减少HBM访存）；用Timeloop/量化Kernel作品集套磁</td>
          </tr>
          <tr>
            <td><strong>Georgia Tech</strong><br/><span class="small">ECE / CS (MS/PhD)</span></td>
            <td><strong>Moinuddin Qureshi</strong><br/><strong>Shimeng Yu / Tushar Krishna</strong></td>
            <td>DRAM可靠性与安全、<strong>NeuroSim存算基准</strong>、NoC片上网络与Chiplet UCIe互连</td>
            <td>性价比极高、规模大、对陆本尤其是英语授课强校（如南科大）十分友好；CIM/Chiplet方向产出极稳</td>
          </tr>
          <tr>
            <td><strong>UCSD / UT Austin / UMich</strong><br/><span class="small">CSE / ECE</span></td>
            <td><strong>Steven Swanson</strong> (UCSD)<br/><strong>Mattan Erez</strong> (UT Austin)<br/><strong>Reetuparna Das</strong> (UMich)</td>
            <td>UCSD专注NVMe/CXL与新型存储系统；UT Austin主攻内存可靠性；UMich强在In-SRAM/DRAM存内计算</td>
            <td>三校均位列CSRankings体系结构Top10梯队，PhD录取率显著高于四大，毕业生直通NVIDIA/Google/Micron</td>
          </tr>
        </tbody>
      </table>

      <div class="card card-accent-us" style="margin-top:1.5mm;">
        <h3>美研申博/申硕核心认知差：为什么“体系结构与系统方向”比“纯大模型应用”更好申全奖PhD？</h3>
        <p class="small">纯LLM应用/视觉方向每年全球申请人数已内卷至数百比一，而真正具备<strong>C++20系统编程、Linux内核/RDMA调试、Verilog硬件描述、或Ramulator/Gem5周期精确仿真经验</strong>的本科生极其稀缺。南科大AIM/CSE/EEE学生只要大二大三完成1–2个硬核内存系统项目，申入UIUC、Gatech、CMU、UMich等Top15全奖PhD的概率远高于纯刷算法论文路径。</p>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 10: CH03 UNIVERSITIES PART 2 - EU / KR / CN LABS ====================
    h, f = page_chrome("CHAPTER 03", "名校篇 (2/3)：欧韩中顶尖内存实验室矩阵", 10)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 03 // GLOBAL TOP 12 MEMORY SYSTEMS LABS (EU / US / KR / CN)</span>
          <h1>全球十二大 AI 内存系统顶尖实验室五维热力对比：欧洲、韩国与中国重镇</h1>
        </div>
        <div class="tag">全球实验室热力图</div>
      </div>

      <div class="chart-wrap" style="margin-bottom:1.4mm;">
        {c7}
      </div>

      <h2 class="teal" style="margin-top:1mm;">海外及国内三大核心板块（欧洲 ETH · 韩国 KAIST/SNU · 中国重镇）深度拆解</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:19%;">区域与顶尖院校</th>
            <th style="width:25%;">旗舰实验室 / 核心导师</th>
            <th style="width:30%;">独门学术与产业资源</th>
            <th style="width:26%;">就读成本、奖学金与就业出口</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="badge b-eu">EU</span> <strong>ETH Zürich<br/>苏黎世联邦理工</strong></td>
            <td><strong>SAFARI</strong> (Onur Mutlu)<br/><strong>SPCL</strong> (Torsten Hoefler)</td>
            <td>全球DRAM/HBM/PIM与硬件安全学术第一高地（Ramulator创始人）；SPCL统领超算RDMA/分布式AI通信</td>
            <td>硕士每年学费仅约<strong>1,500 CHF</strong>（全球最低顶级教育成本），PhD高薪资助；毕业直通欧陆谷歌/NVIDIA/顶尖教职</td>
          </tr>
          <tr>
            <td><span class="badge b-kr">KR</span> <strong>KAIST<br/>韩国科学技术院</strong></td>
            <td><strong>CAMELab</strong> (Myoungsoo Jung)<br/><strong>TERA Lab</strong> (Joungho Kim)</td>
            <td>CAMELab主导全球CXL/NVMe/SSD系统顶会；TERA Lab深度参与SK海力士/三星<strong>HBM4信号完整性与3D封装</strong>联合研发</td>
            <td>全英文授课 + 免学费 + 每月生活津贴 + <strong>EPSS半导体大厂定向全奖</strong>，中国时差仅1小时，高ROI首选</td>
          </tr>
          <tr>
            <td><span class="badge b-kr">KR</span> <strong>SNU 首尔大 /<br/>POSTECH / SKKU</strong></td>
            <td><strong>SNU</strong> (Jihong Kim / Jae W. Lee / Deog-Kyoon Jeong)<br/><strong>POSTECH/SKKU</strong>三星定向班</td>
            <td>覆盖SSD/CXL系统、AI加速器内存架构、以及高速DRAM PHY电路设计；与三星DS/SK海力士无缝联动</td>
            <td>SKKU与三星半导体契约班入学即锁定大厂高薪研发岗与10% OP/PS分红体系，留学与就业确定性极高</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">CN</span> <strong>清华 / 上交 /<br/>华中科大 / 南科大</strong></td>
            <td><strong>清华 MADSys</strong> (舒继武/武永卫/张悠慧)<br/><strong>上交 IPADS</strong> (陈海波)<br/><strong>华科 WNLO</strong> (冯丹)<br/><strong>南科大</strong> AIM+EEE+SME</td>
            <td>清华MADSys产出<strong>Mooncake</strong>定义全球KV分离；上交IPADS统治OSDI/SOSP；华科WNLO深耕国家大存储与非易失存算</td>
            <td>国内保研/直博直通DeepSeek/字节/华为2012/澜起/长鑫核心研发（45–70万+起步）；南科大本科大二即可提前跨院系进组积累</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 11: CH03 UNIVERSITIES PART 3 - DECISION TREE & COLD EMAIL ====================
    h, f = page_chrome("CHAPTER 03", "名校篇 (3/3)：选校决策矩阵与PI套磁实战蓝本", 11)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 03 // ADMISSION DECISION TREE &amp; COLD-EMAIL BLUEPRINT</span>
          <h1>升学决策树：四大高ROI路径横向对比与顶尖实验室套磁实战话术</h1>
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
            <td>志在顶会原研、冲刺NVIDIA/Anthropic/Micron硅谷架构师或教职</td>
            <td>GPA ≥ 3.7/4.0 + 1篇ISCA/OSDI/MLSys论文或强力海外暑研推信</td>
            <td>PhD全免学费 + 年津贴$38K–$50K（自给自足）；MS自费约$60K–$90K/年</td>
            <td>硅谷IC4–IC6骨干或研究员（总包$35万–$70万+）</td>
          </tr>
          <tr>
            <td><strong>路径B：ETH Zürich<br/>MSc / PhD</strong></td>
            <td>热爱DRAM/PIM/底层系统且追求极高教育性价比与学术纯粹度</td>
            <td>GPA ≥ 3.75/4.0 + 极其扎实的CSAPP/体系结构背景 + 开源/科研项目</td>
            <td>MSc学费仅~1,500 CHF/年；PhD年薪约5万–8万CHF（全球最高博士待遇之一）</td>
            <td>欧陆/硅谷顶尖系统架构师、SAFARI/SPCL系教职预备</td>
          </tr>
          <tr>
            <td><strong>路径C：KAIST / SNU<br/>全奖硕博 (HBM/CXL)</strong></td>
            <td>偏爱硬件/封装/CXL底层、希望低成本高确定性进入半导体核心圈</td>
            <td>GPA ≥ 3.5/4.0 + Verilog/C++/Ramulator仿真原型 + 英语套磁流畅</td>
            <td>免学费 + 奖学金/企业赞助全覆盖，几乎零家庭经济负担</td>
            <td>SK海力士/三星HBM核心岗或携芯片经验回国/赴美二次跃迁</td>
          </tr>
          <tr>
            <td><strong>路径D：国内清北上交华科保研 / 直接就业</strong></td>
            <td>看好国内AI Infra与国产算力超节点爆发、计划扎根大湾区/京沪</td>
            <td>专业前10%保研资格，或大三拥有DeepSeek/华为/澜起核心实习产出</td>
            <td>全公费/企业联培补助，大四即可拿百万级算力集群实操经验</td>
            <td>国内头部AI Infra/芯片架构Lead（75–280万RMB），PPP生活品质极高</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-bottom:2.2mm;">
        <div class="card card-accent-cn">
          <h3>给 ETH SAFARI / UIUC / KAIST 导师发套磁信的“3秒Hook法则”</h3>
          <ul class="clean small">
            <li><strong>绝不群发空洞模板：</strong>不要写“I am passionate about computer architecture and have GPA 3.8”。导师每天看50封信，只关心你<strong>读懂了他哪篇最新论文</strong>以及<strong>你已经亲手跑通了什么代码</strong>。</li>
            <li><strong>附件只放两样东西：</strong>① 一页极简英文学术CV（突出GitHub链接、课程项目性能数据）；② 一份针对该组工具的<strong>1页技术Mini-Proposal或复现报告</strong>（如“我用Ramulator 2.0复现了贵组论文的HBM3E功耗曲线，并发现CXL混合场景下存在X%尾部延迟波动”）。</li>
            <li><strong>把握黄金时间窗口：</strong>海外暑研套磁最佳时间是大三上11月–次年1月；直接申PhD则在大三下5月–9月。</li>
          </ul>
        </div>
        <div class="card card-accent-navy">
          <h3>高质量英文套磁信标准结构模板（可直接使用）</h3>
          <div style="background:#FFFFFF;border:1px solid #CBD5E1;border-radius:3px;padding:2mm 2.5mm;font-family:'Noto Sans Mono CJK SC','Consolas',monospace;font-size:6.8pt;line-height:1.38;color:#0F172A;">
            <strong>Subject:</strong> Summer Research / PhD Inquiry: Extending [Lab Tool, e.g., Ramulator 2 / CXLMemSim] for KV-Cache Tiering (SUSTech Undergrad)<br/><br/>
            Dear Prof. [Last Name],<br/>
            I am a junior in Automation (AIM) at SUSTech (English-medium curriculum, GPA X.XX/4.0). Inspired by your [ISCA'25/FAST'25] paper "[Paper Title]", I recently reproduced [Specific Mechanism] using [Ramulator 2 / LMCache] and observed [1 concrete quantitative finding, e.g., 23% latency drop under skewed KV reuse].<br/><br/>
            My GitHub repo ([link]) implements [brief artifact]. I would be honored to contribute to your group's ongoing work on [Topic] as a remote/on-site intern or PhD applicant. Attached are my CV and a 1-page technical note.<br/><br/>
            Best regards, [Your Name]
          </div>
        </div>
      </div>

      <div class="card card-dark">
        <h3 style="color:#38BDF8;margin-top:0;">套磁底层心法：把“乞求机会”变成“带着半成品去协作”</h3>
        <p class="small" style="margin:0;">顶尖导师最缺的不是会考高分的做题家，而是<strong>能独立搭建C++/Python/Verilog实验环境、看懂报错日志、每周稳定推进实验的“即战力工程研究员”</strong>。提前两周把目标课题组GitHub仓库Clone下来跑通Baseline并记录问题，你的回复率将从5%暴涨至40%以上。</p>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 12: CH04 SELF-STUDY PART 1 - COURSES, BOOKS, PAPERS ====================
    h, f = page_chrome("CHAPTER 04", "自学资源篇 (1/3)：全局公开课、圣经书籍与顶会论文精读地图", 12)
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

      <p>AI内存系统是少数<strong>完全可以通过高质量公开课 + 开源代码库实现跨校弯道超车</strong>的领域。以下清单经过严格去水筛选，剔除过时教材与营销号课程，全部直指计算机体系结构、DRAM/HBM物理、GPU访存优化与分布式KV存储第一性原理。</p>

      <h2 class="blue">1. 全球顶级视频公开课（YouTube / B站 / 开源讲义）分级路线</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:14%;">学习阶段</th>
            <th style="width:31%;">精选神课与平台</th>
            <th style="width:30%;">核心解决的认知盲区</th>
            <th style="width:25%;">配套Lab与打卡标准</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>L0 系统筑基</strong><br/><span class="small">4–6周</span></td>
            <td>• <strong>CMU 15-213 (CSAPP)</strong> / B站九曲阑干<br/>• <strong>南京大学 蒋炎岩《操作系统》</strong> (B站)<br/>• <strong>MIT Missing Semester</strong></td>
            <td>彻底理解虚拟内存页表、CPU Cache行对齐、TLB、并发锁与Linux系统调用底层开销</td>
            <td>手写完成CSAPP CacheLab、MallocLab与OS并发实验，告别黑盒编程</td>
          </tr>
          <tr>
            <td><strong>L1 内存体系圣经</strong><br/><span class="small">6–8周</span></td>
            <td>• <strong>ETH Zürich — Onur Mutlu《Computer Architecture》</strong> (YouTube全套)<br/>• <strong>Onur Mutlu《Processing-in-Memory》专题讲座</strong></td>
            <td><strong>全球内存系统第一神课！</strong>深入DRAM Bank/Subarray物理结构、刷新开销、HBM、RowHammer、CXL与PIM</td>
            <td>配合讲义精读DRAM控制器调度策略，安装并跑通 <strong>Ramulator 2.0</strong></td>
          </tr>
          <tr>
            <td><strong>L2 并行与GPU算子</strong><br/><span class="small">6–8周</span></td>
            <td>• <strong>Stanford CS149</strong> (Parallel Computing)<br/>• <strong>GPU Mode</strong> (YouTube/B站搬运社区)<br/>• <strong>CMU 10-414</strong> (陈天奇 DL Systems)</td>
            <td>掌握Roofline性能模型、GPU Shared Memory Bank Conflict、Warp调度、算子融合与自动微分内存管理</td>
            <td>1周通关 <strong>GPU-Puzzles</strong>，使用Triton手写FlashAttention与Tiling GEMM</td>
          </tr>
          <tr>
            <td><strong>L3 大模型Infra</strong><br/><span class="small">持续精进</span></td>
            <td>• <strong>Stanford CS336</strong> (LM from Scratch)<br/>• <strong>Harvard CS249r / mlsysbook.ai</strong><br/>• <strong>MIT 6.5930</strong> (AI硬件架构)</td>
            <td>打通大模型训练/推理全栈显存估算（激活值/优化器/KV Cache）、3D并行通信与硬件PPA权衡</td>
            <td>独立测算70B/DeepSeek模型的KV显存爆炸点并完成vLLM吞吐剖析</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-top:1.8mm;">
        <div class="card card-accent-cn">
          <h3>2. 案头常备四大权威专业书籍</h3>
          <ul class="clean small">
            <li><strong>《Memory Systems: Cache, DRAM, Disk》</strong>（Bruce Jacob等）：内存系统底层终极百科全书，讲透Cache、DRAM时序协议与内存控制器微架构。</li>
            <li><strong>《Computer Architecture: A Quantitative Approach (第6版)》</strong>（Hennessy &amp; Patterson）：必读第2章Memory Hierarchy与第7章领域专用架构。</li>
            <li><strong>《Programming Massively Parallel Processors (PMPP, 第4版)》</strong>（Kirk &amp; Hwu）：GPU并行编程与全局/共享内存合并访存圣经。</li>
            <li><strong>《Systems Performance (第2版)》</strong>（Brendan Gregg）&amp; <strong>《OSTEP》</strong>：建立Linux页面缓存、NVMe I/O栈与火焰图性能剖析硬功。</li>
          </ul>
        </div>
        <div class="card card-accent-kr">
          <h3>3. 顶会雷达与10篇必读里程碑论文</h3>
          <ul class="clean small">
            <li><strong>核心顶会追踪：</strong>体系结构（ISCA, MICRO, HPCA, ASPLOS）；系统存储（OSDI, SOSP, FAST, NSDI）；ML系统（MLSys, SC）；电路（ISSCC）。</li>
            <li><strong>综述与硬件基石：</strong><em>AI and Memory Wall</em> (Gholami, IEEE Micro)、<em>A Modern Primer on Processing-in-Memory</em> (Mutlu)、<em>Pond: CXL Memory Pooling</em> (ASPLOS'23)。</li>
            <li><strong>推理内存与存储神作：</strong><em>FlashAttention 1/2/3</em>、<em>PagedAttention (vLLM, SOSP'23)</em>、<em>SGLang RadixAttention</em>、<em>Mooncake (FAST'25 Best Paper)</em>、<em>DeepSeek-V3 (MLA) &amp; 3FS Report</em>、<em>LMCache</em>。</li>
          </ul>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 13: CH04 SELF-STUDY PART 2 - OPEN SOURCE TOOLING TREE ====================
    h, f = page_chrome("CHAPTER 04", "自学资源篇 (2/3)：开源代码库、仿真器与四层实操靶场", 13)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 04 // OPEN-SOURCE REPOSITORIES, SIMULATORS &amp; HANDS-ON LABS</span>
          <h1>硬核自学圣经（下）：开源工具树与“从笔记本到集群”的分级实操靶场</h1>
        </div>
        <div class="tag">开源代码靶场</div>
      </div>

      <p>学习AI内存系统最大的陷阱是“只看PPT不写代码”。下表梳理了2026年工业界与学术界通用的四大开源工具层级——无论你手头只有一台轻薄笔记本，还是有一张RTX 4090，都能立刻启动高含金量工程训练。</p>

      <div class="chart-wrap">
        {c8}
      </div>

      <h2 class="blue">精选高ROI GitHub开源仓库实操指南（按硬件门槛分级）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:24%;">GitHub 仓库 / 工具链</th>
            <th style="width:14%;">算力门槛</th>
            <th style="width:32%;">源码精读与实操核心任务</th>
            <th style="width:30%;">简历级可交付产出 (Artifact)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="mono">CMU-SAFARI/ramulator2</span><br/><span class="mono">CXLMemSim</span></td>
            <td><strong>零GPU</strong><br/><span class="small">纯CPU笔记本</span></td>
            <td>读懂DRAM Bank状态机与YAML配置；在CXLMemSim中注入不同CXL 3.1延迟惩罚，观察真实应用性能退化</td>
            <td>HBM3E vs DDR5 vs CXL 3.1 混合内存KV淘汰策略对比仿真报告与开源分支</td>
          </tr>
          <tr>
            <td><span class="mono">srush/GPU-Puzzles</span><br/><span class="mono">triton-lang/triton</span></td>
            <td><strong>单卡/Colab</strong><br/><span class="small">入门GPU即可</span></td>
            <td>完成全部GPU线程网格谜题；用Triton重写在线Softmax与分块Attention，用<strong>Nsight Compute</strong>采集Roofline</td>
            <td>附带Nsight带宽利用率截图的自定义FP8/INT4反量化融合算子仓库</td>
          </tr>
          <tr>
            <td><span class="mono">vllm-project/vllm</span><br/><span class="mono">sgl-project/sglang</span></td>
            <td><strong>单卡RTX 4090</strong><br/><span class="small">或学校服务器</span></td>
            <td>逐行拆解 <span class="mono">BlockManager</span> (PagedAttention) 与 <span class="mono">RadixCache</span> 前缀树源码，观测高并发下KV块碎片与抢占</td>
            <td>向vLLM/SGLang社区提交1个实质性Bug Fix、文档改进或Profiler工具PR</td>
          </tr>
          <tr>
            <td><span class="mono">LMCache/LMCache</span><br/><span class="mono">kvcache-ai/Mooncake</span><br/><span class="mono">ai-dynamo/dynamo</span></td>
            <td><strong>双卡/多机</strong><br/><span class="small">含模拟环境</span></td>
            <td>本地搭建vLLM+LMCache分级卸载（GPU→CPU RAM→NVMe）；阅读Mooncake Transfer Engine与NIXL跨节点传输接口</td>
            <td>长对话/代码库场景下不同KV卸载层的TTFT与P99延迟压测Benchmark曲线</td>
          </tr>
          <tr>
            <td><span class="mono">deepseek-ai/3FS</span><br/><span class="mono">axboe/liburing</span></td>
            <td><strong>Linux环境</strong><br/><span class="small">NVMe SSD</span></td>
            <td>学习 <span class="mono">io_uring</span> 异步环形缓冲区编程模型，对比传统POSIX read/FUSE与USRBIO用户态旁路IOPS天花板</td>
            <td>基于C++20/io_uring的高并发KV块异步读写微基准测试工具</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 14: CH04 SUSTECH AIM ROADMAP & 30-MONTH GANTT ====================
    h, f = page_chrome("CHAPTER 04", "自学篇 (3/3)：南科大AIM破局路径与甘特图", 14)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 04 // SUSTECH AIM ASYMMETRIC LEVERAGE &amp; 30-MONTH GANTT</span>
          <h1>南科大自动化（AIM）学子切入AI内存系统的四大独家杠杆与30个月作战图</h1>
        </div>
        <div class="tag">南科大实战路线</div>
      </div>

      <p>南方科技大学自动化与智能制造学院（AIM）具备<strong>“控制论 + 嵌入式/硬件 + 软硬件协同”</strong>的交叉基因，配合全校灵活的跨院系选课制与全英文教材环境，大二起步切入AI内存系统不仅不晚，反而拥有极强的复合差异化优势。</p>

      <div class="chart-wrap">
        {c9}
      </div>

      <div class="grid-2" style="margin-top:1.5mm;">
        <div class="card card-accent-us">
          <h3>杠杆 1：锻造“AIM + CSE + EEE”铁三角交叉成绩单</h3>
          <p class="small">保留AIM控制理论与嵌入式工程功底的同时，大二大三主动跨修<strong>计算机系(CSE)</strong>的《计算机组成原理》《操作系统》《分布式系统》，以及<strong>电子系(EEE)/深港微电子学院(SME)</strong>的《数字集成电路设计》《VLSI系统》。用跨界硬课证明你既懂芯片时序又懂系统软件。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>杠杆 2：提前18个月进驻校内存储与AI Infra实验室</h3>
          <p class="small">依托南科大导师制，大二春即可主动联系AIM、CSE、EEE或SME从事<strong>体系结构、存算电路、FPGA加速或大模型推理系统</strong>的教授。拒绝打杂，认领“Ramulator建模”或“vLLM/LMCache评测”等独立可交付模块，大三前攒出首批科研署名。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>杠杆 3：收割深圳“15公里半导体与AI Infra产业走廊”</h3>
          <p class="small">南科大周边集聚了<strong>华为2012实验室、鹏城实验室、腾讯AI Infra、以及国内CXL/存算芯片头部研发分部</strong>。大三学期中或暑期即可争取真实产线级Benchmark或硬件验证实习，用工程实战拉开与纯刷题同龄人的代差。</p>
        </div>
        <div class="card card-accent-eu">
          <h3>杠杆 4：执行“周五微交付协议”对抗长周期焦虑</h3>
          <p class="small">内存系统仿真与系统调优反馈周期长。把自动化<strong>PID闭环控制与卡尔曼滤波</strong>思维用于自我管理：每周五晚强制交付1个可验证微成果（Profiler截图、PR、仿真波形或2000字论文笔记），屏蔽社交媒体FOMO噪声，30个月累计120+硬核积木。</p>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 15: CH05 4 GOLDEN PROJECTS & ANTI-PATTERNS ====================
    h, f = page_chrome("CHAPTER 05", "实战篇 (1/2)：四大黄金实操项目Blueprint与新手避坑指南", 15)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 05 // PORTFOLIO BLUEPRINTS &amp; ANTI-PATTERNS</span>
          <h1>四大高含金量实战项目蓝本（从零GPU到分布式KV栈）与避坑指南</h1>
        </div>
        <div class="tag">实战项目蓝图</div>
      </div>

      <h2 class="blue">直接写入简历与套磁信的四大工程项目Blueprint</h2>
      <div class="grid-2" style="margin-bottom:2mm;">
        <div class="card card-accent-us">
          <h3>项目一（零GPU）：HBM4与CXL 3.1分层KV仿真器</h3>
          <p class="small"><strong>工具链：</strong><span class="mono">Ramulator 2.0 + CXLMemSim + Python分析</span><br/>
          <strong>实操步骤：</strong>提取真实大模型Decode阶段的访存Trace（或合成注意力访问模式），在Ramulator2中对比DDR5、HBM3E与模拟HBM4的Bank冲突与能耗，再用CXLMemSim建模“热KV驻留HBM、温KV放CXL池”的P99尾延迟变化。<br/>
          <strong>简历产出：</strong>量化给出不同CXL池化延迟（170ns vs 300ns）下的吞吐拐点曲线。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>项目二（单卡）：Roofline驱动Triton KV算子优化</h3>
          <p class="small"><strong>工具链：</strong><span class="mono">PyTorch + Triton + Nsight Compute (ncu)</span><br/>
          <strong>实操步骤：</strong>针对Decode阶段极低算存比痛点，用Triton手写支持INT4/FP8分组量化的Paged KV读取与Attention融合Kernel；使用<span class="mono">ncu</span>剖析HBM带宽利用率（DRAM Throughput %）与L2 Cache命中率，对比原生PyTorch加速比。<br/>
          <strong>简历产出：</strong>实测单卡显存带宽利用率提升至硬件峰值的80%+，生成速度提升1.8–2.5×。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>项目三（高薪Infra杀手锏）：vLLM + LMCache多级KV卸载压测</h3>
          <p class="small"><strong>工具链：</strong><span class="mono">vLLM + LMCache + Redis / 本地NVMe</span><br/>
          <strong>实操步骤：</strong>构建多轮长上下文代码助手与RAG负载测试集（如LoCoMo/ShareGPT长对话），对比关闭缓存、纯GPU Prefix Cache、以及开启LMCache卸载到CPU DRAM/NVMe时的TTFT与吞吐量差异，深入源码排查Serialization开销。<br/>
          <strong>简历产出：</strong>输出完整技术Blog与压测脚本，并向LMCache/vLLM提交性能优化PR。</p>
        </div>
        <div class="card card-accent-eu">
          <h3>项目四（系统底层护城河）：io_uring零拷贝KV持久化引擎原型</h3>
          <p class="small"><strong>工具链：</strong><span class="mono">C++20 + Linux liburing + O_DIRECT NVMe</span><br/>
          <strong>实操步骤：</strong>复刻DeepSeek 3FS“旁路传统阻塞I/O”的核心思想，用C++20基于<span class="mono">io_uring</span> SQPOLL模式实现固定大小KV Block（如64KB/1MB）的异步批量落盘与预取引擎，对比传统POSIX多线程read/write在队列深度64下的IOPS与CPU占用率。<br/>
          <strong>简历产出：</strong>实证展现10×级系统调用开销降幅，直接命中大厂存储Infra一面核心考题。</p>
        </div>
      </div>

      <h2 style="margin-top:1.5mm;">新手进入AI内存系统领域最易踩中的四大低ROI陷阱</h2>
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
            <td><strong>只做LangChain/RAG应用拼接</strong></td>
            <td>纯API调用毫无内存系统壁垒，半年内即被底座模型与框架更新淘汰</td>
            <td>深入到底层<strong>LMCache、Mooncake、PagedAttention</strong>源码与KV数据流调度中去</td>
          </tr>
          <tr>
            <td><strong>死啃模拟电路却无流片渠道</strong></td>
            <td>本科生缺乏先进PDK与流片预算，纯晶体管级调参周期过长难出成果</td>
            <td>优先主攻<strong>数字系统RTL/Chisel、周期仿真(Ramulator2)或软件定义内存栈</strong></td>
          </tr>
          <tr>
            <td><strong>只看论文不做Profiling实测</strong></td>
            <td>面试时被问“如何用ncu/perf定位带宽瓶颈”立刻露馅，缺乏真实工程体感</td>
            <td>每读完一篇顶会论文，必用<strong>Nsight Compute / perf / Ramulator</strong>跑一次对照实验</td>
          </tr>
          <tr>
            <td><strong>忽视C++20、OS与计组底盘</strong></td>
            <td>直接跳入大模型框架导致只懂Python脚本，遇到底层内存泄露或死锁束手无策</td>
            <td>老老实实刷完<strong>CSAPP + 操作系统 + PMPP</strong>，确保C++/指针/虚存/异步I/O零死角</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 16: CH05 FUTURE SHIFTS & CLOSING MANIFESTO ====================
    h, f = page_chrome("CHAPTER 05", "展望篇 (2/2)：2026–2035 五大范式转移、风险对冲与战略结语", 16)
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

      <h2 class="blue">2026–2035 AI内存系统五大不可逆结构性演进</h2>
      <div class="grid-2" style="margin-bottom:2mm;">
        <div class="card card-accent-us">
          <h3>演进 1：逻辑与存储消融（Custom Base Die常态化）</h3>
          <p class="small">以HBM4 4nm逻辑底片为起点，未来计算路由、ECC与部分Attention算子将直接下沉至HBM底部或3D堆叠层间，传统“计算芯片+纯被动DRAM”架构逐步退场。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>演进 2：机架级池化取代单机箱边界（CXL 3.2/4.0 + CPO）</h3>
          <p class="small">随着CXL 3.2/4.0与共封装光学（CPO）成熟，数据中心不再按单台服务器分配内存，而是演化为统一的“算力池 + 全局共享内存池 + 3FS全闪存储池”。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>演进 3：KV Cache成为跨集群流通的“一等公民”</h3>
          <p class="small">围绕Dynamo-NIXL、Mooncake与LMCache，推理集群将默认实现Prefill/Decode分离与跨会话KV前缀全局复用，Token边际推理成本再降一个数量级。</p>
        </div>
        <div class="card card-accent-eu">
          <h3>演进 4：端侧SOCAMM2与近存计算(PIM)普及</h3>
          <p class="small">在AI PC、具身机器人与车载终端，高能效LPDDR5X/SOCAMM2与低功耗近存/存内计算将支撑离线百亿参数模型实时低延迟运行。</p>
        </div>
      </div>

      <div class="card card-accent-navy" style="margin-bottom:2mm;">
        <h3>演进 5：内存感知编译器与测试时神经记忆（Titans / TTT）协同演进</h3>
        <p class="small">以MLIR/Triton为代表的内存感知编译器将与Google Titans式“测试时参数记忆更新”融合，在硬件层次自动调度动态稀疏权重与长程情景缓存，打破静态模型与外挂RAG的界限。</p>
      </div>

      <h2 style="margin-top:1.2mm;">职业与学术风险雷达：如何确保自己立于不败之地？</h2>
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
            <td><strong>算法压缩大幅削减KV体积</strong><br/><span class="small">(如MLA/稀疏注意力/线性模型)</span></td>
            <td>单请求KV减少，但多Agent并发、2M+超长视频/代码记忆会迅速填满释放的容量</td>
            <td>不押注单一KV格式，深耕通用的<strong>跨层级数据搬运(NIXL/RDMA)与Memory Compiler</strong>能力</td>
          </tr>
          <tr>
            <td><strong>先进制程与HBM4地缘封锁</strong></td>
            <td>国内短期难以直接量产最顶尖制程HBM4，供应链存在区域割裂</td>
            <td>同时掌握<strong>国际开源软件栈(vLLM/CXL/Ramulator)</strong>与<strong>国内超节点/存储芯片生态</strong>，实现双轨通用</td>
          </tr>
          <tr>
            <td><strong>硬件标准快速迭代</strong><br/><span class="small">(PCIe 6/7, CXL 3/4, UALink)</span></td>
            <td>协议细节每2年更新，死记硬背单一芯片规格书极易迅速过时</td>
            <td>锚定<strong>第一性原理（局部性、一致性协议、零拷贝I/O、Roofline模型）</strong>，以不变应万变</td>
          </tr>
        </tbody>
      </table>

      <div class="card card-accent-navy" style="margin-bottom:2.4mm;">
        <h3>本周即可启动的三步行动清单（ACTIONABLE CHECKLIST）</h3>
        <ul class="clean small">
          <li><strong>第1天（本周内）：</strong>收藏 ETH Zürich Onur Mutlu《Computer Architecture》课程主页与 <span class="mono">mlsysbook.ai</span>，在Linux或WSL2上克隆并编译运行 <span class="mono">CMU-SAFARI/ramulator2</span>。</li>
          <li><strong>第1个月：</strong>通关 <span class="mono">srush/GPU-Puzzles</span>，精读 <em>AI and Memory Wall</em> 与 <em>Mooncake (FAST'25)</em> 论文，梳理出一份带算存比推导的个人技术笔记。</li>
          <li><strong>第1个学期：</strong>完成一门CSE/EEE硬核交叉课程，选定上述“四大黄金项目”之一跑出Benchmark曲线，开始联系校内或海外/韩国靶向实验室导师。</li>
        </ul>
      </div>

      <div class="card-dark" style="padding:3.4mm 4.6mm;border-left:5px solid #D95D24;">
        <div style="font-size:9.6pt;font-weight:700;color:#FDBA74;margin-bottom:1.2mm;">战略结语 // THE MEMORY-CENTRIC SYSTEMS MANIFESTO</div>
        <p style="margin:0;font-size:8.4pt;line-height:1.5;color:#E2E8F0;">
          算力决定了AI爆发的上限，而<strong>内存系统决定了AI智能的成本底线、长程记忆深度与物理落地边界</strong>。当喧嚣的应用泡沫退去，真正穿越周期的永远是那些理解<strong>HBM与CXL物理总线、驾驭RDMA与用户态存储旁路、重构分布式KV内存操作系统</strong>的硬核系统工程师。愿这份融合产业全景、薪酬实证、全球名校坐标与开源自学路径的战略白皮书，成为你撬动2026–2035黄金十年的第一块坚固基石！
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
<title>AI内存系统领域产业、薪资、名校与自学全景白皮书（2026–2035）</title>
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
    parser = argparse.ArgumentParser(description="Compile 16-page AI Memory Systems Whitepaper PDF.")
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

    chrome_prof = SCRATCH_DIR / "_chrome_profile_ai_memory"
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
