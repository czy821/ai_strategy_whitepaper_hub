# -*- coding: utf-8 -*-
"""
Build script for the 16-page Focused Whitepaper PDF:
存算一体与AI记忆架构：高附加值产业格局、全栈技术演进与南科大自动化实战战略白皮书（2026–2035）
Uses headless Chrome/Edge (--print-to-pdf + --dump-dom overflow audit) and PyMuPDF for PNG QA.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import cim_memory_charts as mcharts
from styles import CSS

SCRATCH_DIR = Path(__file__).resolve().parent
ROOT_DIR = SCRATCH_DIR.parent
PREVIEW_DIR = ROOT_DIR / "preview_pages"
OUT_HTML = SCRATCH_DIR / "report_cim_memory.html"
DEFAULT_OUT_PDF = ROOT_DIR / "存算一体与AI记忆架构高附加值产业战略白皮书_2026.pdf"
OUT_PDF = Path(os.environ.get("CIM_MEMORY_OUT_PDF") or DEFAULT_OUT_PDF)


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
      <div class="ph-right">存算一体与AI记忆架构高附加值产业战略白皮书（2026–2035）</div>
    </div>
    """
    footer = f"""
    <div class="page-footer">
      <div>CIM &amp; AI MEMORY ARCHITECTURE EDITION · 2026.11 · US / CHINA / SOUTH KOREA · SUSTECH AIM</div>
      <div class="pf-num">P.{page_num:02d} / {total_pages:02d}</div>
    </div>
    """
    return header, footer


def build_html() -> str:
    c1 = mcharts.svg_memory_wall_architecture()
    c2 = mcharts.svg_cim_sector_matrix()
    c3 = mcharts.svg_hbm_duopoly_and_stack()
    c4 = mcharts.svg_cim_tech_radar()
    c5 = mcharts.svg_kv_cache_disaggregation()
    c6 = mcharts.svg_agent_memory_cognitive()
    c7 = mcharts.svg_cim_salary_comparison()
    c8 = mcharts.svg_cim_lab_heatmap()
    c9 = mcharts.svg_cim_roadmap_gantt()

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
          <span>STRATEGIC WHITEPAPER // COMPUTE-IN-MEMORY &amp; AI MEMORY</span>
          <span class="cover-pill">2026.11 BASELINE · 2035 HORIZON</span>
        </div>

        <div class="cover-hero">
          <div class="cover-eyebrow">BREAKING THE VON NEUMANN MEMORY WALL · HIGH-VALUE INDUSTRY &amp; ENGINEERING ROADMAP</div>
          <h1 class="cover-title">存算一体与AI记忆架构<br>高附加值产业战略白皮书</h1>
          <div class="cover-subtitle">
            从 HBM4 定制逻辑底片、数字/非易失存算芯片、CXL 3.1/Mooncake/3FS 池化系统，到 Agent 认知记忆与南科大自动化实战路径（2026–2035）
          </div>

          <div class="cover-pillars">
            <div class="cover-pillar">
              <div class="cp-tag">PILLAR 01 // 底层硬件破壁</div>
              <div class="cp-title">HBM4 Base Die 与 CIM 芯片</div>
              <div class="cp-desc">韩国83% HBM寡头垄断与$31.5/GB溢价；数字SRAM-CIM、3D-DRAM、ReRAM/MRAM原位计算降耗70–80%。</div>
            </div>
            <div class="cover-pillar">
              <div class="cp-tag">PILLAR 02 // 系统与池化</div>
              <div class="cp-title">CXL 3.1 × Mooncake × 3FS</div>
              <div class="cp-desc">Prefill/Decode分离式调度、170–300ns跨机架DRAM池化与USRBIO高速NVMe冷热KV分层卸载。</div>
            </div>
            <div class="cover-pillar">
              <div class="cp-tag">PILLAR 03 // 认知记忆跃迁</div>
              <div class="cp-title">Titans × Graphiti × 人才跃迁</div>
              <div class="cp-desc">从朴素RAG迈向“工作/情景/语义/测试时神经记忆”；中美韩高薪赛道拆解与南科大AIM 30个月作战图。</div>
            </div>
          </div>
        </div>

        <div>
          <div class="cover-stats">
            <div class="cs-item">
              <div class="cs-num">06</div>
              <div class="cs-lbl">高壁垒高毛利细分赛道</div>
            </div>
            <div class="cs-item">
              <div class="cs-num">09</div>
              <div class="cs-lbl">全栈纯矢量工程架构图</div>
            </div>
            <div class="cs-item">
              <div class="cs-num">2–16×</div>
              <div class="cs-lbl">PIM/CIM访存吞吐跃迁</div>
            </div>
            <div class="cs-item">
              <div class="cs-num">2035</div>
              <div class="cs-lbl">十年产业演进与职业视窗</div>
            </div>
          </div>

          <div class="cover-footer">
            <div>TARGET AUDIENCE: 南方科技大学 自动化与智能制造学院 (AIM) · 芯片/系统/AI记忆架构研究者</div>
            <div>EDITION 2026.11 · CALIBRATED ZERO-OVERFLOW A4</div>
          </div>
        </div>
      </div>
    </section>
    """)

    # ==================== PAGE 2: EXECUTIVE OVERVIEW & TOC ====================
    h, f = page_chrome("OVERVIEW", "执行摘要、第一性原理与全书导航", 2)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="page-body">
        <div class="sec-title"><span class="sec-num">00</span>执行摘要：当“算力过剩”遇上“记忆饥渴”</div>

        <div class="thesis-box">
          <strong>核心战略判断：</strong>2026年AI产业的第一性矛盾已从“晶体管FLOPS算力不足”彻底转向<strong>“冯·诺依曼存储墙（Memory Wall）与长程记忆缺失”</strong>。大模型慢思考（Test-Time Scaling）与多智能体并发使Decode推理阶段超过70%的时间耗费在内存搬运，系统总能耗的90%以上消耗于数据移动而非计算本身。唯有打通<strong>“底层存算一体硬件（CIM/HBM4）→ 机架级池化系统（CXL 3.1/Mooncake/3FS）→ 认知记忆引擎（Titans/Graphiti）”</strong>的跨层技术栈，才能切入毛利率最高、护城河最深的高附加值产业。
        </div>

        <div class="kpi-row">
          <div class="kpi-box">
            <div class="kpi-val text-kr">83%</div>
            <div class="kpi-lbl">韩系HBM全球营收份额</div>
            <div class="kpi-sub">SK海力士50% + 三星33%</div>
          </div>
          <div class="kpi-box">
            <div class="kpi-val text-us">$44.6B</div>
            <div class="kpi-lbl">2035新型存储与CIM市场</div>
            <div class="kpi-sub">CAGR 19.7% · 硬件CIM达38%</div>
          </div>
          <div class="kpi-box">
            <div class="kpi-val text-cn">70–80%</div>
            <div class="kpi-lbl">PIM/CIM系统级降耗幅度</div>
            <div class="kpi-sub">原位计算消除权重搬运</div>
          </div>
          <div class="kpi-box">
            <div class="kpi-val">3–5×</div>
            <div class="kpi-lbl">认知记忆Agent溢价倍数</div>
            <div class="kpi-sub">从无状态Chatbot到长程状态机</div>
          </div>
        </div>

        <div class="grid-2" style="margin-bottom:3mm;">
          <div class="card card-accent-us">
            <h4>为什么普通算法岗内卷，而“存算+记忆”极度稀缺？</h4>
            <p class="small">纯软件调包与浅层RAG已沦为红海；真正卡住中美韩巨头咽喉的是<strong>“懂器件物理与电路（Verilog/SRAM/3D-DRAM）、通系统与通信（CXL/RDMA/vLLM KV调度）、能驾驭认知记忆数学模型（Titans/时序图谱）”</strong>的复合型工程人才，全球供需比长期低于 0.15。</p>
          </div>
          <div class="card card-accent-cn">
            <h4>国产算力突围与个体高杠杆窗口</h4>
            <p class="small">在先进制程与HBM受限背景下，中国产业界以<strong>系统软件破存储墙（DeepSeek 3FS / Mooncake）</strong>和<strong>非HBM路线存算一体（后摩智能M50、亿铸科技3D-DRAM、知存科技Flash-CIM）</strong>双线突围，开出2–3×海外挖角乘数，为南科大AIM学子提供罕见红利。</p>
          </div>
        </div>

        <div class="sec-title"><span class="sec-num">TOC</span>全书六章战略导航（16页精准地图）</div>
        <div class="card" style="padding:2mm 4mm;">
          <div class="toc-item">
            <div class="toc-num">CH.01</div>
            <div><div class="toc-title">存储墙危机与六大高附加值产业全景</div><div class="toc-sub">四级存储剪刀差总架构 · 2026–2035六大高壁垒赛道商业拐点、护城河与TAM矩阵</div></div>
            <div class="toc-pg">P.03 – P.04</div>
          </div>
          <div class="toc-item">
            <div class="toc-num">CH.02</div>
            <div><div class="toc-title">底层硬件破壁：HBM4定制底片与四大CIM芯片路线</div><div class="toc-sub">SK海力士/三星/美光寡头博弈 · Digital SRAM / 3D-DRAM / ReRAM / MRAM 对比与标杆企业</div></div>
            <div class="toc-pg">P.05 – P.06</div>
          </div>
          <div class="toc-item">
            <div class="toc-num">CH.03</div>
            <div><div class="toc-title">系统池化与认知跃迁：CXL 3.1/Mooncake/3FS 与 Agent 记忆</div><div class="toc-sub">Prefill/Decode分离KV缓存全链路 · Mem0 / Letta / Zep Graphiti / Google Titans 架构解析</div></div>
            <div class="toc-pg">P.07 – P.08</div>
          </div>
          <div class="toc-item">
            <div class="toc-num">CH.04</div>
            <div><div class="toc-title">全球人才薪酬三层穿透与十大顶尖实验室选校</div><div class="toc-sub">中美韩三大赛道薪资基准 · 股权/分红池/PPP校准 · Stanford/MIT/Berkeley/KAIST/SNU热力图</div></div>
            <div class="toc-pg">P.09 – P.10</div>
          </div>
          <div class="toc-item">
            <div class="toc-num">CH.05</div>
            <div><div class="toc-title">存算全栈能力树与南科大自动化(AIM) 30个月作战路线图</div><div class="toc-sub">四层硬核技能栈 · AIM跨修EEE/CSE与大湾区硬科技杠杆 · 大二至大四学期级里程碑甘特图</div></div>
            <div class="toc-pg">P.11 – P.13</div>
          </div>
          <div class="toc-item" style="border-bottom:none;">
            <div class="toc-num">CH.06</div>
            <div><div class="toc-title">长期主义控制论、2035五大颠覆趋势与行动纲领</div><div class="toc-sub">PID+Kalman抗噪内驱系统 · 逻辑与存储边界消融 · 六大赛道入局清单与风险对冲</div></div>
            <div class="toc-pg">P.14 – P.16</div>
          </div>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 3: CH01 MEMORY WALL & 4-TIER ARCHITECTURE ====================
    h, f = page_chrome("CHAPTER 01", "后摩尔“存储墙”危机与四级存储剪刀差总架构", 3)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="page-body">
        <div class="sec-title"><span class="sec-num">01.1</span>第一性原理：四级存储剪刀差与原位计算（CIM）破壁逻辑</div>
        <p style="margin:0 0 2.5mm 0;">在AI工作负载中，计算单元的算力增速（每两年约3.1×）远超DRAM内存带宽增速（每两年约1.4×），形成持续扩大的“存储墙剪刀差”。当Context Window迈向百万Token且多智能体并发成为常态，系统性能不再受限于ALU数量，而是受限于<strong>数据跨越封装边界的物理距离与功耗</strong>。</p>

        <div class="chart-wrap">
          {c1}
        </div>

        <table class="compact" style="margin-top:2.5mm;">
          <thead>
            <tr>
              <th style="width:17%;">存储层级</th>
              <th style="width:15%;">带宽 / 延迟</th>
              <th style="width:14%;">单卡/节点容量</th>
              <th style="width:27%;">核心物理瓶颈与破局技术</th>
              <th style="width:27%;">AI记忆与计算职责</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>L0 片上SRAM / 数字CIM</strong></td>
              <td class="mono">20–80 TB/s<br>&lt; 1 ns</td>
              <td class="mono">~100 MB – 1 GB</td>
              <td>单元面积大(6T/8T)；通过<strong>SRAM-CIM宏</strong>在存储阵列内直接完成MAC乘加</td>
              <td>算子融合、FlashAttention分块、端侧大模型极速低功耗推理</td>
            </tr>
            <tr>
              <td><strong>L1 HBM4 / 3D-DRAM</strong></td>
              <td class="mono">8–16 TB/s<br>~40–60 ns</td>
              <td class="mono">192–288 GB/卡</td>
              <td>TSV微凸块与热密度受限；转向<strong>4nm定制Base Die</strong>与混合键合(Hybrid Bonding)</td>
              <td>模型权重常驻、活跃Decode热KV Cache、HBM-PIM近存计算</td>
            </tr>
            <tr>
              <td><strong>L2 CXL 3.1 内存池</strong></td>
              <td class="mono">0.4–1.2 TB/s<br>170–300 ns</td>
              <td class="mono">2–16 TB/节点</td>
              <td>PCIe 6.0通道与Switch跳数延迟；借助<strong>MHD多头设备</strong>实现跨主机零拷贝共享</td>
              <td>多轮对话温KV Cache池化、Mooncake全局前缀去重与共享</td>
            </tr>
            <tr>
              <td><strong>L3 NVMe / 3FS集群</strong></td>
              <td class="mono">0.1–0.4 TB/s<br>10–80 μs</td>
              <td class="mono">PB级持久化</td>
              <td>内核FUSE上下文切换开销；采用<strong>USRBIO用户态环形I/O</strong>榨干SSD并行带宽</td>
              <td>冷KV卸载、Agent情景日志(Episodic)与时序知识图谱持久化</td>
            </tr>
          </tbody>
        </table>

        <div class="grid-2" style="margin-top:2.5mm;">
          <div class="card card-accent-us">
            <h4>为什么“存算一体(CIM)”不是单点替代，而是重构L0/L1？</h4>
            <p class="small">传统GPU将权重从HBM搬入SRAM再送入Tensor Core，单次64位访存能耗是浮点乘加的<strong>100–600倍</strong>。CIM通过把计算逻辑直接嵌入SRAM、3D-DRAM或非易失ReRAM/MRAM阵列内部，实现“权重不动、数据流过”，在边缘端与云端推理中将能效比推高一个数量级。</p>
          </div>
          <div class="card card-accent-kr">
            <h4>为什么“AI记忆架构”正在成为独立软件基础设施？</h4>
            <p class="small">过去大模型只有“预训练参数记忆”与“临时上下文”。2026年生产级Agent需要跨越数周的<strong>情景记忆、双时序语义图谱与测试时参数更新（Titans）</strong>。硬件层的L2/L3池化（CXL+3FS）必须与软件层的认知记忆引擎紧耦合，才能实现低延迟、无幻觉的长期智能。</p>
          </div>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 4: CH01 6 HIGH-VALUE SECTORS MATRIX ====================
    h, f = page_chrome("CHAPTER 01", "全球存算一体与AI记忆六大高附加值赛道价值矩阵", 4)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="page-body">
        <div class="sec-title"><span class="sec-num">01.2</span>六大高壁垒赛道：商业拐点、技术护城河与 2035 TAM 测算</div>
        <p style="margin:0 0 2.5mm 0;">剔除低毛利的通用模组与浅层API套壳，我们从<strong>物理壁垒、代际溢价能力与生态锁定效应</strong>出发，筛选出2026–2035年最具高附加值潜力的六大核心赛道。整体关联产业规模将从2026年的百亿美元级跃迁至2035年的<strong>4,200亿美元（含HBM定制底片与高端封装生态）</strong>。</p>

        <div class="chart-wrap">
          {c2}
        </div>

        <table class="compact" style="margin-top:2.5mm;">
          <thead>
            <tr>
              <th style="width:23%;">高附加值细分赛道</th>
              <th style="width:9%;">商业拐点</th>
              <th style="width:8%;">护城河</th>
              <th style="width:11%;">2035 TAM</th>
              <th style="width:9%;">CAGR</th>
              <th style="width:40%;">核心技术卡点与全球标杆锚点</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>① HBM4/4E定制Base Die与封装</strong></td>
              <td class="mono">2026.8</td>
              <td class="mono">96.5</td>
              <td class="mono"><strong>$145B</strong></td>
              <td class="mono">24%</td>
              <td>4nm/5nm逻辑底片 + 12/16-Hi混合键合；SK海力士+TSMC / 三星4nm / Rubin</td>
            </tr>
            <tr>
              <td><strong>② 云侧全数字DIMC与3D-DRAM</strong></td>
              <td class="mono">2028.0</td>
              <td class="mono">93.0</td>
              <td class="mono"><strong>$58B</strong></td>
              <td class="mono">34%</td>
              <td>突破SRAM容量极限的推理芯片与CUDA生态编译栈；d-Matrix($2B) / 亿铸科技</td>
            </tr>
            <tr>
              <td><strong>③ CXL 3.1池化与分离式KV系统</strong></td>
              <td class="mono">2027.5</td>
              <td class="mono">89.5</td>
              <td class="mono"><strong>$72B</strong></td>
              <td class="mono">31%</td>
              <td>170–300ns机架级内存池化 + Prefill/Decode分离；Mooncake / 3FS / Astera</td>
            </tr>
            <tr>
              <td><strong>④ 端侧SRAM/Flash超低功耗CIM</strong></td>
              <td class="mono">2027.0</td>
              <td class="mono">85.0</td>
              <td class="mono"><strong>$42B</strong></td>
              <td class="mono">29%</td>
              <td>端边大模型&lt;10W极低功耗推理与语音视觉常驻；后摩智能M50 / 知存 / 苹芯</td>
            </tr>
            <tr>
              <td><strong>⑤ 车规与具身非易失ReRAM/MRAM</strong></td>
              <td class="mono">2029.8</td>
              <td class="mono">91.5</td>
              <td class="mono"><strong>$38B</strong></td>
              <td class="mono">26%</td>
              <td>零待机功耗、抗辐射与高温高耐久原位计算；EnCharge AI / 车规STT-MRAM</td>
            </tr>
            <tr>
              <td><strong>⑥ Agent认知记忆与时序图谱</strong></td>
              <td class="mono">2027.2</td>
              <td class="mono">87.5</td>
              <td class="mono"><strong>$65B</strong></td>
              <td class="mono">38%</td>
              <td>双时序知识图谱 + 测试时神经记忆巩固；Google Titans / Mem0 / Letta / Zep</td>
            </tr>
          </tbody>
        </table>

        <div class="grid-3" style="margin-top:2.5mm;">
          <div class="card card-accent-kr">
            <h4>高附加值规律 1：逻辑与存储融合</h4>
            <p class="small">当Base Die从普通DRAM工艺升级为4nm FinFET，存储芯片厂开始直接收取“定制ASIC设计税”，单GB均价从$15.5翻倍至$31.5。</p>
          </div>
          <div class="card card-accent-us">
            <h4>高附加值规律 2：全数字与编译器</h4>
            <p class="small">纯模拟存算因精度漂移难以部署千亿参数模型；具备<strong>全数字无损精度 + PyTorch/vLLM编译器</strong>的CIM方案正收割大额融资。</p>
          </div>
          <div class="card card-accent-cn">
            <h4>高附加值规律 3：系统定义硬件</h4>
            <p class="small">Mooncake与DeepSeek 3FS证明：通过软件重新定义KV缓存生命周期，可在同等硬件下压低50%+算力TCO，是稀缺的系统级护城河。</p>
          </div>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 5: CH02 HBM4 CUSTOM BASE DIE & TRI-POLAR ====================
    h, f = page_chrome("CHAPTER 02", "HBM4/4E定制Base Die与韩美中三极卡位战", 5)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="page-body">
        <div class="sec-title"><span class="sec-num">02.1</span>HBM4 产业代际跃迁：从“大宗存储”变为“先进逻辑定制件”</div>
        <p style="margin:0 0 2.5mm 0;">2026年是HBM3E向<strong>HBM4（2048-bit超宽接口）</strong>切换的关键元年。随着NVIDIA Rubin等下一代平台商用，HBM最底层负责I/O缓冲与控制的Base Die不再采用传统DRAM工艺，而是全面转向<strong>4nm/5nm先进逻辑晶圆代工</strong>，使其能够直接集成客户专属PHY、ECC甚至近存算子。</p>

        <div class="chart-wrap">
          {c3}
        </div>

        <div class="grid-3" style="margin-top:2.5mm;">
          <div class="card card-accent-kr">
            <h4><span class="badge b-kr">KOREA</span> SK海力士与三星的“双雄竞合”</h4>
            <ul class="clean small">
              <li><strong>SK海力士（2026 Q2 50%份额）：</strong>虽因将部分产线倾斜至高毛利常规DRAM导致总份额略微收敛，但仍牢牢锁定NVIDIA Rubin首批HBM4约<strong>70%</strong>供应，并与台积电深度结盟定制Base Die。</li>
              <li><strong>三星电子（33% → 冲刺38%）：</strong>凭借全球唯一的“存储+4nm FinFET自有晶圆代工+先进封装”垂直整合能力，率先突破HBM4良率并加速抢占Google TPU与AWS Trainium定制单。</li>
            </ul>
          </div>
          <div class="card card-accent-us">
            <h4><span class="badge b-us">USA</span> 美光追赶与云巨头ASIC定制化</h4>
            <ul class="clean small">
              <li><strong>美光（18%份额）：</strong>主力仍锚定高良率HBM3E大批量交付，HBM4验证节奏略微落后韩系双雄，但在美国本土补贴与国防/超算供应链中具备不可替代性。</li>
              <li><strong>Hyperscaler 去单一依赖：</strong>Google、AWS、Meta自研XPU全面转向定制HBM4 Base Die，将原属于GPU厂商的部分内存控制与近存滤波逻辑下沉至HBM底片内部。</li>
            </ul>
          </div>
          <div class="card card-accent-cn">
            <h4><span class="badge b-cn">CHINA</span> 出口管制下的“超节点+3D堆叠”突围</h4>
            <ul class="clean small">
              <li><strong>长鑫存储(CXMT)与封测链：</strong>在先进EUV与HBM4设备受限下，国内集中攻关HBM3/3E等效替代与2.5D硅中介层国产化。</li>
              <li><strong>系统级对冲（昇腾超节点）：</strong>华为通过UnifiedBus灵衢互联协议将数百颗NPU的片上与近存带宽池化为单一逻辑大内存域，以“集群互联带宽”弥补单卡HBM代差，同时衍生出2–3×的本土架构师高薪需求。</li>
            </ul>
          </div>
        </div>

        <div class="card" style="margin-top:2.2mm;background:#F8FAFC;">
          <h4>HBM4 / HBM4E 高附加值产业链关键环节拆解</h4>
          <table class="compact">
            <thead>
              <tr>
                <th style="width:20%;">核心环节</th>
                <th style="width:24%;">技术演进方向 (2026→2029)</th>
                <th style="width:28%;">核心壁垒与良率卡点</th>
                <th style="width:28%;">代表参与者</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><strong>定制逻辑 Base Die</strong></td>
                <td>DRAM工艺 → 4nm/5nm FinFET</td>
                <td>逻辑厂与存储厂跨界面协同设计(Co-design)</td>
                <td>TSMC / Samsung Foundry / Marvell</td>
              </tr>
              <tr>
                <td><strong>键合与堆叠工艺</strong></td>
                <td>TC-NCF/MR-MUF → 无凸块混合键合</td>
                <td>16-Hi堆叠散热与亚微米铜-铜对准良率</td>
                <td>SK Hynix / Besi / ASMPT / 拓荆</td>
              </tr>
              <tr>
                <td><strong>HBM-PIM 近存逻辑</strong></td>
                <td>Bank级内嵌FP16/BF16 MAC单元</td>
                <td>热功耗墙限制与主机端编程模型标准化</td>
                <td>Samsung HBM-PIM / SK GDDR6-AiM</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 6: CH02 CIM HARDWARE ROUTES & BENCHMARKS ====================
    h, f = page_chrome("CHAPTER 02", "存算一体芯片技术路线深潜：SRAM / 3D-DRAM / ReRAM / MRAM", 6)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="page-body">
        <div class="sec-title"><span class="sec-num">02.2</span>四大存算一体（CIM）物理介质对比与商业化领跑者</div>
        <p style="margin:0 0 2mm 0;">经过多年实验室探索，2026年存算一体已跨越“学术Demo期”，进入拼<strong>量产定点、全数字无损精度、3D堆叠容量与CUDA/PyTorch生态兼容</strong>的硬核兑现期。资本明显向能够跑通大语言模型推理的头部标的集中。</p>

        <div class="chart-wrap">
          {c4}
        </div>

        <table class="compact" style="margin-top:2.5mm;">
          <thead>
            <tr>
              <th style="width:16%;">标杆企业</th>
              <th style="width:16%;">核心技术路线</th>
              <th style="width:22%;">2026 融资与量产进展</th>
              <th style="width:22%;">旗舰产品与实证指标</th>
              <th style="width:24%;">高附加值应用场景</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>d-Matrix</strong> <span class="badge b-us">US</span></td>
              <td>数字 SRAM-CIM (DIMC)</td>
              <td>融资$2.75亿(估值$20亿)，累计近$4.5亿，全面量产</td>
              <td>Corsair加速卡 / SquadRack机架，微软/Arista生态协同</td>
              <td>云端大模型低延迟、低TCO并发推理集群</td>
            </tr>
            <tr>
              <td><strong>后摩智能 Houmo</strong> <span class="badge b-cn">CN</span></td>
              <td>SRAM 存算一体</td>
              <td>完成数十亿元B轮融资，已股改，获<strong>150+产品定点</strong></td>
              <td>M50芯片：160 TOPS INT8，150 GB/s带宽；M6X推进中</td>
              <td>Agent PC、具身智能机器人大脑、端边大模型</td>
            </tr>
            <tr>
              <td><strong>亿铸科技 Yizhu</strong> <span class="badge b-cn">CN</span></td>
              <td>3D-DRAM 全数字GP-IMC</td>
              <td>2026.10完成<strong>超10亿元</strong>融资，商用芯片已流片测试</td>
              <td>YICA软件平台兼容CUDA/PyTorch，覆盖算力卡与一体机</td>
              <td>云侧大算力通用AI推理与超异构算力中心</td>
            </tr>
            <tr>
              <td><strong>知存科技 Witmem</strong> <span class="badge b-cn">CN</span></td>
              <td>Flash / 多元存算</td>
              <td>全球最早实现CIM芯片“KK级”量产出货</td>
              <td>WTM2101等系列，极低静态与动态功耗</td>
              <td>智能穿戴、常开语音交互、轻量级边缘视觉</td>
            </tr>
            <tr>
              <td><strong>苹芯科技 Pimchip</strong> <span class="badge b-cn">CN</span></td>
              <td>28nm SRAM-CIM</td>
              <td>产业级28nm存算单元流片点亮，指标国际领先</td>
              <td>低成本、高能效端侧NPU与存算IP核</td>
              <td>物联网智能感知、端侧低功耗多模态推理</td>
            </tr>
            <tr>
              <td><strong>EnCharge AI</strong> <span class="badge b-us">US</span></td>
              <td>模拟/混合信号CIM</td>
              <td>Princeton系创立，获海外多轮顶级VC重注</td>
              <td>超高TOPS/W模拟电荷域/阻变计算阵列</td>
              <td>电池供电边缘设备、笔记本AI协处理器</td>
            </tr>
          </tbody>
        </table>

        <div class="grid-2" style="margin-top:2.2mm;">
          <div class="card card-accent-us">
            <h4>工程分水岭：为什么“全数字”与“3D-DRAM”成为云侧主流？</h4>
            <p class="small">模拟存算虽在单宏上能效极高，但外围ADC/DAC往往吞噬掉50%以上面积与功耗，且温漂导致大模型精度崩塌。<strong>全数字DIMC</strong>彻底消除模数转换，而<strong>3D-DRAM存算</strong>则一举解决SRAM容量太小（难以装下7B–70B权重）的死穴。</p>
          </div>
          <div class="card card-accent-kr">
            <h4>非易失赛道（ReRAM / MRAM）的不可替代护城河</h4>
            <p class="small">在<strong>汽车ADAS、工业控制、具身机器人本体端侧</strong>，设备需要“断电记忆保持+微秒级瞬时唤醒+抗极端温差/辐射”。STT/SOT-MRAM与ReRAM凭借非易失特性，正在替代传统嵌入式Flash与部分SRAM。</p>
          </div>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 7: CH03 CXL 3.1 + MOONCAKE + 3FS ====================
    h, f = page_chrome("CHAPTER 03", "系统级破壁：CXL 3.1内存池化、Mooncake与DeepSeek 3FS", 7)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="page-body">
        <div class="sec-title"><span class="sec-num">03.1</span>软件定义内存墙：以池化与分级存储重构大模型推理基础设施</div>
        <p style="margin:0 0 2.5mm 0;">在百万Token长上下文与多智能体并发场景下，单台128k上下文请求即可产生数十至上百GB的KV Cache，直接撑爆昂贵的GPU HBM。2026年全球顶尖基础设施团队通过<strong>“Prefill/Decode计算分离 + CXL 3.1跨机架DRAM池化 + 3FS高速SSD持久化”</strong>，实现了算力与记忆容量的彻底解耦。</p>

        <div class="chart-wrap">
          {c5}
        </div>

        <table class="compact" style="margin-top:2.5mm;">
          <thead>
            <tr>
              <th style="width:19%;">核心系统组件</th>
              <th style="width:17%;">所在存储/网络层</th>
              <th style="width:32%;">关键机制与性能突破</th>
              <th style="width:32%;">主流开源/商业生态集成</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>CXL 3.0 / 3.1 Fabric</strong></td>
              <td>机架级DRAM温层<br>(170–300 ns)</td>
              <td>引入Switch交换织网、多头设备(MHD)与点对点路由，允许多个计算节点共享统一内存池</td>
              <td>Astera Labs Scorpio交换芯片、Samsung CMM-D、Micron CZ120、澜起科技</td>
            </tr>
            <tr>
              <td><strong>Mooncake 架构</strong></td>
              <td>全局KV调度与<br>RDMA传输层</td>
              <td>将计算密集型Prefill与访存密集型Decode解耦；基于内容哈希实现跨节点全局前缀去重</td>
              <td>Kimi生产底座开源；原生接入 vLLM V1 (<span class="mono">MooncakeStoreConnector</span>)、SGLang、LMDeploy</td>
            </tr>
            <tr>
              <td><strong>DeepSeek 3FS</strong></td>
              <td>分布式NVMe冷层<br>(PB级持久化)</td>
              <td>自研 <strong>USRBIO</strong> 用户态环形I/O引擎绕过传统内核FUSE瓶颈，榨干全闪存集群聚合读写带宽</td>
              <td>DeepSeek推理/训练底座；配合 LMCache / SGLang HiCache 承接长程Agent历史KV</td>
            </tr>
          </tbody>
        </table>

        <div class="grid-2" style="margin-top:2.5mm;">
          <div class="card card-accent-cn">
            <h4>工程案例：为什么 Mooncake + 3FS 是中国算力的“非对称杀手锏”？</h4>
            <p class="small">在单卡显存容量与NVLink互联受限的约束下，Mooncake利用集群中闲置的CPU内存与SSD构建全局KV Cache池，避免海量重复系统提示词与多轮对话历史被重复Prefill；而3FS则让SSD集群具备近似内存的流式吞吐能力，直接将长文本首字延迟（TTFT）压低一个数量级。</p>
          </div>
          <div class="card card-accent-us">
            <h4>高附加值岗位画像：CXL / 推理引擎 / AI存储系统架构师</h4>
            <p class="small">这类架构师不需要只会调PyTorch，而是必须精通<strong>Linux内核旁路（io_uring/DPDK/USRBIO）、RDMA Verbs零拷贝、PCIe/CXL协议栈、vLLM/SGLang显存分页（PagedAttention）调度</strong>。这是目前北美与国内大厂薪资倒挂最严重、议价权最高的系统岗之一。</p>
          </div>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 8: CH03 COGNITIVE MEMORY & TITANS ====================
    h, f = page_chrome("CHAPTER 03", "AI记忆架构范式跃迁：从RAG到Titans与Agent认知记忆", 8)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="page-body">
        <div class="sec-title"><span class="sec-num">03.2</span>认知记忆分层：从“无状态向量拼接”走向“时间感知与测试时记忆”</div>
        <p style="margin:0 0 2.5mm 0;">早期AI Agent将记忆简单等同于“把对话历史塞进超长Prompt”或“朴素切片RAG”，导致随着时间推移出现严重的信息遗忘、事实冲突与检索噪声。2026年，工业界与学术界全面向人类认知心理学对齐，构建出四层记忆架构与原生神经网络记忆模块。</p>

        <div class="chart-wrap">
          {c6}
        </div>

        <table class="compact" style="margin-top:2.5mm;">
          <thead>
            <tr>
              <th style="width:19%;">代表框架 / 模型</th>
              <th style="width:20%;">核心记忆范式</th>
              <th style="width:27%;">事实冲突与时间演化处理</th>
              <th style="width:34%;">核心适用场景与产业落地价值</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Mem0</strong></td>
              <td>事实抽取 + 多向量索引</td>
              <td>自动解析交互流提取用户画像与偏好，遇矛盾时原地更新属性</td>
              <td>个性化AI助手、高并发客服、低延迟跨会话用户偏好记忆</td>
            </tr>
            <tr>
              <td><strong>Letta (原MemGPT)</strong></td>
              <td>OS级虚拟上下文分页</td>
              <td>将Context视作RAM、外部库视作Disk，Agent自主调用工具改写Core Block</td>
              <td>长周期自主运行Agent、需要自我演进人设与工作流的数字员工</td>
            </tr>
            <tr>
              <td><strong>Zep (Graphiti引擎)</strong></td>
              <td>双时序知识图谱</td>
              <td>为每条边赋予有效时间区间与版本，精确区分“过去成立”与“当前成立”</td>
              <td>企业ERP/CRM决策代理、医疗/金融合规审计（严禁幻觉覆盖历史）</td>
            </tr>
            <tr>
              <td><strong>Google Titans</strong></td>
              <td>神经长程记忆 (TTT)</td>
              <td>推理时计算 <strong>Surprise（惊奇度）</strong>梯度，动态将关键信息写入神经网络权重</td>
              <td>原生支持 2M+ Token 超长上下文处理，突破Transformer二次方复杂度</td>
            </tr>
          </tbody>
        </table>

        <div class="grid-2" style="margin-top:2.5mm;">
          <div class="card card-accent-us">
            <h4>Google Titans 与海马体机制的工程启示</h4>
            <p class="small">Transformer虽精确但呈二次方复杂度，Mamba等线性SSM压缩状态又易丢失细节。Titans用“短时Attention + 神经长程记忆模块”实现了双剑合璧：日常琐碎信息直接衰减遗忘，唯有高Surprise值的关键事件才触发测试时参数巩固，为端侧与云端统一记忆模型指明方向。</p>
          </div>
          <div class="card card-accent-kr">
            <h4>硬件与认知层的终极交汇：记忆即算力</h4>
            <p class="small">当Agent的记忆不再只是外部数据库查询，而是结合了<strong>Graphiti多跳图遍历 + Titans测试时权重微调 + 3FS KV前缀流式加载</strong>，底层硬件必须同时具备高随机图访问带宽（CXL）与原位权重更新能力（CIM/MRAM），软硬协同成为终极壁垒。</p>
          </div>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 9: CH04 COMPENSATION BENCHMARKS ====================
    h, f = page_chrome("CHAPTER 04", "全球AI存储与存算架构人才薪酬三层穿透对比", 9)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="page-body">
        <div class="sec-title"><span class="sec-num">04.1</span>中美韩三大高壁垒赛道薪酬全景与结构拆解（2026基准）</div>
        <p style="margin:0 0 2mm 0;">对比只聚焦高壁垒核心研发岗（剔除浅层应用开发），按美元名义总包（1 USD ≈ 7.2 CNY ≈ 1,400 KRW）对齐三个职级。2026年全球头部厂商对HBM架构、存算芯片与KV系统人才的争夺已进入白热化。</p>

        <div class="chart-wrap">
          {c7}
        </div>

        <table class="compact" style="margin-top:2.5mm;">
          <thead>
            <tr>
              <th style="width:13%;">国家/地区</th>
              <th style="width:24%;">典型雇主锚点</th>
              <th style="width:27%;">薪酬结构与特殊激励机制</th>
              <th style="width:36%;">税后购买力 (PPP) 与 2026 人才市场特征</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><span class="badge b-us">US</span> <strong>美国</strong></td>
              <td>NVIDIA / Google / Broadcom / d-Matrix / SK Hynix US</td>
              <td>Base $16.5–26万 + 高比例RSU股权（资深总包普遍 <strong>$35万–$52万+</strong>）</td>
              <td>名义总包全球绝对天花板；硅谷高税高房价，但股权增值弹性极大，适合积累原始资本</td>
            </tr>
            <tr>
              <td><span class="badge b-cn">CN</span> <strong>中国</strong></td>
              <td>华为 / 长鑫(CXMT) / 后摩 / 亿铸 / DeepSeek / 月之暗面</td>
              <td>高底薪 + 稀缺人才签字费/安家费 + 期权；资深海外挖角触发 <strong>2–3×乘数</strong></td>
              <td>名义约为硅谷35%–54%，但<strong>税后PPP购买力可达硅谷70%+</strong>；核心系统与芯片岗极度稀缺</td>
            </tr>
            <tr>
              <td><span class="badge b-kr">KR</span> <strong>韩国</strong></td>
              <td>SK海力士 / 三星电子 (DS/Foundry) / Naver</td>
              <td>常规Base较低($6–8万) + <strong>无上限营业利润分红池(SK海力士10% OP池)</strong></td>
              <td>2026 HBM超级周期下核心内存设计岗峰值总包突破 <strong>$40万–$50万</strong>；生活成本显著低于硅谷</td>
            </tr>
          </tbody>
        </table>

        <div class="grid-2" style="margin-top:2.2mm;">
          <div class="card card-accent-us">
            <h4>第一层穿透：为什么“懂系统的芯片人”与“懂芯片的系统人”最贵？</h4>
            <p class="small">在NVIDIA、d-Matrix或华为2012实验室，单纯会画电路版图或单纯会写Python推理脚本的工程师都有明确天花板；而能把<strong>PyTorch算子下推到CIM阵列或CXL内存池</strong>的跨界架构师，往往在3–5年经验即可拿齐资深Staff级包裹。</p>
          </div>
          <div class="card card-accent-kr">
            <h4>第二层穿透：韩国“利润分红池”的周期套利机会</h4>
            <p class="small">韩国存储巨头虽在基础月薪上不占优势，但SK海力士将营业利润的10%纳入PS分红池且取消上限，三星亦重启高额OPI与留才股票激励。在HBM4/4E紧缺周期（2026–2028），进入韩系头部实验室或研发中心具备极高财务回报。</p>
          </div>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 10: CH04 TOP 10 LABS HEATMAP & ADMISSIONS ====================
    h, f = page_chrome("CHAPTER 04", "全球十大存算一体与AI记忆实验室热力图与留学选校", 10)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="page-body">
        <div class="sec-title"><span class="sec-num">04.2</span>全球十大顶尖实验室五维热力评估与升学套磁策略</div>
        <p style="margin:0 0 2mm 0;">存算一体与AI记忆架构属于典型的<strong>“重流片、重集群、重产学研闭环”</strong>方向。选校绝不能只看综合排名，而必须精准锚定拥有TSMC/Samsung先进工艺流片通道（MPW）或百卡级开源推理集群的课题组。</p>

        <div class="chart-wrap">
          {c8}
        </div>

        <table class="compact" style="margin-top:2.2mm;">
          <thead>
            <tr>
              <th style="width:18%;">区域与项目梯队</th>
              <th style="width:28%;">核心靶向课题组 / 研究中心</th>
              <th style="width:26%;">代表成果与产业直通车</th>
              <th style="width:28%;">南科大AIM学子申请/套磁切入点</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><span class="badge b-us">US</span> <strong>电路与CIM双子星</strong></td>
              <td>Stanford (Horowitz/Rain) · MIT (Sze/Han) · Princeton (Verma)</td>
              <td>Eyeriss、EnCharge AI、Rain AI；ISSCC论文收割机</td>
              <td>英文顶会(ISSCC/VLSI/DAC)一作或参与过28nm以上实际流片测试</td>
            </tr>
            <tr>
              <td><span class="badge b-us">US</span> <strong>系统与PIM大本营</strong></td>
              <td>UC Berkeley SkyLab · CMU SAFARI (Mutlu) · Gatech (Yu)</td>
              <td>vLLM、Ramulator2、NeuroSim；全美CXL/KV系统核心输出地</td>
              <td>向vLLM/SGLang/Ramulator2提交高质量PR，展示硬核C++/CUDA功底</td>
            </tr>
            <tr>
              <td><span class="badge b-kr">KR</span> <strong>HBM4与封装圣地</strong></td>
              <td>KAIST (Joungho Kim TERA Lab) · SNU (电气/计算机)</td>
              <td>SK海力士/三星官方联合实验室，直接参与HBM4/CXL物理原型</td>
              <td>全额奖学金+大厂定向资助(EPSS)；英语授课且与中国时差1小时，性价比极高</td>
            </tr>
            <tr>
              <td><span class="badge b-cn">CN</span> <strong>国内协同生态</strong></td>
              <td>清华微电子/集成电路学院 · 南科大 AIM+EEE+SME</td>
              <td>国际固态电路顶会主力；大湾区芯片企业联合培养</td>
              <td>大二提前进组拿流片/系统工程经验，进可冲美韩Top10 PhD，退可保研清北/直通大厂</td>
            </tr>
          </tbody>
        </table>

        <div class="card card-accent-navy" style="margin-top:2.2mm;">
          <h4>套磁黄金法则：用“可验证的工程Artifact”取代空洞的GPA陈述</h4>
          <p class="small">美国与韩国顶尖PI每年收到数百封高GPA申请信。能让你在3秒内脱颖而出的只有三样硬通货：<strong>① GitHub上获Star的KV Cache/CXL调度开源实现或Ramulator2扩展模块；② 实际完成RTL→GDSII或FPGA原型的CIM加速器代码库；③ 在NeurIPS/ICLR/ISCA/MICRO发表或处于Under Review的扎实的实验论文。</strong></p>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 11: CH05 FULL-STACK CAPABILITY TREE ====================
    h, f = page_chrome("CHAPTER 05", "存算一体全栈工程师能力树与核心技术栈拆解", 11)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="page-body">
        <div class="sec-title"><span class="sec-num">05.1</span>四层全栈技术地图：构建不可替代的“硬件—系统—认知”护城河</div>
        <p style="margin:0 0 2.5mm 0;">本科阶段切忌在四个层级上平均用力导致流于表面。最科学的策略是：<strong>以“第2层系统与编译器”为中轴主干，向上打通“第3层认知记忆”，或向下扎穿“第1层数字CIM/RTL设计”</strong>，形成“T型+跨界”的稀缺能力结构。</p>

        <div class="grid-2" style="margin-bottom:2.5mm;">
          <div class="card card-accent-us">
            <h4>Layer 0 &amp; 1：器件物理、CIM电路与体系结构模拟</h4>
            <ul class="clean small">
              <li><strong>数字前端与仿真：</strong>SystemVerilog / Chisel 硬件描述语言、Verilator 周期精确仿真、Synopsys VCS / Design Compiler 综合流程。</li>
              <li><strong>存储与存算建模：</strong>精通 <strong>Ramulator 2.0</strong> (DRAM/HBM/CXL周期级仿真)、<strong>NeuroSim / Timeloop / Accelergy</strong>（CIM能效与面积PPA评估）。</li>
              <li><strong>前沿物理概念：</strong>理解6T/8T SRAM读写干扰、TSV热阻、混合键合互连、ReRAM电导漂移与ADC量化误差建模。</li>
            </ul>
          </div>
          <div class="card card-accent-cn">
            <h4>Layer 2：高速互联、AI编译器与推理存储引擎（核心中轴）</h4>
            <ul class="clean small">
              <li><strong>底层高性能编程：</strong>C++20 / Rust、CUDA / Triton 算子开发（手写 FlashAttention / PagedAttention / 量化反量化Kernel）。</li>
              <li><strong>分布式与I/O栈：</strong>Linux <strong>io_uring / RDMA Verbs</strong>、SPDK/USRBIO用户态存储旁路，彻底理解零拷贝数据传输路径。</li>
              <li><strong>推理引擎源码级掌控：</strong>拆解 <strong>vLLM V1、SGLang、Mooncake、LMCache</strong> 源码，掌握Prefill/Decode分离调度与KV前缀树管理。</li>
            </ul>
          </div>
        </div>

        <div class="grid-2" style="margin-bottom:2.5mm;">
          <div class="card card-accent-kr">
            <h4>Layer 3：认知记忆算法与测试时计算（大脑层）</h4>
            <ul class="clean small">
              <li><strong>工程框架实操：</strong>Mem0、Letta (MemGPT)、Zep (Graphiti双时序知识图谱) 的多租户部署与检索延迟优化。</li>
              <li><strong>前沿神经架构：</strong>复现 <strong>Mamba-2 / RWKV / Google Titans</strong> 的线性注意力与测试时记忆更新（TTT）梯度计算。</li>
              <li><strong>量化评测基准：</strong>熟练使用 LoCoMo、LongMemEval、Needle-in-a-Haystack 对长程记忆幻觉率与召回率做严谨消融实验。</li>
            </ul>
          </div>
          <div class="card" style="border-top:3px solid #6D28D9;">
            <h4>数学与计算机科学基石（大二必修硬核底盘）</h4>
            <ul class="clean small">
              <li><strong>控制与系统数学：</strong>线性代数（SVD/低秩分解与KV压缩）、矩阵微积分、概率图模型与随机过程。</li>
              <li><strong>CS核心四大件：</strong>《深入理解计算机系统》(CSAPP)、《计算机体系结构：量化研究方法》、操作系统虚拟内存与并发、分布式一致性协议。</li>
              <li><strong>自动化独特视角：</strong>将 <strong>PID反馈控制与状态估计</strong> 迁移至动态KV预算分配与芯片热/功耗闭环管理（DVFS）。</li>
            </ul>
          </div>
        </div>

        <div class="sec-title"><span class="sec-num">05.2</span>精选高ROI开源学习与实战靶场清单</div>
        <table class="compact">
          <thead>
            <tr>
              <th style="width:22%;">开源项目 / 课程靶场</th>
              <th style="width:16%;">所属层级</th>
              <th style="width:32%;">核心训练目标</th>
              <th style="width:30%;">可交付产出 (Portfolio Artifact)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>MIT 6.5930 / Stanford CS217</strong></td>
              <td>CIM/硬件加速</td>
              <td>掌握脉动阵列、数据流映射(Dataflow)与CIM架构PPA权衡</td>
              <td>基于Timeloop的大模型注意力CIM映射优化报告</td>
            </tr>
            <tr>
              <td><strong>CMU SAFARI Ramulator 2</strong></td>
              <td>HBM/PIM仿真</td>
              <td>理解DRAM Bank时序、HBM-PIM指令扩展与CXL内存延迟模型</td>
              <td>扩展支持自定义KV卸载策略的HBM4-CXL混合仿真器</td>
            </tr>
            <tr>
              <td><strong>Mooncake &amp; LMCache</strong></td>
              <td>KV池化系统</td>
              <td>掌握Prefill/Decode解耦、RDMA传输与跨节点前缀缓存命中率</td>
              <td>本地双卡/模拟集群下的TTFT与吞吐量压测Benchmark</td>
            </tr>
            <tr>
              <td><strong>Graphiti + Titans 复现</strong></td>
              <td>认知记忆层</td>
              <td>打通双时序图谱冲突消解与测试时惊奇度记忆更新机制</td>
              <td>具备跨会话防幻觉记忆的垂直领域Agent开源原型</td>
            </tr>
          </tbody>
        </table>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 12: CH05 SUSTECH AIM ASYMMETRIC LEVERAGE ====================
    h, f = page_chrome("CHAPTER 05", "南科大自动化(AIM)“软硬协同+存算破局”非对称杠杆", 12)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="page-body">
        <div class="sec-title"><span class="sec-num">05.3</span>南科大自动化与智能制造学院（AIM）的四大独家非对称杠杆</div>
        <p style="margin:0 0 2.5mm 0;">相比纯计算机学院学生缺乏硬件与物理系统直觉、纯微电子学生缺乏分布式软件与大模型视野，南科大AIM“控制+系统+硬件+算法”的交叉基因，配合深圳南山硬科技走廊，天然构成了切入存算一体与AI记忆赛道的黄金跳板。</p>

        <div class="grid-2" style="margin-bottom:2.5mm;">
          <div class="card card-accent-us">
            <h4>杠杆 1：全校跨院系自由选课，锻造“AIM+EEE+CSE”铁三角</h4>
            <p class="small">充分利用南科大灵活的培养方案与导师制，在保留AIM控制理论与嵌入式系统优势的同时，大二起主动跨修<strong>电子与电气工程系(EEE)</strong>的《数字集成电路设计》《超大规模集成电路(VLSI)》以及<strong>计算机系(CSE)</strong>的《操作系统》《计算机体系结构》，用一张硬核交叉成绩单碾压单一背景竞争者。</p>
          </div>
          <div class="card card-accent-cn">
            <h4>杠杆 2：依托书院与学术导师制，提前18个月进驻前沿实验室</h4>
            <p class="small">大二春季即可跨院系联系<strong>AIM、EEE及深港微电子学院(SME)</strong>在存内计算、先进封装或边缘AI系统方向有流片/顶会产出的课题组。不打杂、不盲从，主动认领“硬件仿真建模（Ramulator/Gem5）”或“推理系统端到端评测”等模块，在大三前攒出首个可写入简历的科研模块。</p>
          </div>
          <div class="card card-accent-kr">
            <h4>杠杆 3：收割深圳“15公里硬科技与芯片走廊”区位红利</h4>
            <p class="small">南科大校园方圆15公里内集聚了<strong>华为2012实验室、鹏城实验室、腾讯AI Infra、以及后摩智能/亿铸科技等头部存算独角兽的研发分支</strong>。大三学期中即可争取Part-time或暑期硬核系统/芯片验证实习，用真实产线级Benchmark经验拉开与内地纯刷题本科生的代差。</p>
          </div>
          <div class="card" style="border-top:3px solid #6D28D9;">
            <h4>杠杆 4：全英文教材与授课体系直通美/韩顶尖研究组</h4>
            <p class="small">南科大原汁原味的英文教材与双语科研环境，使你能够无痛啃下《Computer Architecture: A Quantitative Approach》与ISSCC/ISCA顶会原文，并直接用流利学术英语套磁<strong>Stanford/CMU/Berkeley/KAIST/SNU</strong>教授，零过渡衔接海外暑研与全奖PhD。</p>
          </div>
        </div>

        <div class="sec-title"><span class="sec-num">05.4</span>南科大本科生切入存算与记忆赛道的“避坑指南”</div>
        <table class="compact">
          <thead>
            <tr>
              <th style="width:24%;">常见误区（低ROI陷阱）</th>
              <th style="width:34%;">底层原因剖析</th>
              <th style="width:42%;">AIM高杠杆破局替代方案</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>只用LangChain拼装套壳RAG</td>
              <td>无技术壁垒，大模型原生上下文与记忆能力演进会瞬间淘汰浅层应用</td>
              <td>深入研究 <strong>Graphiti双时序图谱 + Titans测试时记忆</strong>，或魔改vLLM/Mooncake缓存调度</td>
            </tr>
            <tr>
              <td>盲目追求从零手搓模拟电路</td>
              <td>本科生缺乏先进工艺PDK与流片经费，纯模拟调参周期过长且难出成果</td>
              <td>主攻 <strong>数字SRAM-CIM RTL设计、FPGA原型验证</strong> 或 <strong>体系结构级周期精确仿真</strong></td>
            </tr>
            <tr>
              <td>仅限刷高GPA不写工程代码</td>
              <td>芯片与AI Infra顶尖实验室与企业极度看重工程落地与Debug能力</td>
              <td>坚持GitHub周更：Verilog/CUDA算子/C++20系统项目，确保简历每个Bullet都有Repo支撑</td>
            </tr>
          </tbody>
        </table>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 13: CH05 30-MONTH TACTICAL GANTT ====================
    h, f = page_chrome("CHAPTER 05", "30个月（大二至大四）存算一体与AI记忆实战作战路线图", 13)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="page-body">
        <div class="sec-title"><span class="sec-num">05.5</span>学期级时间轴：从零基础小白到顶会/大厂收割者的30个月路径</div>
        <p style="margin:0 0 2mm 0;">将大二下至大四下的30个月划分为四个清晰阶段，确保每个学期都有<strong>可量化的代码/仿真/论文交付物（Deliverables）</strong>，避免陷入“只看不练”的假努力陷阱。</p>

        <div class="chart-wrap">
          {c9}
        </div>

        <table class="compact" style="margin-top:2.5mm;">
          <thead>
            <tr>
              <th style="width:15%;">作战阶段</th>
              <th style="width:28%;">核心课程与硬核自学任务</th>
              <th style="width:29%;">科研 / 开源 / 实习动作</th>
              <th style="width:28%;">阶段强制交付物 (Milestone)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>筑基期</strong><br>大二下–大二暑</td>
              <td>CSAPP、计组、数字逻辑、C++20/Python；跨修EEE数字IC与CSE操作系统</td>
              <td>进入AIM/EEE/SME实验室熟悉仿真环境；复现FlashAttention与Mem0基础Demo</td>
              <td>1个Verilog小型脉动阵列仿真 + 1个GitHub C++/CUDA基础算子库</td>
            </tr>
            <tr>
              <td><strong>攻坚期</strong><br>大三上–大三下</td>
              <td>体系结构量化方法、CUDA/Triton、CXL/RDMA网络基础；精读ISCA/MLSys名篇</td>
              <td>基于Ramulator2做HBM-PIM/CXL建模，或在vLLM/SGLang上实现KV分级卸载实验</td>
              <td>完成1篇顶会二作/一作初稿（ISCA/MICRO/MLSys/DAC）+ 开源PR被合并</td>
            </tr>
            <tr>
              <td><strong>加速期</strong><br>大三暑–大四上</td>
              <td>Titans测试时记忆、Graphiti时序图谱与分布式存储3FS机制深度剖析</td>
              <td>赴深圳头部存算/AI Infra企业实习，或赴美/韩(KAIST/SNU)顶尖实验室暑研</td>
              <td>高含金量强推信(Recommendation Letter) + 顶会论文投稿/录用</td>
            </tr>
            <tr>
              <td><strong>收割期</strong><br>大四上–大四下</td>
              <td>系统整合毕业设计（如：FPGA存算原型或端云协同KV记忆引擎）</td>
              <td>美/韩Top10 PhD/MS申请季面试，同步投递头部大厂核心Infra/芯片架构校招SP</td>
              <td>斩获全奖PhD Offer或一线大厂SP/SSP高薪Offer，实现阶层跃迁</td>
            </tr>
          </tbody>
        </table>

        <div class="card card-accent-cn" style="margin-top:2.2mm;">
          <h4>核心执行纪律：“周五微交付协议（Friday Micro-Deliverable Protocol）”</h4>
          <p class="small">无论课业多忙，每周五晚必须产出一个物理可验证的微成果（哪怕只是跑通一个Ramulator2配置、修复一个vLLM内存泄漏Bug、或输出一份2000字论文精读数学推导笔记）。连续坚持30个月 = 120+个硬核工程切片，足以支撑任何顶级面试的深度拷问。</p>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 14: CH06 LONG-TERMISM CYBERNETICS ====================
    h, f = page_chrome("CHAPTER 06", "长期主义工程学：硬核底层的“去噪—反馈—流片”内驱系统", 14)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="page-body">
        <div class="sec-title"><span class="sec-num">06.1</span>对抗短视焦虑：用控制论（Cybernetics）驾驭长周期硬核成长</div>
        <p style="margin:0 0 2.5mm 0;">存算一体与AI基础设施研发具有显著的<strong>“长周期、高延迟反馈”</strong>特征——一次芯片仿真或系统调优往往需要数周才能看到曲线收敛，远不如刷短视频或写个玩具Demo来得即时爽快。南科大自动化人最强的武器，就是把<strong>闭环控制论</strong>直接应用于自身成长管理。</p>

        <div class="grid-2" style="margin-bottom:2.5mm;">
          <div class="card card-accent-us">
            <h4>1. 参考输入 r(t) 与误差梯度 e(t) = r(t) − y(t)</h4>
            <p class="small">不要把“别人发了顶会/拿了大厂Offer”当成情绪内耗源，而应将目标设定为清晰的工程参考信号 r(t)（如“独立完成CXL KV池化仿真”）。每次实验报错、编译失败或论文被拒产生的落差 e(t)，本质上是系统优化的<strong>负反馈梯度信号</strong>，驱动下一轮参数迭代。</p>
          </div>
          <div class="card card-accent-cn">
            <h4>2. 卡尔曼滤波器（Kalman Filter）：过滤社交媒体FOMO噪声</h4>
            <p class="small">知乎/小红书每天充斥着“某技术已死”、“某方向饱和”的高频观测噪声。建立<strong>双周复盘机制</strong>作为卡尔曼状态估计器：对情绪化噪音赋予极低观测权重，只采信真实顶会论文接收趋势、头部企业招聘JD与自身GitHub提交曲线。</p>
          </div>
        </div>

        <div class="card" style="background:#0B132B;color:#FFFFFF;margin-bottom:2.5mm;">
          <h4 style="color:#38BDF8;margin-bottom:1.5mm;">3. PID 战术控制器与生物能预算（防烧毁协议）</h4>
          <div class="grid-3">
            <div style="background:rgba(255,255,255,0.06);padding:2.2mm;border-radius:4px;">
              <div class="bold" style="color:#FDBA74;font-size:8pt;">P 比例项 // 当日聚焦</div>
              <div class="small" style="color:#E2E8F0;">每天仅锁定1–2个硬核Block（如2小时无干扰读源码/写Verilog），拒绝多任务碎片化切换。</div>
            </div>
            <div style="background:rgba(255,255,255,0.06);padding:2.2mm;border-radius:4px;">
              <div class="bold" style="color:#34D399;font-size:8pt;">I 积分项 // 复利沉淀</div>
              <div class="small" style="color:#E2E8F0;">将所有踩坑记录沉淀为结构化技术博客与可复用脚本，消除时间积分漂移与重复造轮子。</div>
            </div>
            <div style="background:rgba(255,255,255,0.06);padding:2.2mm;border-radius:4px;">
              <div class="bold" style="color:#60A5FA;font-size:8pt;">D 微分项 // 阻尼防震荡</div>
              <div class="small" style="color:#E2E8F0;">强制执行7.5小时睡眠与规律有氧运动，防止临近Deadline盲目熬夜引发系统过冲与精力崩溃。</div>
            </div>
          </div>
        </div>

        <div class="sec-title"><span class="sec-num">06.2</span>硬核工程人的心理防线建设</div>
        <table class="compact">
          <thead>
            <tr>
              <th style="width:24%;">典型崩溃时刻</th>
              <th style="width:36%;">错误应激反应</th>
              <th style="width:40%;">控制论优雅降级策略</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>仿真/流片指标不达预期</td>
              <td>怀疑智商不够，彻底放弃硬件/系统路线转向纯水文</td>
              <td>二分法定位瓶颈模块（是数据流映射、带宽还是ADC量化？），拆解最小可复现用例</td>
            </tr>
            <tr>
              <td>顶会论文被拒 / 实习被刷</td>
              <td>陷入自我否定，连续两周停止代码产出</td>
              <td>提取审稿人/面试官Critic信号作为Reward修正，48小时内重构实验计划并推进下一版</td>
            </tr>
            <tr>
              <td>同龄人应用层创业暴火</td>
              <td>跟风抛弃底层积累，追逐短期热点</td>
              <td>锚定10年视窗：应用层每6个月洗牌一次，而<strong>存储墙与认知记忆底层壁垒十年常青</strong></td>
            </tr>
          </tbody>
        </table>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 15: CH06 5 MACRO SHIFTS 2026-2035 ====================
    h, f = page_chrome("CHAPTER 06", "2026–2035 存算一体与AI记忆架构五大颠覆性演进", 15)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="page-body">
        <div class="sec-title"><span class="sec-num">06.3</span>面向 2035 的五大结构性范式转移</div>
        <p style="margin:0 0 2.5mm 0;">站在2026年末回望与前瞻，未来十年AI基础设施将不再围绕“算力芯片+外挂存储”的旧范式修修补补，而是发生五场深刻的结构性重构。</p>

        <div class="card card-accent-us" style="margin-bottom:2.2mm;">
          <h4>演进一：逻辑与存储边界彻底消融（Logic-on-Memory / 定制Base Die常态化）</h4>
          <p class="small">以HBM4定制4nm Base Die和3D晶圆级混合键合（Hybrid Bonding）为起点，未来计算核将直接“生长”在DRAM与非易失存储堆栈的上方或底部，传统意义上“独立CPU/GPU芯片 + 外挂内存条”的板级PCB互连形态将在高端AI集群中逐步萎缩。</p>
        </div>

        <div class="card card-accent-cn" style="margin-bottom:2.2mm;">
          <h4>演进二：机架级解耦池化取代单机箱边界（Rack-Scale Disaggregated Memory）</h4>
          <p class="small">随着CXL 3.1/4.0与光互连（CPO）成熟，数据中心不再按“一台台服务器”分配内存，而是演化为“算力池 + 全局共享内存池 + 3FS全闪存储池”的超节点架构。KV Cache成为跨集群流通的一等公民，极大压低千亿参数多智能体协同的边际Token成本。</p>
        </div>

        <div class="card card-accent-kr" style="margin-bottom:2.2mm;">
          <h4>演进三：推理算力“去GPU化”与全数字存算一体（DIMC/3D-DRAM）普及</h4>
          <p class="small">训练仍将由高算力通用GPU主导，但占未来AI总耗电量80%以上的<strong>推理（Inference）</strong>将大规模向全数字SRAM-CIM与3D-DRAM存算一体芯片迁移。到2032年，百万Token级推理单位功耗预计较2025年下降一个数量级以上。</p>
        </div>

        <div class="card" style="border-top:3px solid #6D28D9;margin-bottom:2.2mm;">
          <h4>演进四：参数内化记忆取代静态权重（Test-Time Memorization 成为标配）</h4>
          <p class="small">以Google Titans为先声，下一代基础模型将打破“训练完即参数冻结”的铁律。AI系统在服务用户的同时持续运行轻量级测试时梯度更新，将高频个人偏好与企业领域知识直接内化进神经长程记忆模块，彻底告别笨重的外部向量库拼接。</p>
        </div>

        <div class="card card-accent-navy">
          <h4>演进五：具身智能与边缘端“零功耗休眠 + 瞬时唤醒”非易失存算普及</h4>
          <p class="small">在人形机器人、工业防爆巡检与自动驾驶终端，电池与散热空间极其苛刻。具备抗辐射、高耐久的<strong>STT/SOT-MRAM与ReRAM存算一体芯片</strong>将赋予边缘设备“类脑脉冲式瞬时响应”，实现无需云端联网的离线全自主认知闭环。</p>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 16: CH06 SUMMARY BLUE OCEANS & MANIFESTO ====================
    h, f = page_chrome("CHAPTER 06", "高壁垒产业蓝海定量汇总与战略行动纲领", 16)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="page-body">
        <div class="sec-title"><span class="sec-num">06.4</span> 2026–2035：高附加值赛道入局矩阵与风险对冲</div>
        <table class="compact" style="margin-bottom:2.5mm;">
          <thead>
            <tr>
              <th style="width:22%;">高附加值蓝海赛道</th>
              <th style="width:12%;">2035 TAM</th>
              <th style="width:22%;">核心卡点与高毛利来源</th>
              <th style="width:22%;">南科大AIM最佳切入角色</th>
              <th style="width:22%;">核心产业风险与对冲</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>HBM4定制底片与3D封装</strong></td>
              <td class="mono">$145B</td>
              <td>4nm Base Die协同设计、混合键合良率</td>
              <td>互连架构师 / 热-电-力协同仿真工程师</td>
              <td>地缘设备限制 → 兼修国内超节点互联</td>
            </tr>
            <tr>
              <td><strong>云侧全数字DIMC / 3D-DRAM</strong></td>
              <td class="mono">$58B</td>
              <td>无损精度数字宏 + CUDA兼容编译栈</td>
              <td>CIM RTL工程师 / AI编译器后端开发</td>
              <td>CUDA生态锁定 → 深耕Triton/MLIR通用栈</td>
            </tr>
            <tr>
              <td><strong>CXL 3.1池化与分离KV系统</strong></td>
              <td class="mono">$72B</td>
              <td>170ns池化调度 + USRBIO极速I/O</td>
              <td>AI Infra / 推理引擎与分布式存储架构师</td>
              <td>硬件协议迭代 → 聚焦vLLM/SGLang开源层</td>
            </tr>
            <tr>
              <td><strong>端侧SRAM/Flash低功耗CIM</strong></td>
              <td class="mono">$42B</td>
              <td>&lt;10W端侧大模型部署与芯片定点量产</td>
              <td>端侧模型压缩 + 异构NPU部署工程师</td>
              <td>端侧算力同质化 → 绑定具身/工业场景</td>
            </tr>
            <tr>
              <td><strong>车规与具身非易失存算</strong></td>
              <td class="mono">$38B</td>
              <td>零待机功耗、抗辐射与极端温差可靠性</td>
              <td>车规级嵌入式系统与传感器融合工程师</td>
              <td>良率爬坡慢 → 优先切入数字/近存过渡方案</td>
            </tr>
            <tr>
              <td><strong>Agent认知记忆引擎</strong></td>
              <td class="mono">$65B</td>
              <td>双时序图谱 + 测试时神经记忆巩固</td>
              <td>记忆系统架构师 / 长上下文算法研究员</td>
              <td>大模型吞并外挂 → 深入模型内化记忆(TTT)</td>
            </tr>
          </tbody>
        </table>

        <div class="grid-2" style="margin-bottom:2.8mm;">
          <div class="card card-accent-cn">
            <h4>核心风险雷达：三大不可忽视的产业变数</h4>
            <ul class="clean small">
              <li><strong>模拟存算精度瓶颈：</strong>若器件漂移与ADC开销长期无法突破，模拟ReRAM可能退守纯感存算边缘市场，云端由全数字CIM一统天下。</li>
              <li><strong>软件栈碎片化：</strong>缺乏统一编译器的存算芯片极易沦为一次性专用ASIC，因此“编译器+系统能力”永远比单纯电路技巧更抗周期。</li>
              <li><strong>地缘与供应链摩擦：</strong>HBM4先进设备与EUV封锁短期难解，中国工程师应同步掌握“国际开源Infra（vLLM/CXL）”与“国产超节点/非HBM存算”双轨能力。</li>
            </ul>
          </div>
          <div class="card card-accent-us">
            <h4>给南科大自动化(AIM)学子的终极行动指令</h4>
            <ul class="clean small">
              <li><strong>本周动作：</strong>安装并跑通 <span class="mono">Ramulator 2.0</span> 或在本地部署 <span class="mono">vLLM + LMCache</span>，亲眼观测一次KV Cache爆炸与吞吐跌落曲线。</li>
              <li><strong>本学期动作：</strong>完成一门硬核体系结构/数字IC跨修课，并联系AIM/EEE/SME导师认领一个可量化产出的仿真或系统子课题。</li>
              <li><strong>三年愿景：</strong>成为极少数能站在“器件物理、高速互联与认知记忆算法”交汇点上的全栈系统建筑师。</li>
            </ul>
          </div>
        </div>

        <div class="card" style="background:#0B132B;color:#FFFFFF;padding:4mm 5mm;border-left:5px solid #D95D24;">
          <div style="font-size:10pt;font-weight:700;color:#FDBA74;margin-bottom:1.5mm;">战略结语 // THE MEMORY-CENTRIC ERA MANIFESTO</div>
          <p style="margin:0;font-size:8.6pt;line-height:1.52;color:#E2E8F0;">
            算力决定智能的瞬时爆发力，而<strong>记忆架构与存算融合</strong>决定智能的深度、能效与时间跨度。当AI产业告别野蛮堆卡时代，真正的高附加值属于那些敢于下潜到冯·诺依曼瓶颈最深处——用<strong>HBM4定制底片、数字与非易失存算芯片、CXL/3FS池化系统以及海马体式认知记忆</strong>重构计算基座的硬核工程师。祝你在2026–2035的黄金十年，以系统思维驭技术浪潮，完成属于自己的高杠杆跃迁！
          </p>
        </div>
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
<title>存算一体与AI记忆架构高附加值产业战略白皮书（2026–2035）</title>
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
    parser = argparse.ArgumentParser(description="Compile 16-page CIM & AI Memory Architecture Whitepaper PDF.")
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

    chrome_prof = SCRATCH_DIR / "_chrome_profile_cim_memory"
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
