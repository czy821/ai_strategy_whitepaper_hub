# -*- coding: utf-8 -*-
"""
Build script for the 16-page Multi-Agent R&D, Collaboration, Applications & SUSTech AIM Path Whitepaper:
《多智能体研发、协作与应用高附加值岗位及南科大自动化系统发展路径白皮书（2026–2035）》
"""
import argparse
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import multi_agent_charts as macharts
from styles import CSS

SCRATCH_DIR = Path(__file__).resolve().parent
ROOT_DIR = SCRATCH_DIR.parent
PREVIEW_DIR = ROOT_DIR / "preview_pages"
OUT_HTML = SCRATCH_DIR / "report_multi_agent.html"
DEFAULT_OUT_PDF = ROOT_DIR / "多智能体研发协作与应用高附加值岗位及南科大自动化系统发展路径白皮书_2026.pdf"
OUT_PDF = Path(os.environ.get("WHITEPAPER_OUT_PDF") or DEFAULT_OUT_PDF)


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
        "/usr/bin/google-chrome",
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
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
      <div class="ph-right">多智能体高附加值岗位与南科大自动化系统发展路径白皮书（2026–2035）</div>
    </div>
    """
    footer = f"""
    <div class="page-footer">
      <div>STRATEGIC INTELLIGENCE EDITION · 2026.11 · MULTI-AGENT &amp; SUSTECH AIM PATH</div>
      <div class="pf-num">P.{page_num:02d} / {total_pages:02d}</div>
    </div>
    """
    return header, footer


def build_html() -> str:
    c1 = macharts.svg_ma_radar()
    c2 = macharts.svg_ma_architecture_stack()
    c3 = macharts.svg_ma_salary_benchmarks()
    c4 = macharts.svg_ma_comp_structure_ppp()
    c5 = macharts.svg_cybernetic_ma_bridge()
    c6 = macharts.svg_ma_skill_tree()
    c7 = macharts.svg_ma_labs_heatmap()
    c8 = macharts.svg_sustech_ma_gantt()
    c9 = macharts.svg_pid_inner_drive()
    c10 = macharts.svg_ma_blue_ocean_bubble()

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
          <span>STRATEGIC RESEARCH WHITEPAPER // MULTI-AGENT &amp; CYBERNETIC PATH</span>
          <span class="cover-pill">FOR SUSTECH AIM UNDERGRADS · 2026.11</span>
        </div>

        <div class="cover-hero">
          <div class="cover-kicker">MULTI-AGENT R&amp;D · COLLABORATION INFRA · HIGH-VALUE ROLES · SUSTECH AIM ROADMAP</div>
          <h1 class="cover-title">
            多智能体研发、协作与应用<br/>
            <span class="hl">高附加值岗位全景</span>与<br/>
            南科大自动化系统发展路径白皮书
          </h1>
          <p class="cover-subtitle">
            深度穿透 2026 多智能体（Multi-Agent）从“Prompt套壳”向“Agentic RL × Harness Runtime × MCP/A2A协议 × 具身多机协同”跃迁的高薪岗位真相，并基于控制论与系统工程同构优势，为南科大自动化（AIM）本科生定制 30 个月硬核成长路径（2026–2035）。
          </p>

          <div class="cover-pillars">
            <div class="cover-pillar">
              <div class="num">PILLAR 01 // 高壁垒产业与技术栈</div>
              <div class="ttl">研发 × 协作 × 闭环应用</div>
              <div class="desc">解构 Agentic RL、LangGraph/Google ADK、MicroVM 沙箱与 MCP/A2A 总线，划清高薪深水区与淘汰红线。</div>
            </div>
            <div class="cover-pillar amber">
              <div class="num">PILLAR 02 // 全球薪酬实证穿透</div>
              <div class="ttl">中美韩三大岗位族真实回报</div>
              <div class="desc">锚定 OpenAI/Anthropic/GDM 与字节/腾讯/阿里/华为 SSP 总包，穿透 RSU、股权与税后 PPP 购买力。</div>
            </div>
            <div class="cover-pillar teal">
              <div class="num">PILLAR 03 // 南科大自动化跃迁路径</div>
              <div class="ttl">控制论 × 30个月图谱</div>
              <div class="desc">激活 AIM×CSE 跨界课表、CLEAR/MARL 早进组、深圳南山 15km 产业带与全球 12 大实验室深造通道。</div>
            </div>
          </div>
        </div>

        <div class="cover-bottom">
          <div class="cover-stats">
            <div class="cover-stat"><div class="v">04</div><div class="l">全栈技术层级</div></div>
            <div class="cover-stat"><div class="v">10</div><div class="l">矢量工程图表</div></div>
            <div class="cover-stat"><div class="v">12+</div><div class="l">全球顶尖实验室</div></div>
            <div class="cover-stat"><div class="v">2035</div><div class="l">十年职业视窗</div></div>
          </div>
          <div class="cover-sign">
            <div><strong style="color:#FFFFFF;">面向读者：</strong>南科大自动化与智能制造学院 (AIM)</div>
            <div>发布日期：2026年11月 · 实证数据 · 硬核可执行</div>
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
          <span class="kicker">EXECUTIVE SUMMARY // FROM PROMPT WRAPPERS TO DETERMINISTIC MULTI-AGENT SYSTEMS</span>
          <h1>执行摘要：告别单智能体“调包”，卡位多智能体系统工程深水区</h1>
        </div>
        <div class="tag">战略核心总览</div>
      </div>

      <div class="thesis-box">
        <strong>核心战略判断：</strong>2026 年的多智能体赛道已发生剧烈分化。只会用开源框架拼装工作流的“浅层应用开发”正在快速商品化与内卷化；真正具备百万级年包溢价的，是解决<strong>长程确定性（Harness Engineering）、大规模安全隔离（Sandbox）、异构协议协同（MCP/A2A）、多轮环境强化学习（Agentic RL）</strong>以及<strong>多机具身集群调度（Fleet/Swarm MAPF）</strong>的系统工程师与研究员。对于<strong>南科大自动化（AIM）本科生</strong>而言，“反馈闭环、状态估计、最优化与协同控制”正是多智能体防退化治理与具身集群最稀缺的底层母语。
      </div>

      <div class="grid-4" style="margin:2.2mm 0;">
        <div class="kpi-box">
          <div class="kpi-val">$7.8B→50B+</div>
          <div class="kpi-lbl">全球Agent市场跃迁</div>
          <div class="kpi-sub">65%-72%大型企业已部署Agent工作流，但规模化多智能体仅18%-25%，治理缺口巨大</div>
        </div>
        <div class="kpi-box amber">
          <div class="kpi-val">$605K–1.47M</div>
          <div class="kpi-lbl">美前沿Lab总包中位带</div>
          <div class="kpi-sub">OpenAI/Anthropic研发岗居塔尖；国内Agent Infra SSP达60–110万RMB</div>
        </div>
        <div class="kpi-box teal">
          <div class="kpi-val">MCP + A2A</div>
          <div class="kpi-lbl">双核心互操作标准确立</div>
          <div class="kpi-sub">MCP统一工具挂载，A2A打通跨框架协作，LangGraph/ADK收敛企业运行时</div>
        </div>
        <div class="kpi-box navy">
          <div class="kpi-val">30 个月</div>
          <div class="kpi-lbl">南科大AIM系统跃迁窗</div>
          <div class="kpi-sub">大二下至大四：AIM控制底座×CSE分布式×南山具身/Infra实习，实现毕业即顶级卡位</div>
        </div>
      </div>

      <h2 class="blue">全书五章结构与行动指南导航</h2>
      <div class="card" style="padding:2.4mm 3.8mm;">
        <div class="toc-item">
          <div class="toc-num">CH.01</div>
          <div>
            <div class="toc-title">多智能体（Multi-Agent）产业格局、四层技术栈与高附加值岗位实证</div>
            <div class="toc-sub">三国竞合雷达、MCP/A2A/LangGraph/ADK全栈架构、研发/协作/应用红黑榜、中美韩薪酬结构与PPP穿透</div>
          </div>
          <div class="toc-pg">P.03 – P.07</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">CH.02</div>
          <div>
            <div class="toc-title">自动化控制论降维打击 × 南科大AIM跨界课表与硬核自学圣经</div>
            <div class="toc-sub">控制论与多智能体同构映射、L0→L3能力树、AIM×CSE选课矩阵、世界名校神课、必读标准论文与L1→L4开源靶场</div>
          </div>
          <div class="toc-pg">P.08 – P.10</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">CH.03</div>
          <div>
            <div class="toc-title">全球多智能体与协同系统顶尖名校与实验室全景调研（美/欧/中/韩）</div>
            <div class="toc-sub">Stanford/CMU/MIT/Berkeley/ETH深度拆解、清华/PKU-MASI/南科大/KAIST/SNU矩阵与12大实验室五维热力对比</div>
          </div>
          <div class="toc-pg">P.11 – P.12</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">CH.04</div>
          <div>
            <div class="toc-title">南科大自动化本科生系统发展路径：四大杠杆、30个月作战图与PID自驱闭环</div>
            <div class="toc-sub">盘活深圳南山15km硬科技走廊、三大岗位禀赋决策表、6学期四线并行甘特图、PID+卡尔曼抗焦虑闭环执行系统</div>
          </div>
          <div class="toc-pg">P.13 – P.15</div>
        </div>
        <div class="toc-item" style="border-bottom:none;">
          <div class="toc-num">CH.05</div>
          <div>
            <div class="toc-title">2026–2035 多智能体五大高壁垒蓝海赛道与南科大人个体终极跃迁路线</div>
            <div class="toc-sub">2035 TAM气泡图（Runtime沙箱/Agentic RL/具身Fleet/A2A金融/AI Scientist）与本科→科研/工业十年跃迁宣言</div>
          </div>
          <div class="toc-pg">P.16</div>
        </div>
      </div>

      <div class="grid-2" style="margin-top:2.2mm;">
        <div class="card card-accent-us">
          <h3>为什么“多智能体协同”比单智能体更需要系统工程？</h3>
          <p class="small">单次对话容忍偶尔幻觉，但企业级多智能体工作流若在 10 个串行步骤中每步准确率 90%，端到端成功率将跌至 34.9%（误差级联放大）。因此，工业界愿为能构建<strong>状态回滚、权限沙箱、多Agent共识纠偏与可验证奖励（RL）</strong>的工程师支付 2–3 倍溢价。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>为什么“南科大自动化”是隐形王牌背景？</h3>
          <p class="small">纯 CS 本科生擅长刷题与前端/CRUD，却普遍缺乏<strong>系统动力学、鲁棒控制、分布式博弈、硬件实时约束（ROS2/DDS）</strong>训练。当多智能体走向长程防退化治理与多机器人集群（Swarm/Fleet）时，自动化科班的“闭环建模直觉”正是破局关键。</p>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 3: CH1 PART 1 - MACRO LANDSCAPE & CHART 1 ====================
    h, f = page_chrome("CHAPTER 01", "多智能体产业范式转移与中美韩竞合全景", 3)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 01 // PARADIGM SHIFT &amp; GLOBAL MULTI-AGENT LANDSCAPE</span>
          <h1>从“对话助手”到“自主组织”：2026 全球多智能体产业格局全景</h1>
        </div>
        <div class="tag">宏观产业与格局</div>
      </div>

      <p>2026 年，全球 AI 产业重心已由单纯比拼基座参数转向<strong>多智能体协同执行（Multi-Agent Orchestration）</strong>与<strong>智能体基础设施（Agent Infra）</strong>。全球 Agent 市场已跨过 78 亿美元门槛并向 500 亿美元以上规模加速演进；65%–72% 的大型企业已运行试点或生产级 Agent 工作流，但真正跑通跨部门规模化多智能体协同的企业仅占 <strong>18%–25%</strong>——这一巨大的“工程治理鸿沟”正是当前高附加值岗位的核心来源。</p>

      <div class="chart-wrap">
        {c1}
      </div>

      <h2 class="blue">中美韩三国多智能体高附加值产业链非对称分工</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:13%;">国家/战略定位</th>
            <th style="width:29%;">研发层：Agentic RL与基础推理</th>
            <th style="width:29%;">协作层：协议标准与Agent Infra</th>
            <th style="width:29%;">应用闭环层：软件、科研与具身集群</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="badge b-us">美国 US</span><br/><strong>协议定义与闭源塔尖</strong></td>
            <td>OpenAI、Anthropic、Google DeepMind 领跑多轮工具使用强化学习（SWE-RL/Agentic RL）与长程自我纠错。</td>
            <td>主导全球互操作标准：Anthropic 发起并交由 Linux 基金会托管的 <strong>MCP</strong>、跨框架 <strong>A2A</strong> 协议、<strong>LangGraph / Google ADK / OpenAI Agents SDK</strong>。</td>
            <td>高客单价企业 SaaS 闭环：Claude Code / Devin 式自主 SDLC、Stanford Virtual Lab 式多智能体生物医药研发。</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">中国 CN</span><br/><strong>极致降本与场景规模化</strong></td>
            <td>DeepSeek、阿里通义、字节 Seed、Kimi 以开源权重与超低推理成本打破长程多Agent交互的 Token 经济性死锁。</td>
            <td>字节 Coze/Agent Infra、腾讯混元 AgentRuntime/WorkBuddy、阿里钉钉 Team Agent/QoderWake 大规模落地百万并发沙箱与网关。</td>
            <td><strong>全球最丰富的物理与电商/工业闭环：</strong>华为昇腾工业 Agent、深圳人形与仓储 AMR 多机协同调度（Fleet/Swarm）全球领先。</td>
          </tr>
          <tr>
            <td><span class="badge b-kr">韩国 KR</span><br/><strong>财阀制造与主权全栈</strong></td>
            <td>MSIT 主导 LG AI（EXAONE）、Upstage、SKT 竞逐主权大模型，强调制造业与韩语垂直领域 Agent 推理。</td>
            <td>依托 Naver Cloud 与 SKT 构建国家级安全合规智算与企业私有化 Agent 运行时底座。</td>
            <td>聚焦半导体良率诊断多智能体、现代/波士顿动力/三星工厂多机器人产线协同（Team Korea 闭环）。</td>
          </tr>
        </tbody>
      </table>

      <div class="thesis-box amber" style="margin-top:1.2mm;">
        <strong>产业链价值锚定：</strong>随着开源基座推理成本下降 5–30 倍，多智能体每一次复杂任务动辄消耗数百万 Token 并调用数十次外部环境（Shell、浏览器、数据库、真机接口）。<strong>价值利润率正迅速向“决定 Agent 能否可靠交付结果”的 RL 训练环境、运行时驱动引擎（Harness）与物理集群调度层集中。</strong>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 4: CH1 PART 2 - 4-LAYER TECH STACK & PROTOCOLS ====================
    h, f = page_chrome("CHAPTER 01", "多智能体四层技术栈与核心协作协议", 4)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">TECHNICAL ARCHITECTURE // PROTOCOLS, RUNTIMES &amp; EVALUATION BENCHMARKS</span>
          <h1>多智能体四层全栈技术架构：协议收敛、运行时治理与可验证评测</h1>
        </div>
        <div class="tag">硬核技术架构</div>
      </div>

      <p>2026 年多智能体工程已告别早期碎片化的玩具脚本，收敛为清晰的四层生产级架构。理解每一层的核心开源组件、协议标准与评测基准，是区分“调包新手”与“高薪架构师”的分水岭。</p>

      <div class="chart-wrap">
        {c2}
      </div>

      <h2 class="blue">生产级多智能体框架、协议与评测基准选型矩阵 (2026)</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:18%;">技术组件 / 协议</th>
            <th style="width:14%;">层级定位</th>
            <th style="width:36%;">核心技术机制与解决的工程痛点</th>
            <th style="width:32%;">高薪岗位考察重点与自动化切入点</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>MCP</strong><br/><span class="small">(Model Context Protocol)</span></td>
            <td><span class="badge b-kr">L2 工具总线</span></td>
            <td>由 Anthropic 开源并交由 Linux 基金会托管的统一上下文协议，彻底取代 N×M 定制胶水代码，实现工具、数据库与本地文件系统的安全标准化挂载。</td>
            <td>企业级 <strong>MCP Server 网关设计</strong>、权限粒度隔离（Auth Gateway）、高并发工具调用限流与熔断。</td>
          </tr>
          <tr>
            <td><strong>A2A</strong><br/><span class="small">(Agent-to-Agent)</span></td>
            <td><span class="badge b-kr">L2 跨体协作</span></td>
            <td>解决异构框架互操作难题：让 LangGraph 财务 Agent 与 CrewAI/ADK 供应链 Agent 发现彼此能力卡片（Agent Card）、委派子任务并安全同步状态。</td>
            <td><strong>多智能体任务路由、协商博弈与死锁检测</strong>（自动化图论/分布式一致性理论直接迁移）。</td>
          </tr>
          <tr>
            <td><strong>LangGraph /<br/>Google ADK / MS AF</strong></td>
            <td><span class="badge b-us">L3 编排运行时</span></td>
            <td><strong>LangGraph</strong> 以强类型状态图支持循环回溯与 Time-Travel 调试；<strong>Google ADK</strong> 支持 Python/TS/Go/Java 多语言与顺序/并行/循环确定性节点；微软将 AutoGen 并入 <strong>Microsoft Agent Framework</strong> 主打企业级线程状态。</td>
            <td><strong>Harness Engineering（驱动引擎）</strong>：确定性状态机编排、长程上下文防退化（Anti-Rot）与异步中断恢复。</td>
          </tr>
          <tr>
            <td><strong>MicroVM Sandbox &amp;<br/>Memory/KV Pool</strong></td>
            <td><span class="badge b-navy">L3/L1 基础设施</span></td>
            <td>支持数千个 Agent 并行写代码、执行终端指令的 Firecracker/gVisor 毫秒级安全沙箱；配合 3FS/Mooncake/LMCache 实现超长历史前缀 KV Cache 跨轮复用。</td>
            <td><strong>高并发沙箱调度、资源隔离、冷启动优化</strong>与分布式长短期记忆存储架构（大厂 Agent Infra 核心）。</td>
          </tr>
          <tr>
            <td><strong>SWE-bench Pro /<br/>Tau-bench / OSWorld</strong></td>
            <td><span class="badge b-cn">L4 评测与RL环境</span></td>
            <td><strong>SWE-bench Verified/Pro</strong> 测真实代码库修补与隐藏单测通过率；<strong>Tau-bench</strong> 测金融/零售多轮规则状态一致性；<strong>OSWorld / GAIA</strong> 测跨桌面 GUI 与多模态复杂任务。</td>
            <td>构建自动化 <strong>Eval Pipeline 与可验证奖励环境（Gym）</strong>，将离散评测转化为 Agentic RL 训练信号。</td>
          </tr>
        </tbody>
      </table>

      <div class="thesis-box" style="margin-top:2mm;">
        <strong>架构师洞察：</strong>2026 年企业生产化落地的核心分水岭在于 <strong>L2/L3 的确定性治理</strong>——当 10 个 Agent 协作执行跨系统操作时，唯有通过强类型状态图、微虚机沙箱隔离与可回滚事务边界，才能将端到端成功率从演示级（35%）拉升至生产级（95%+）。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 5: CH1 PART 3 - THREE HIGH-VALUE TRACKS VS淘汰区 ====================
    h, f = page_chrome("CHAPTER 01", "高附加值三大方向与岗位红黑榜", 5)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">HIGH-VALUE ROLE TAXONOMY // R&amp;D, COLLABORATION INFRA &amp; CLOSED-LOOP APPS</span>
          <h1>高附加值岗位深水区：研发、协作与闭环应用拆解（含红黑榜）</h1>
        </div>
        <div class="tag">岗位深度拆解</div>
      </div>

      <p>并非所有“挂名 Agent”的岗位都有高溢价。2026 年招聘市场呈现出极端的<strong>“沙漏型分化”</strong>：顶层系统基础设施与强化学习算法一将难求，而底层简单拼接 Coze/Dify 工作流的岗位薪资迅速回落。以下拆解真正具备高护城河的三大高附加值主战场：</p>

      <div class="grid-3">
        <div class="card card-accent-us">
          <h3>方向一：多智能体核心研发<br/><span class="badge b-us">Agentic RL &amp; 算法前沿</span></h3>
          <ul class="clean small">
            <li><strong>核心使命：</strong>通过<strong>环境强化学习（Agentic RL / SWE-RL）</strong>与多智能体自博弈，让模型学会在工具报错后自主回溯、规划分工与长程推理。</li>
            <li><strong>关键技术栈：</strong>GRPO/PPO 变体在长程稀疏奖励下的信用分配（Credit Assignment）、多轮轨迹合成数据（Trajectory Synthesis）、多智能体 MARL 与非平稳环境稳定训练。</li>
            <li><strong>高薪典型职衔：</strong>Agentic RL Research Scientist、Post-Training / Reasoning Researcher、Multi-Agent Planning 算法专家。</li>
          </ul>
        </div>
        <div class="card card-accent-cn">
          <h3>方向二：协作引擎与基础设施<br/><span class="badge b-cn">Agent Infra &amp; Harness</span></h3>
          <ul class="clean small">
            <li><strong>核心使命：</strong>打造支撑百万级 Agent 安全、低延迟、低幻觉协同运转的“操作系统级”底座（字节、腾讯、阿里争夺最猛赛道）。</li>
            <li><strong>关键技术栈：</strong><strong>Harness Engine</strong>（驱动与防退化治理）、大规模 <strong>Sandbox</strong> 容器/微虚机池、<strong>MCP Tool 网关</strong>、全链路 <strong>Auth 与安全审计</strong>、多级长记忆（Memory &amp; RAG）一致性架构。</li>
            <li><strong>高薪典型职衔：</strong>AgentRuntime 研发负责人、Harness Engineer、Multi-Agent 协同架构师、Agent Infra 平台专家。</li>
          </ul>
        </div>
        <div class="card card-accent-kr">
          <h3>方向三：高壁垒协同应用闭环<br/><span class="badge b-kr">具身Swarm / 行业闭环</span></h3>
          <ul class="clean small">
            <li><strong>核心使命：</strong>将多智能体嵌入<strong>物理世界或高价值严肃行业</strong>，承担端到端结果责任（从数字空间走向工厂、仓库、科研与代码库）。</li>
            <li><strong>关键技术栈：</strong><strong>具身多机 Fleet Orchestration / MAPF</strong>（多机器人路径规划、碰撞规避与 VLA 融合）、软件工程自动闭环（SDLC）、Virtual Lab 科研协同、跨系统状态事务回滚。</li>
            <li><strong>高薪典型职衔：</strong>Embodied Swarm/Fleet Architect、AI Scientist 平台负责人、企业级多智能体系统架构师。</li>
          </ul>
        </div>
      </div>

      <h2 style="margin-top:2.8mm;">2026 多智能体就业市场“高壁垒高薪区 vs 快速淘汰区”红黑榜</h2>
      <table>
        <thead>
          <tr>
            <th style="width:16%;">岗位层级</th>
            <th style="width:28%;">典型工作内容</th>
            <th style="width:26%;">可替代性与护城河评估</th>
            <th style="width:30%;">代表企业与 2026 薪酬/前景走势</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="badge b-us">红榜 · 塔尖</span><br/><strong>Agentic RL /<br/>多智体算法专家</strong></td>
            <td>构建代码/终端/科研多步 RL 环境，设计可验证奖励函数与多 Agent 协作博弈机制，突破 SWE-bench/OSWorld 上限。</td>
            <td><strong>护城河极深</strong>：同时要求懂 RL 数学收敛、分布式异步采样与真实系统环境构建，人才极度稀缺。</td>
            <td>OpenAI / Anthropic / Google DeepMind / 字节 Top Seed / 腾讯混元 / 阿里通义；中美均处薪酬金字塔顶端。</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">红榜 · 刚需</span><br/><strong>Agent Infra /<br/>Harness &amp; 沙箱</strong></td>
            <td>设计高并发 MicroVM 沙箱、MCP 网关、A2A 状态总线、Anti-Rot 防退化治理与自动化评测平台。</td>
            <td><strong>护城河深且抗周期</strong>：大模型越强大，企业越需要确定性运行时与安全隔离，越老越吃香。</td>
            <td>字节 Coze/商业化 Infra、腾讯 AgentRuntime、阿里云、华为昇腾、Anthropic/Google/LangChain；国内 SSP 60–110万+。</td>
          </tr>
          <tr>
            <td><span class="badge b-kr">红榜 · 蓝海</span><br/><strong>具身多机协同 /<br/>Fleet &amp; Swarm</strong></td>
            <td>融合 VLA 与分布式 MAPF/DDS，调度数十至上千台 AMR/人形/无人机协同作业并实现 Sim2Real 闭环。</td>
            <td><strong>自动化本命护城河</strong>：纯 CS 极难跨过控制论、物理约束与实时通信门槛，深圳本地需求井喷。</td>
            <td>大疆、华为具身、腾讯 Robotics X、逐际动力、智元、Figure AI / Amazon Robotics / KUKA；长期稀缺。</td>
          </tr>
          <tr>
            <td><span class="badge b-slate">黑榜 · 慎入</span><br/><strong>浅层 Prompt 编排 /<br/>低代码套壳应用</strong></td>
            <td>仅用现成 UI 拖拽工作流、写固定 Prompt 模板、调第三方 API 做简单客服或营销文案生成器。</td>
            <td><strong>极高淘汰风险</strong>：基座模型原生工具调用与低代码平台快速吞噬中间层，无系统壁垒。</td>
            <td>中小外包与传统业务辅助岗；2026 年起薪资向普通初级 CRUD 收敛，易被 AI 自身替代。</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 6: CH1 PART 4 - SALARY BENCHMARKS & CHART 3 ====================
    h, f = page_chrome("CHAPTER 01", "全球高附加值岗位画像与中美薪酬实证对标", 6)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">COMPENSATION BENCHMARKS // LEVELS.FYI &amp; 2026 RECRUITING ANCHORS</span>
          <h1>中美韩多智能体高附加值岗位总包实证对标（2026 基准）</h1>
        </div>
        <div class="tag">全球薪酬实证</div>
      </div>

      <p>基于 <strong>Levels.fyi</strong> 认证数据及 2026 年中国一线大厂 SSP / 顶尖人才计划（字节 Top Seed、腾讯青云、阿里 T-star）与具身机器人招聘锚点，下表按<strong>三大高附加值岗位族 × 三个职级梯队</strong>呈现税前总包（Total Compensation，含 Base + Bonus + 归属期权/RSU，汇率按 1 USD = 7.2 CNY = 1,400 KRW）。</p>

      <div class="chart-wrap">
        {c3}
      </div>

      <h2 class="blue">全球代表性实验室与大厂多智能体岗位真实薪酬锚点 (2026)</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:21%;">标杆机构 / 企业</th>
            <th style="width:24%;">核心多智能体对应岗位</th>
            <th style="width:27%;">2026 实证总包范围 (TC)</th>
            <th style="width:28%;">结构特征与录取硬门槛</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="badge b-us">US</span> <strong>OpenAI / Anthropic</strong></td>
            <td>Applied AI (Agents) SWE /<br/>Agentic RL Research Scientist</td>
            <td><strong>$605K – $760K</strong> (SWE中位)<br/><strong>$818K – $1.47M+</strong> (L4/L5研究)<br/>Staff 级可达 <strong>$1.1M – $2.3M+</strong></td>
            <td>约 64% 来自高估值股权/PPU；极度看重顶会一作、复杂编码 Agent 系统构建或开源高星项目贡献。</td>
          </tr>
          <tr>
            <td><span class="badge b-us">US</span> <strong>Google DeepMind</strong></td>
            <td>AI/ML Engineer (ADK/A2A) /<br/>Research Scientist</td>
            <td><strong>$240K</strong> (MLE总中位) · L5/L6 <strong>$355K–$583K+</strong>；研究员中位 <strong>$440K</strong> (L6达 <strong>$587K+</strong>)</td>
            <td>现金+二级市场股票流动性极高；偏重分布式系统、图工作流架构、对齐安全与多智能体推理。</td>
          </tr>
          <tr>
            <td><span class="badge b-us">US</span> <strong>北美具身集群/Fleet</strong></td>
            <td>Multi-Agent / Robot Learning /<br/>Fleet Orchestration Lead</td>
            <td>初级 <strong>$130K–$185K</strong> · 中级 <strong>$180K–$250K</strong> · Senior Lead <strong>$240K–$350K+</strong> (Principal $400K–$700K+)</td>
            <td>重点考察 <strong>C++/Python + ROS2/DDS + Sim2Real</strong> 经验，自动化与机器人强工程背景最受青睐。</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">CN</span> <strong>字节跳动 ByteDance</strong></td>
            <td>美国岗 AI/ML vs 国内 Agent Infra /<br/>商业化多智能体协同架构</td>
            <td>美国岗 <strong>$340K–$554K+</strong> (Principal $1.18M+)；国内资深 Agent Infra <strong>60–110万 RMB</strong>，Top Seed <strong>100–200万+</strong></td>
            <td>国内 JD 明确聚焦<strong>大规模 Sandbox、Company Tool 网关、Auth 体系与自动评估平台</strong>。</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">CN</span> <strong>腾讯 / 阿里 / 华为</strong></td>
            <td>AgentRuntime 负责人 / Harness Engineer /<br/>钉钉 Team Agent / 昇腾工业智能体</td>
            <td>普通中级 <strong>35–60万 RMB</strong>；资深/SSP <strong>60–110万 RMB</strong>；青云/T-star/天才少年 <strong>100–200万+ RMB</strong></td>
            <td>传统常规研发天花板压在 40 万内卷，而具备 <strong>Harness 防退化治理或底层算存协同</strong>的 Agent 人才溢价翻倍。</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 7: CH1 PART 5 - COMP STRUCTURE, PPP & JD PENETRATION ====================
    h, f = page_chrome("CHAPTER 01", "薪酬结构、PPP校正与大厂JD能力穿透", 7)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">COMPENSATION PENETRATION // EQUITY VS CASH &amp; REAL PURCHASING POWER</span>
          <h1>薪酬结构穿透、税后 PPP 购买力校正与大厂核心 JD 解码</h1>
        </div>
        <div class="tag">PPP与JD穿透</div>
      </div>

      <p>名义美元数字往往具有欺骗性。通过将美国前沿实验室、硅谷大厂、中国头部 Agent Infra 团队与韩国 AI 研究院的薪酬拆解为<strong>“固定底薪 + 绩效奖金 + 股权期权”</strong>，并结合经合组织（OECD）购买力平价（PPP）、边际税率与核心科技区居住成本进行校准，我们发现深圳/北京顶尖 Agent Infra 与具身协同岗的<strong>实际生活质量购买力已达硅谷的 67%–71%</strong>。</p>

      <div class="chart-wrap">
        {c4}
      </div>

      <h2 class="blue">2026 国内四大厂 Agent Infra &amp; 多智能体高薪 JD 核心考察点穿透</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:15%;">代表大厂与阵地</th>
            <th style="width:24%;">核心系统 / 产品矩阵</th>
            <th style="width:33%;">高薪岗位 JD 高频硬核要求</th>
            <th style="width:28%;">对南科大本科生的准备启示</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="badge b-cn">字节跳动</span><br/>Coze / 商业化</td>
            <td>扣子（Coze）生态、商业化 GenAI、火山引擎 Agent 平台</td>
            <td>大规模并发 <strong>Sandbox 沙箱</strong>调度、公司级 <strong>Tool 网关</strong>、全链路 <strong>Agent Auth</strong> 鉴权、多智能体编排与自动评测集。</td>
            <td>大二大三务必写过<strong>容器/微虚机沙箱、异步高并发网关</strong>与权限模型，而非仅停留在调 API。</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">腾讯</span><br/>混元 / 腾讯云</td>
            <td>混元 AI Agent、WorkBuddy 桌面智能体、腾讯云 AgentRuntime</td>
            <td><strong>AgentRuntime 研发</strong>与 <strong>Harness Engineer</strong>：沙箱隔离、工具调用链路、记忆技能管理、网络治理与确定性恢复。</td>
            <td>深度对齐南科大 <strong>OS + 计算机网络 + 自动化控制状态机</strong>知识结构，是绝佳目标阵地。</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">阿里巴巴</span><br/>通义 / 钉钉 / 云</td>
            <td>钉钉 Team Agent、QoderWake、Agentar 数字员工平台</td>
            <td>多智能体协同编排、大规模 RAG 向量检索与图谱融合、复杂企业 SOP 下的<strong>防退化治理（Anti-Rot Governance）</strong>。</td>
            <td>用控制论“稳态与抗漂移”视角切入长程多智能体记忆防退化，形成差异化面试亮点。</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">华为</span><br/>2012 / 昇腾 / 具身</td>
            <td>盘古大模型、昇腾 Ascend 算力底座、工业与具身智能体</td>
            <td>底层异构算力调度 + 分布式集群 + 上层多智能体/具身控制<strong>垂直一体化联合优化</strong>，强 C++/嵌入式与硬件协同。</td>
            <td>发挥自动化“硬件+控制+系统”全栈基因，深圳坂田/南山近水楼台，最适合日常实习切入。</td>
          </tr>
        </tbody>
      </table>

      <div class="thesis-box" style="margin-top:1.4mm;">
        <strong>选赛道核心结论：</strong>若追求绝对名义财富上限与全球顶尖生态，路径指向<strong>美国前沿 Lab（Agentic RL / Infra）</strong>；若追求高确定性、高 PPP 购买力与软硬结合爆发力，<strong>深圳/北京/杭州的 Agent Infra 与具身多机协同</strong>是 2026–2030 年 ROI 极高的主场。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 8: CH2 PART 1 - CYBERNETIC ADVANTAGE ====================
    h, f = page_chrome("CHAPTER 02", "控制论降维打击：南科大自动化(AIM)的底层优势", 8)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 02 // THE CYBERNETIC ADVANTAGE OF SUSTECH AUTOMATION (AIM)</span>
          <h1>破除“非CS焦虑”：为什么控制论是高壁垒多智能体系统的底层母语？</h1>
        </div>
        <div class="tag">控制论降维打击</div>
      </div>

      <p>许多南科大自动化与智能制造学院（AIM）大二同学面对多智能体浪潮时常产生焦虑：“我既不是纯 CS 出身，也没有刷完几百道算法竞赛题，和计算机系同学竞争 Agent 岗位有胜算吗？”答案是：<strong>在浅层应用层你没有优势，但在高附加值的“多智能体协同控制、防退化治理与具身集群”深水区，自动化科班拥有天然的底层同构优势。</strong></p>

      <div class="chart-wrap">
        {c5}
      </div>

      <h2 class="blue">南科大自动化(AIM) vs 纯软件CS背景在多智能体赛道的核心差异对比</h2>
      <table>
        <thead>
          <tr>
            <th style="width:18%;">核心能力维度</th>
            <th style="width:32%;">纯软件 / 传统 CS 同学常见模式</th>
            <th style="width:32%;">南科大自动化 (AIM) 专属同构武器</th>
            <th style="width:18%;">高薪岗位转化价值</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>多智能体协同逻辑</strong></td>
            <td>习惯用启发式 Prompt 让多个 Agent 自由对话，容易陷入无限循环、死锁或互相附和（Groupthink）。</td>
            <td>精通<strong>图论（Laplacian 矩阵）、分布式一致性（Consensus）与博弈论</strong>，能用数学边界约束多 Agent 收敛。</td>
            <td><span class="badge b-us">A2A协同架构师</span></td>
          </tr>
          <tr>
            <td><strong>长程执行稳定性</strong></td>
            <td>把 Agent 当开环脚本跑，报错了靠人工写一堆 try-except 或加大上下文硬塞，成本与幻觉齐飞。</td>
            <td>天生具备<strong>反馈闭环、状态观测器（Kalman）与模型预测控制（MPC）</strong>直觉，擅长设计“可观测-纠偏-限幅”Harness。</td>
            <td><span class="badge b-cn">Harness Engineer</span></td>
          </tr>
          <tr>
            <td><strong>物理世界与多机调度</strong></td>
            <td>代码停留在纯文本与浏览器沙箱，一旦涉及电机动力学、传感器延迟、实时控制频率（1kHz）便无从下手。</td>
            <td>熟悉<strong>现代控制理论、嵌入式、ROS2/DDS、运动学与碰撞检测</strong>，直接打通“大模型决策 → 多机器人真机执行”。</td>
            <td><span class="badge b-kr">具身Fleet/Swarm</span></td>
          </tr>
          <tr>
            <td><strong>需要主动补齐的短板</strong></td>
            <td>（优势在于 OS、分布式网络、数据库、异步并发与现代工程工具链成熟）</td>
            <td><strong>明确策略：</strong>大二下至大三通过跨选 CSE 核心课，补齐 <strong>OS、网络、并发架构与分布式系统</strong>，成为“控制×系统”双核怪物。</td>
            <td><span class="badge b-navy">双核全栈闭环</span></td>
          </tr>
        </tbody>
      </table>

      <div class="thesis-box amber" style="margin-top:1.2mm;">
        <strong>思维转换公式：</strong>一个现代多智能体系统本质上是一个<strong>“以自然语言与工具调用为控制信号、以状态机与沙箱为被控对象、以评测函数为观测器”的复杂随机反馈控制系统</strong>。不要丢掉你的控制论武器去和 CS 卷纯网页前端，而要用控制论去重构 Agent Runtime 与物理集群！
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 9: CH2 PART 2 - SKILL TREE & SUSTECH CURRICULUM ====================
    h, f = page_chrome("CHAPTER 02", "南科大自动化硬核跨界课表与校内科研锚点", 9)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">SUSTECH AIM CURRICULUM × CSE CROSS-REGISTRATION &amp; LAB ANCHORS</span>
          <h1>南科大 AIM“自动化 + CS系统”双核课表设计与校内科研平台锚点</h1>
        </div>
        <div class="tag">校内课程与实验室</div>
      </div>

      <p>南科大自动化与智能制造学院（AIM，创园 1/9/10 栋）下设控制科学技术中心与设计智造中心，聚焦<strong>控制理论与控制工程、机器人与具身智能、智能系统与人工智能、智能制造与系统工程</strong>四大方向。本科生依托南科大极高的跨院系选课自由度，可精准组装出对标硅谷与国内大厂最高薪岗位的“L0→L3 双核能力树”。</p>

      <div class="chart-wrap">
        {c6}
      </div>

      <h2 class="blue">南科大校内“AIM 主修 + CSE 跨选”黄金课程矩阵与科研切入点</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:16%;">培养模块</th>
            <th style="width:28%;">AIM 本院核心基石课 (保GPA抓手)</th>
            <th style="width:28%;">CSE/EEE 必补系统硬课 (跨界杠杆)</th>
            <th style="width:28%;">对应校内重点实验室与切入方向</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>数理与控制底座<br/>(大一–大二上)</strong></td>
            <td>数学分析/高等代数、概率统计、C程序设计基础、信号与系统、自动控制原理。</td>
            <td>数据结构与算法分析（CS203B）、离散数学（图论与逻辑基础）。</td>
            <td>依托本科生学术导师制，提前阅读学院<strong>全驱系统控制（段广仁院士团队）与多智能体协同（林志赟院士等）</strong>科普与前沿综述。</td>
          </tr>
          <tr>
            <td><strong>系统工程与中间件<br/>(大二下–大二暑)</strong></td>
            <td>现代控制理论、传感器与检测、嵌入式系统与单片机、最优化方法。</td>
            <td><strong>操作系统（OS）</strong>、<strong>计算机网络</strong>、数据库系统、面向对象设计（C++/Java/Python）。</td>
            <td>对接 <strong>CLEAR Lab（张巍教授，控制与学习/足式与移动操作）</strong>、自主无人系统导航与博弈课题组，从仿真环境与数据管线入手。</td>
          </tr>
          <tr>
            <td><strong>智能体协议与RL<br/>(大三上–大三下)</strong></td>
            <td>机器人学基础、人工智能导论、智能无人系统、数字孪生与智能制造。</td>
            <td><strong>机器学习、强化学习、分布式系统、深度学习 / NLP</strong>（研究生可旁听高阶课）。</td>
            <td>参与 CSE 智能系统/演化多智能体与 AIM <strong>华为/大疆/中兴校企联合实验室</strong>项目，直接积累集群控制或 Agent Runtime 代码。</td>
          </tr>
          <tr>
            <td><strong>研究型进阶选修<br/>(大三暑–大四)</strong></td>
            <td>AIM 研究生课程旁听：<strong>多智能体协同控制、分布式优化与博弈、非线性控制</strong>。</td>
            <td>并行与分布式计算、大模型系统优化（LLM Systems / 推理引擎）。</td>
            <td>将大三进组项目升级为大四毕业设计，冲击 NeurIPS / ICLR / ICRA / RSS / IEEE TAC 一作或共一成果。</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-top:2.2mm;">
        <div class="card card-accent-us">
          <h3>选课优先级避坑法则（保GPA与补短板兼得）</h3>
          <p class="small">切忌在大二下一次性堆满 4 门硬核 CS 专业课导致 GPA 崩盘。最优策略是<strong>每学期只精准跨选 1–2 门 CSE 核心课</strong>（如大二下《操作系统》+大三上《分布式系统/RL》），其余硬核训练通过寒暑假 MIT 6.5840 / CMU 课程开源 Lab 补齐。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>早进组“敲门砖”三件套（拒绝空手发邮件）</h3>
          <p class="small">给 AIM/CSE 教授发套磁信时，附带：① <strong>1 页极简学术简历</strong>（标明核心数理与代码课程成绩）；② <strong>1 个你亲手跑通复现的 GitHub 仓库链接</strong>；③ <strong>针对该导师近 1 年某篇论文的 3 行具体改进思考</strong>，回复率可从 10% 跃升至 70%+。</p>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 10: CH2 PART 3 - SELF-STUDY BIBLE & OPEN-SOURCE PROJECTS ====================
    h, f = page_chrome("CHAPTER 02", "多智能体硬核自学圣经：名校神课、文献与开源靶场", 10)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">SELF-STUDY BIBLE // WORLD-CLASS COURSES, SEMINAL PAPERS &amp; L1-L4 PROJECTS</span>
          <h1>多智能体硬核自学圣经：世界级神课、10大必读标准与 L1→L4 靶场</h1>
        </div>
        <div class="tag">自学资源与靶场</div>
      </div>

      <div class="grid-2">
        <div class="card card-accent-us">
          <h3>一、 全球顶级公开课与系统教材（英文一手啃读）</h3>
          <ul class="clean small">
            <li><strong>系统工程底座：</strong>MIT <code>6.5840 (原6.824)</code> 分布式系统（必写 Raft 共识实验，直通多智能体状态一致性与容错）；CMU <code>15-445</code> / UC Berkeley <code>CS162</code> 操作系统与并发控制。</li>
            <li><strong>Multi-Agent 与 RL 前沿：</strong>CMU <strong>AI Agents (Daniel Fried 等)</strong> 公开课（聚焦多智能体规划、分解与通信）；Stanford <strong>CS224R</strong>（深度强化学习）与 Berkeley <strong>CS285 / CS294 Agentic AI</strong> 专题。</li>
            <li><strong>控制与群智基础：</strong>Magnus Egerstedt《Multi-Robot Systems》公开课；LaValle《Planning Algorithms》；Sutton &amp; Barto《Reinforcement Learning》。</li>
          </ul>
        </div>
        <div class="card card-accent-cn">
          <h3>二、 10 大必读标准协议、经典文献与前沿范式</h3>
          <ul class="clean small">
            <li><strong>工程协议规范：</strong><code>MCP 官方架构规范</code>（Tool/Resource/Prompt 原语）、<code>A2A 协议白皮书</code>（Agent Card 与异步任务流）、<code>LangGraph</code> 状态机设计模式。</li>
            <li><strong>演进里程碑论文：</strong><em>ReAct</em>（推理与行动交织）、<em>Generative Agents</em>（Stanford 记忆流与反思）、<em>CAMEL / AutoGen</em>（角色扮演与多智体对话）、<em>MetaGPT</em>（SOP 流水线防幻觉）。</li>
            <li><strong>2025–2026 前沿必读：</strong><em>SWE-RL</em>（面向软件工程的可验证环境强化学习）、<em>Stanford Virtual Lab</em>（人类+多LLM科学家协同）、<em>MAPF / CBS</em>（多智能体无碰撞路径规划综述）。</li>
          </ul>
        </div>
      </div>

      <h2 class="blue" style="margin-top:2.8mm;">三、 L1 → L4 阶梯式 GitHub 硬核实战靶场（每阶段产出可运行 Repo）</h2>
      <table>
        <thead>
          <tr>
            <th style="width:14%;">阶梯等级</th>
            <th style="width:24%;">实战项目名称</th>
            <th style="width:36%;">核心工程架构与硬核验收指标 (Deliverables)</th>
            <th style="width:26%;">直接对标的高薪面试话题</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="badge b-navy">L1 入门筑基</span><br/><strong>2–4 周</strong></td>
            <td><strong>Zero-Framework 异步<br/>MCP Server + 状态机</strong></td>
            <td>不依赖 LangChain 封装，纯 Python <code>asyncio</code> + FastAPI/JSON-RPC 手写支持流式输出、限流熔断与 OAuth 鉴权的 MCP Server，并接入 Git/SQL 工具。</td>
            <td>证明你真正懂底层协议与异步并发，而非“只会调第三方 SDK 的调包侠”。</td>
          </tr>
          <tr>
            <td><span class="badge b-us">L2 协同进阶</span><br/><strong>4–6 周</strong></td>
            <td><strong>带 Time-Travel 的<br/>多Agent代码修复沙箱</strong></td>
            <td>基于 Docker/gVisor 构建隔离沙箱，使用 LangGraph/ADK 编排“Planner + Coder + Verifier”三角色闭环，支持状态快照回滚，在 SWE-bench 子集跑通自动化评测与防死循环熔断。</td>
            <td>直击字节/腾讯 <strong>Harness Engineering 与 Sandbox 研发</strong>核心考察区，可附完整 Eval 曲线。</td>
          </tr>
          <tr>
            <td><span class="badge b-kr">L3 跨界融合</span><br/><strong>6–8 周</strong></td>
            <td><strong>LLM + MAPF 多机<br/>仓储/无人机仿真集群</strong></td>
            <td>在 ROS2 + Gazebo / Isaac Sim 中搭建 8–16 台异构机器人集群：上层用 LLM+A2A 进行自然语言任务拆解与动态重分配，底层用 CBS/MPC 控制律保证零碰撞执行。</td>
            <td>南科大自动化<strong>绝对杀手锏项目</strong>！横跨多智能体决策与控制律，通吃海内外顶级实验室套磁与具身大厂。</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">L4 顶会/开源</span><br/><strong>8–12 周</strong></td>
            <td><strong>Agentic RL 环境训练<br/>或顶级开源社区核心 PR</strong></td>
            <td>基于 <code>verl / OpenRLHF</code> 搭建多轮沙箱环境执行 GRPO 训练提升特定工具链成功率；或向 <code>LangGraph / SGLang / vLLM / OpenHands</code> 提交被合并的核心 PR。</td>
            <td>直接敲开 <strong>OpenAI/字节 Top Seed/美校 Top 10 PhD</strong> 大门的硬通货信用凭证。</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-top:2.2mm;">
        <div class="card card-accent-navy">
          <h3>开源项目工程“验收金标准”（防自嗨自检表）</h3>
          <p class="small">任何放到简历上的 L1–L4 仓库，必须同时具备：① <strong>Architecture Diagram</strong>（清晰状态机与协议数据流图）；② <strong>Reproducible Eval</strong>（定量对比 Baseline 与消融实验指标）；③ <strong>Docker/CI 一键复现</strong>与并发压测报告，让面试官 3 分钟看懂你的系统功底。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>为什么不要花时间刷“低质量多Agent套壳Demo”？</h3>
          <p class="small">用现成 UI 拖几个角色互相对话的“AI 辩论赛/自动写周报”仓库在 GitHub 上已有数十万个，毫无区分度。<strong>真正能让大厂面试官和海外教授眼前一亮的，是沙箱并发指标、Token-Latency 帕累托前沿或 ROS2 多机避障真机视频。</strong></p>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 11: CH3 PART 1 - US & EU TOP LABS ====================
    h, f = page_chrome("CHAPTER 03", "全球多智能体顶尖名校与实验室全景调研（美/欧）", 11)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">GLOBAL ELITE GRADUATE PROGRAMS — UNITED STATES &amp; EUROPE</span>
          <h1>欧美顶尖多智能体、协同系统与强化学习研究生项目深度调研</h1>
        </div>
        <div class="tag">欧美顶尖名校</div>
      </div>

      <p>对于志在冲刺全球塔尖研发岗（$40万–$150万+ 总包）或学术教职的南科大同学，美欧顶尖名校的<strong>AI Agents、MARL、分布式系统与机器人协同实验室</strong>是最高杠杆跳板。注意自动化本科生在选校时切忌只挤纯 CS 申请红海，应充分利用 <strong>ECE / Robotics / Operations Research / Cyber-Physical Systems</strong> 交叉项目实现“降维录取”。</p>

      <table class="compact">
        <thead>
          <tr>
            <th style="width:16%;">顶尖名校 (区域)</th>
            <th style="width:23%;">高匹配度核心学位项目</th>
            <th style="width:31%;">代表性 Multi-Agent 实验室与研究重镇</th>
            <th style="width:30%;">自动化学生申请策略与 ROI 评估</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>CMU<br/>卡内基梅隆</strong><br/><span class="badge b-us">综合协同第一</span></td>
            <td>• <strong>LTI</strong> (语言技术研究所)<br/>• <strong>MLD / CSD</strong> PhD<br/>• <strong>RI</strong> (MSR/MRSD/PhD)<br/>• <strong>MSAII / MCDS</strong></td>
            <td><strong>AI Agents &amp; Multi-Agent 圣地：</strong>Daniel Fried 等领衔多智能体规划、任务分解与通信协议；RI 在多机器人协同导航（MAPF）、Ad-hoc Teamwork 与博弈控制全球独步。</td>
            <td><strong>MSR（研究型机器人硕士）与 LTI</strong> 是黄金接口！自控+ROS2+Agent 组合契合度 100%，全奖 PhD 竞争极烈建议先套暑研。</td>
          </tr>
          <tr>
            <td><strong>Stanford<br/>斯坦福大学</strong><br/><span class="badge b-us">硅谷创业心脏</span></td>
            <td>• <strong>CS PhD / MSCS</strong> (AI Track)<br/>• <strong>EE / AeroAstro</strong> PhD<br/>• <strong>ICME</strong> 计算数学</td>
            <td><strong>SISL (Mykel Kochenderfer)</strong> 专注安全决策与多智能体控制；<strong>James Zou Virtual Lab</strong> 开创多智能体自主科研；<strong>HCI Group</strong> 开创 Generative Agents 社会模拟。</td>
            <td>若冲刺 <strong>SISL / EE 控制方向</strong>，自动化控制论背景比纯 CS 更具差异化优势；地处硅谷，暑期直通 OpenAI/Anthropic 实习。</td>
          </tr>
          <tr>
            <td><strong>UC Berkeley<br/>加州伯克利</strong><br/><span class="badge b-us">Infra与RL双冠</span></td>
            <td>• <strong>EECS PhD / MEng</strong><br/>• <strong>ME (控制与机器人)</strong><br/>• <strong>MS in EECS</strong> (超精锐)</td>
            <td><strong>CHAI (人类兼容AI中心)</strong> 深耕多智能体对齐与未知队友协作（Ad-hoc Teamwork）；<strong>BAIR / Sky Computing Lab</strong> 主导 vLLM、Agentic RL 与分布式智能体运行时。</td>
            <td>自动化同学可重点关注 <strong>EECS 系统/控制组或 ME 机械控制组</strong>转切 BAIR 联合指导，规避纯 AI 池千人独木桥。</td>
          </tr>
          <tr>
            <td><strong>MIT<br/>麻省理工</strong><br/><span class="badge b-us">理论与安全极客</span></td>
            <td>• <strong>EECS PhD</strong> (CSAIL)<br/>• <strong>LIDS</strong> (信息与决策系统)<br/>• <strong>AeroAstro</strong> 自主系统</td>
            <td><strong>CSAIL MLA@CSAIL (Agentic AI Initiative)</strong> 聚焦可扩展多智能体协同与 Agentic Security；<strong>LIDS</strong> 在分布式控制、去中心化博弈与多机安全保障底蕴深厚。</td>
            <td><strong>LIDS</strong> 是自动化与控制理论学生的梦中情院！数理功底扎实+顶会产出是敲门砖，直博全奖覆盖。</td>
          </tr>
          <tr>
            <td><strong>UW / UIUC /<br/>Georgia Tech</strong><br/><span class="badge b-us">高性价比强校</span></td>
            <td>• UW Allen School / ECE<br/>• UIUC <strong>CS / ECE / CSL</strong><br/>• GT <strong>MS Robotics / CS</strong></td>
            <td>UW 擅长开放环境 Agent 与具身推理；UIUC CSL（协调科学实验室）在分布式控制与大模型 Infra 极强；GT IRIM 专注工业集群调度与控制。</td>
            <td><strong>极高性价比梯队！</strong>UIUC/GT 研究型硕士常带 TA/RA 减免学费，对南科大 GPA 3.7+ 英文工科生极其友好。</td>
          </tr>
          <tr>
            <td><strong>ETH Zürich<br/>苏黎世联邦理工</strong><br/><span class="badge b-purple">欧陆天花板</span></td>
            <td>• <strong>MSc Robotics, Systems &amp; Control (RSC)</strong><br/>• MSc CS / EE</td>
            <td><strong>ASL (自动驾驶系统) / IDSC (动态系统与控制)：</strong>全球多智能体协同控制、无人机蜂群（Swarm）与分布式 MPC 最强重镇之一，毗邻 Disney Research 与苏黎世 AI 中心。</td>
            <td><strong>全球学费性价比之王</strong>（约 1500 CHF/年），<strong>RSC 硕士项目</strong>简直是为南科大自动化量身定做，强烈列入主申清单！</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-top:1.8mm;">
        <div class="card card-accent-us">
          <h3>北美“全奖 PhD vs 研究型 MS”财务与风险决策账</h3>
          <p class="small"><strong>美校全奖 PhD：</strong>免学费+$3.8万–$5.2万/年津贴，要求 <strong>GPA 3.75+、TOEFL 105+、至少 1 篇顶会或海外大牛强推</strong>；5–6 年毕业直接进 OpenAI/GDM 核心序列。<strong>自费 MS（CMU MSR/GT/UCSD）：</strong>1.5–2 年成本 55–100 万 RMB（ETH 仅 25–35 万 RMB），可作为转博跳板或靠北美大厂实习+起薪 2 年回本。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>南科大同学的破局捷径：大三暑期海外科研 (Summer Research)</h3>
          <p class="small">美欧 Top 10 PhD 极看重非本土院校学生的“可信推荐信”。大三上期末（2027.11–12）即应携带你的 <strong>L2/L3 GitHub 闭环项目</strong>向上述实验室助理/副教授发英文套磁信，争取 2028 年夏赴美/欧/港校做 10 周暑研——一封 Strong LoR 可将录取胜率放大 3 倍以上。</p>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 12: CH3 PART 2 - CN/KR TOP PROGRAMS & CHART 7 ====================
    h, f = page_chrome("CHAPTER 03", "中韩顶尖项目矩阵与全球12大实验室热力对比", 12)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHINA &amp; SOUTH KOREA PROGRAMS + 12-LAB HEATMAP MATRIX</span>
          <h1>中韩顶尖多智能体项目调研 + 全球 12 大机构五维战力热力矩阵</h1>
        </div>
        <div class="tag">中韩名校与热力图</div>
      </div>

      <p>除欧美名校外，<strong>国内顶尖高校（清华/北大/上交/浙大/南科大本校直博）</strong>以及<strong>韩国顶尖理工院（KAIST/SNU/POSTECH）</strong>提供了极低财务门槛甚至全额奖学金的高质量路径。尤其对倾向于深耕中国产业闭环或将韩国作为跳板衔接欧美/跨国研发的同学而言，精准对比各机构强项至关重要。</p>

      <table class="compact">
        <thead>
          <tr>
            <th style="width:16%;">中韩顶尖机构</th>
            <th style="width:24%;">核心对应硕博项目</th>
            <th style="width:32%;">多智能体与协同系统王牌方向</th>
            <th style="width:28%;">南科大同学申请/保研策略</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>清华大学 /<br/>北京大学</strong><br/><span class="badge b-cn">国内学术双巅</span></td>
            <td>清华计算机/自动化系/交叉院；<br/>北大 <strong>PKU-MASI</strong>（智能学院多智能体与社会智能中心）</td>
            <td>清华深度布局大规模 MARL（如 MAMET）、多智能体任务分配与代码 Agent；<strong>PKU-MASI</strong> 系统研究多智能体控制、通信、合作博弈及大管理模型（LMM）。</td>
            <td>保研夏令营竞争极烈，需<strong>GPA 专业前 5%–10% + 硬核科研一作/实习</strong>；自动化报清华自动化/北大智能院均对口。</td>
          </tr>
          <tr>
            <td><strong>南方科技大学<br/>(本校AIM/CSE)</strong><br/><span class="badge b-kr">近水楼台零内耗</span></td>
            <td>AIM 控制科学与工程直博/硕士；<br/>CSE / 斯发基斯可信研究院</td>
            <td>控制理论与多智能体博弈（段广仁/林志赟院士团队）、机器人感知与控制（张巍 CLEAR Lab）、分布式 AI 与演化群体智能，深度联动华为/大疆/腾讯。</td>
            <td><strong>极强保底与加速选项！</strong>若跟定高产青年 PI，大二进组大四直博发顶会+南山大厂联培，实操产出往往超越外校盲目摸索。</td>
          </tr>
          <tr>
            <td><strong>KAIST / SNU /<br/>POSTECH</strong><br/><span class="badge b-kr">全奖英授高ROI</span></td>
            <td><strong>KAIST GSAI</strong> / Robotics / EE；<br/><strong>SNU IPAI</strong>（AI交叉研究生院）；<br/>POSTECH GSAI / CSE</td>
            <td>KAIST 在深度多智能体 RL（涌现通信）、多机器人协同与自主系统顶会产出居亚洲前列；SNU IPAI 全韩顶尖师资云集，紧密衔接首尔研究院。</td>
            <td><strong>国际生几乎学费全免+月度生活津贴</strong>（覆盖生活，零家庭负担），全英文培养，适合作为欧美冲刺的平行高确定性方案。</td>
          </tr>
        </tbody>
      </table>

      <div class="chart-wrap" style="margin-top:2mm; margin-bottom:2mm;">
        {c7}
      </div>

      <div class="thesis-box" style="margin-top:1.5mm;">
        <strong>选校三维配置法则（主申 × 平行 × 零风险保底）：</strong>① <strong>冲刺层</strong>瞄准 CMU RI/LTI、Stanford SISL、UCB、MIT LIDS 与清华/北大；② <strong>高性价比主力层</strong>锁定 <strong>ETH Zürich RSC</strong>（低学费高声誉）、UIUC/GT/UW 与 <strong>KAIST GSAI/Robotics</strong>（全奖英授）；③ <strong>确定性底盘</strong>依托本校 AIM/CSE 优质导师直博或南山大厂 SSP，确保无论宏观环境如何波动均立于不败之地。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 13: CH4 PART 1 - SUSTECH 4 LEVERAGES & DECISION MATRIX ====================
    h, f = page_chrome("CHAPTER 04", "南科大AIM四大不对称杠杆与赛道决策矩阵", 13)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 04 // ASYMMETRIC LEVERAGE FOR SUSTECH AIM UNDERGRADUATES</span>
          <h1>南科大自动化本科生系统破局：盘活校内制度与深圳南山双重杠杆</h1>
        </div>
        <div class="tag">南科大专属杠杆</div>
      </div>

      <div class="thesis-box amber">
        <strong>致大二起步期同学的第一性认知：</strong>不要被“大二还什么都不会”吓倒。大学前三年真正的分水岭，不是入学时谁多背了几行代码，而是谁能最早识破<strong>“院系资源 × 地缘产业 × 国际学术语言”</strong>的组合杠杆。你所在的南科大自动化与智能制造学院（AIM）+ 深圳南山留仙洞/粤海街道走廊，拥有全国绝大多数 985 工科生都羡慕的稀缺条件。
      </div>

      <h2 class="blue">一、 必须在大二至大三激活的四大“南科大不对称杠杆”</h2>
      <div class="grid-2">
        <div class="card card-accent-navy">
          <h3>杠杆一：打破培养方案围墙，建构“控制+OS/分布式”双核</h3>
          <p class="small">在稳住 AIM 本院控制、信号、嵌入式与机器人核心课 GPA 的同时，利用南科大自由选课制度，<strong>系统跨选 CSE 的操作系统、计算机网络、分布式与强化学习</strong>。面试官看到成绩单上同时有《现代控制理论》A+ 与《Operating Systems / Distributed Systems》A，会立刻认定你是稀缺的“跨界系统型人才”。</p>
        </div>
        <div class="card card-accent-us">
          <h3>杠杆二：大二下提前 18 个月进组，绑定高产青年 PI</h3>
          <p class="small">不要等到大三下才找导师。大二下开学前浏览 AIM、CSE 及斯发基斯研究院主页，锁定 3 位近两年在 NeurIPS/ICLR/ICRA/RSS 活跃的助理/副教授，<strong>带着你做好的 L1 开源小项目（MCP Server 或仿真 Demo）发送 150 字精准英文/中文邮件套磁</strong>。青年 PI 极度需要踏实写代码的本科生。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>杠杆三：收割“深圳南山 15km 硬科技走廊”实习</h3>
          <p class="small">从南科大出发 15–30 分钟即达<strong>腾讯（滨海/前海，混元与 Robotics X）、华为（坂田/南山，昇腾与工业 Agent）、大疆（天空之城）、字节深圳研发中心、逐际动力、优必选</strong>。大三期间利用空余时间做<strong>每周 2–3 天的日常工程实习</strong>，直接把工业级沙箱、真机集群调度写入简历，降维碾压纯刷题学生。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>杠杆四：全英文学术链路直通海外暑研，拒绝低质竞赛内卷</h3>
          <p class="small">远离耗费大量时间却无系统沉淀的水竞赛与背诵式考研内耗。南科大全英文教材与科研环境让你直接能啃 ArXiv 一手论文、给 GitHub 高星开源库（LangGraph / ADK / SGLang / ROS2）提 PR，并在大三暑期直申美欧韩港名校暑研，同时保底清北华五保研与本校直博双保险。</p>
        </div>
      </div>

      <h2 style="margin-top:2.8mm;">二、 多智能体三大高附加值路径：个人禀赋与赛道决策矩阵</h2>
      <table>
        <thead>
          <tr>
            <th style="width:17%;">决策维度</th>
            <th style="width:27%;">路径 1：Agent Infra / Runtime</th>
            <th style="width:28%;">路径 2：具身多机 Fleet / Swarm</th>
            <th style="width:28%;">路径 3：Agentic RL &amp; 算法科研</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>个人兴趣与爽点</strong></td>
            <td>热衷底层系统架构、并发调度、沙箱隔离、协议设计与稳定工程交付；偏沉稳务实。</td>
            <td>享受代码驱动多台机器人在物理世界协同作业，喜欢软硬结合、仿真与真机调参。</td>
            <td>对模型推理极限、强化学习数学收敛与自主演化着迷；乐于高频读论文、跑实验。</td>
          </tr>
          <tr>
            <td><strong>南科大 AIM 契合度</strong></td>
            <td><strong>★★★★☆</strong>（控制闭环思维助益 Harness 治理，需重点补齐 OS/网络/分布式系统）</td>
            <td><strong>★★★★★（天选路径！）</strong>（自控/MAPF/嵌入式/ROS2 全线复用，深圳本地机会断层第一）</td>
            <td><strong>★★★☆☆</strong>（需补强概率优化、RL 与大模型微调栈，适合数学与英语极佳的同学）</td>
          </tr>
          <tr>
            <td><strong>就业确定性与上限</strong></td>
            <td><strong>抗周期最强、岗位基数最大</strong>（字节/腾讯/阿里/微软/Google 核心刚需，SSP 极丰厚）</td>
            <td><strong>壁垒最高、跨界竞争最小</strong>（纯 CS 极难切入，2027–2032 工业与人形爆发主红利）</td>
            <td><strong>顶层薪酬天花板最高</strong>（OpenAI/Seed 百万级，但底层较卷，极度依赖顶会或强实习）</td>
          </tr>
          <tr>
            <td><strong>最优深造匹配</strong></td>
            <td>UC Berkeley Sky / UIUC / CMU / 清华</td>
            <td><strong>CMU RI / ETH RSC</strong> / MIT LIDS / KAIST</td>
            <td>Stanford / CMU LTI / UCB / PKU-MASI / 清华</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 14: CH4 PART 2 - 30-MONTH GANTT & MILESTONES ====================
    h, f = page_chrome("CHAPTER 04", "大二至大四 30 个月系统跃迁作战路线图", 14)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">30-MONTH TACTICAL ROADMAP // SEMESTER-BY-SEMESTER DELIVERABLES (2027–2029)</span>
          <h1>从大二“小白”到顶级 Offer 收割机：30 个月分学期硬核作战图</h1>
        </div>
        <div class="tag">30个月作战图</div>
      </div>

      <p>长期战略若不拆解为<strong>每学期可客观验收的交付物（Deliverables）</strong>，极易沦为空谈。以下 30 个月作战方案严格贴合南科大校历与国内外招生/校招节奏，采用<strong>“GPA 保底线 + 开源建信用 + 科研冲高度 + 实习验成色”</strong>四线并行架构。</p>

      <div class="chart-wrap">
        {c8}
      </div>

      <h2 class="blue">六学期核心作战任务与“可验收硬通货”检查清单</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:14%;">时间窗口</th>
            <th style="width:28%;">课程、英语与 GPA 底线</th>
            <th style="width:32%;">工程靶场、科研与实习核心动作</th>
            <th style="width:26%;">期末硬性验收交付物 (Gate)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>大二下<br/>(2027 春)</strong></td>
            <td>稳住 AIM 核心课 + 跨选 <strong>OS / 数据结构</strong>；GPA 保 3.70+（冲 3.85）。</td>
            <td>完成 L1（手写异步 MCP Server）；阅读 5 篇多智能体经典论文；向 AIM/CSE 3 位青年 PI 发邮件进组。</td>
            <td>1 个完整开源 Repo + 成功进入校内课题组（CLEAR / MARL / 智能系统）。</td>
          </tr>
          <tr>
            <td><strong>大二暑<br/>(2027 夏)</strong></td>
            <td>密集攻克 MIT 6.5840 (Raft 实验) + 计算机网络基础；启动托福首考（目标 102+）。</td>
            <td>完成 L2（带状态回滚的 Docker/gVisor 多 Agent 代码沙箱 + Eval 评测基线）；在组内接手真实子模块代码。</td>
            <td>托福出分 + L2 沙箱工程报告 + 课题组内一次完整组会汇报。</td>
          </tr>
          <tr>
            <td><strong>大三上<br/>(2027 秋)</strong></td>
            <td>修读机器学习、强化学习、现代控制与机器人学；保持 GPA 排名前 15%。</td>
            <td>推进 L3（ROS2/Isaac 多机 MAPF 或大规模沙箱/RL 课题实验）；11–12 月开始准备海内外暑研套磁材料。</td>
            <td>向外部顶会投递合作论文（二作/共一）或向开源社区提交首个核心 PR。</td>
          </tr>
          <tr>
            <td><strong>大三下<br/>(2028 春)</strong></td>
            <td>选修分布式系统 / 博弈协同控制；刷 GRE（如需申美核心项目，目标 325+）。</td>
            <td><strong>激活南山实习杠杆：</strong>在深圳腾讯/华为/字节/具身独角兽做日常工程实习；同步跟进暑研面试拿 Offer。</td>
            <td>1 段硬核大厂/具身日常实习证明 + 锁定 2028 暑期研究或大厂转正实习坑位。</td>
          </tr>
          <tr>
            <td><strong>大三暑<br/>(2028 夏)</strong></td>
            <td>全脱产高强度产出期（无课程压力，全力冲刺科研或工业一线核心系统）。</td>
            <td><strong>分叉二选一冲刺：</strong>① 赴美/欧/韩/港顶尖实验室暑研冲强推与顶会；② 赴字节/腾讯/华为 Agent Infra 实习冲转正 SSP。</td>
            <td><strong>1 封海外大牛强推信 + 一作顶会投稿</strong>，或 <strong>大厂核心部门转正评估 A/S</strong>。</td>
          </tr>
          <tr>
            <td><strong>大四全年<br/>(28秋–29春)</strong></td>
            <td>完成毕业设计（直接将暑研/实习核心问题深化为高质量毕设论文）。</td>
            <td>9–10 月同步推进<strong>国内保研（清北/本校直博）</strong>与<strong>秋招 SSP 收割</strong>；11–12 月递交美欧韩（CMU/ETH/KAIST）正式网申。</td>
            <td>手握“海内外顶级硕博 Offer × 大厂高薪 SSP”多维选择权从容毕业。</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 15: CH4 PART 3 - PID SELF-DRIVE & ANTI-BURNOUT ====================
    h, f = page_chrome("CHAPTER 04", "长期主义工程学：PID 自驱闭环与反内耗协议", 15)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CYBERNETIC SELF-ENGINEERING // PID EXECUTION &amp; KALMAN ANTI-NOISE PROTOCOL</span>
          <h1>长期主义工程学：用控制论对抗焦虑与 FOMO，保持持续跃迁动能</h1>
        </div>
        <div class="tag">PID自驱闭环</div>
      </div>

      <p>多智能体与 AI 技术迭代以月为单位，本科生极易陷入两种病态：一是被社交媒体贩卖焦虑淹没的 <strong>FOMO（错失恐惧症）</strong>，三天换一个框架追热点；二是开环空想导致的<strong>间歇性崩溃与拖延</strong>。作为自动化专业学生，最好的解药就是把你自己建模为一个<strong>负反馈闭环控制系统</strong>。</p>

      <div class="chart-wrap">
        {c9}
      </div>

      <h2 class="blue">可立即执行的四大“抗内耗工程化协议”（本周五即可启动）</h2>
      <div class="grid-2">
        <div class="card card-accent-us">
          <h3>协议一：周五微交付闭环（Proportional 控制）</h3>
          <p class="small">永远不要写“我要学完分布式系统”这种无法反馈的开环计划。每周一设定一个<strong>周五晚 20:00 可客观演示的微交付物</strong>（如“跑通 MCP Server 鉴权单元测试”、“复现一篇论文的 Eval Baseline 并画出对比曲线”）。用最小闭环产生的确定性正反馈，彻底消灭空虚焦虑。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>协议二：双周卡尔曼复盘（Kalman 状态估计）</h3>
          <p class="small">社交媒体上的“同龄人发了 5 篇顶会”属于高方差外部噪声 <em>d(t)</em>。每两周做一次 30 分钟客观复盘：只统计自己的真实观测值（GitHub 有效 Commit、掌握的新系统原语、实验指标提升、GPA 进度），据此更新真实能力状态估计 <em>ŷ(t)</em>，稳态误差自然收敛。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>协议三：积分限幅防饱和（Anti-Windup 体能预算）</h3>
          <p class="small">连续熬夜透支会导致控制器“积分饱和”并在期中周突然宕机。设定刚性物理限幅：<strong>每日睡眠不少于 7 小时，每周 3 次 30 分钟以上有氧或力量训练</strong>。高强度脑力工程（写 C++/Debug 分布式系统/推控制公式）是一场 30 个月的马拉松，稳健的带宽胜过脉冲式爆发。</p>
        </div>
        <div class="card card-accent-navy">
          <h3>协议四：信号与噪声隔离（低通滤波信息源）</h3>
          <p class="small">退订 90% 的“AI 震惊体”自媒体，把信息输入源收束为高信噪比低通滤波器：<strong>官方工程博客（Anthropic/OpenAI/LangGraph/DeepSeek）+ ArXiv CS.AI/CS.RO 每周精读 1–2 篇 + 顶会源码仓库</strong>。当你只看一手代码与论文时，95% 的行业焦虑会自动消失。</p>
        </div>
      </div>

      <div class="thesis-box" style="margin-top:2.2mm;">
        <strong>控制律金句：</strong>焦虑的本质是“对失控结果的开环恐惧”，而行动力来自“对可控误差梯度 <em>e(t) = r(t) − ŷ(t)</em> 的持续消解”。每次把一个模糊的大目标拆成一个 2 小时能写完、能跑通测试的小模块，你就完成了一次完美的负反馈闭环。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 16: CH5 - 2026-2035 BLUE OCEANS & MANIFESTO ====================
    h, f = page_chrome("CHAPTER 05", "2026–2035 五大高壁垒蓝海赛道与终极跃迁路径", 16)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 05 // 2026–2035 MULTI-AGENT BLUE OCEANS &amp; STRATEGIC MANIFESTO</span>
          <h1>未来十年五大高壁垒多智能体蓝海赛道与南科大人跃迁宣言</h1>
        </div>
        <div class="tag">十年蓝海与结语</div>
      </div>

      <p>站在 2026 年末展望 2029 届毕业及至 2035 年的黄金十年职业周期，多智能体将从“单机辅助软件”彻底演进为“数字经济与物理世界的基础调度层”。下图量化了未来十年护城河最高、市场容量（TAM）最大的五大高壁垒蓝海赛道：</p>

      <div class="chart-wrap">
        {c10}
      </div>

      <h2 class="blue">2026–2035 五大蓝海赛道演化特征与南科大自动化人最佳卡位点</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:22%;">高壁垒蓝海赛道</th>
            <th style="width:12%;">2035 TAM</th>
            <th style="width:34%;">未来十年范式演化主线</th>
            <th style="width:32%;">南科大自动化本科生最优卡位点</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>1. 具身多机 Fleet/Swarm</strong></td>
            <td class="mono bold">$115B</td>
            <td>从单台机器人 Demo 走向工厂/港口/仓储千台异构机器人集群协同，VLA 大脑与高频力控/MAPF 小脑深度融合。</td>
            <td><strong>核心主场！</strong>控制理论 + ROS2/DDS + Sim2Real 闭环，深圳南山产业带全球最优。</td>
          </tr>
          <tr>
            <td><strong>2. 企业 Agent Runtime/沙箱</strong></td>
            <td class="mono bold">$95B</td>
            <td>成为新型云原生操作系统：百万并发微虚机沙箱、MCP/A2A 网关、状态持久化、Anti-Rot 防退化审计。</td>
            <td><strong>高确定性高薪入口！</strong>补齐 OS/分布式工程，以控制闭环思维重塑 Harness 引擎。</td>
          </tr>
          <tr>
            <td><strong>3. 跨企业 A2A 金融网络</strong></td>
            <td class="mono bold">$78B</td>
            <td>企业间采购、风控、排产通过加密 A2A 协议自动协商与履约结算，对状态一致性与博弈平衡提出严苛要求。</td>
            <td>利用分布式博弈、最优化与形式化状态校验切入高合规系统架构设计。</td>
          </tr>
          <tr>
            <td><strong>4. Agentic RL 自演化环境</strong></td>
            <td class="mono bold">$68B</td>
            <td>大模型算力重心由预训练转向交互式环境强化学习（RLVR/SWE-RL），真实高保真沙箱环境比单纯标注数据更贵。</td>
            <td>构建高保真物理/系统/代码 Gym 环境，用自动化系统建模能力赋能后训练。</td>
          </tr>
          <tr>
            <td><strong>5. AI Scientist 科研协同</strong></td>
            <td class="mono bold">$54B</td>
            <td>假设生成、代码仿真、自动化实验台（Wet-lab/Robotics）由多智能体闭环协同加速，压缩材料/生医/芯片研发周期。</td>
            <td>衔接实验室自动化设备控制与上层多智能体调度，成为科研基础设施缔造者。</td>
          </tr>
        </tbody>
      </table>

      <div class="card-dark" style="margin-top:1.5mm;">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:1.2mm;">
          <span style="font-size:9.6pt;font-weight:800;color:#F59E0B;">结语：在“多智能体组织大爆发”时代，做不可替代的闭环系统缔造者</span>
          <span class="mono" style="font-size:7.4pt;color:#38BDF8;">SUSTECH AIM · 2026 → 2035</span>
        </div>
        <p class="small" style="margin-bottom:0;color:#E2E8F0;">不要满足于成为调动几个提示词的“应用层操作员”。手握南科大自动化（AIM）的控制论与系统工程基因，向内打通操作系统、分布式沙箱与强化学习，向外借力深圳南山硬科技走廊与全球顶尖实验室，用 30 个月稳健负反馈迭代，去定义下一个十年真正可靠且能驱动物理与数字世界的智能体底座。</p>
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
<title>多智能体研发、协作与应用高附加值岗位及南科大自动化系统发展路径白皮书（2026–2035）</title>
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
    parser = argparse.ArgumentParser(description="Compile 16-page Multi-Agent & SUSTech AIM Path Whitepaper PDF.")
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

    chrome_prof = SCRATCH_DIR / "_chrome_profile_multi_agent"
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
