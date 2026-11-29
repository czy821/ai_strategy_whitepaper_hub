# -*- coding: utf-8 -*-
"""16-Page A4 Executive Whitepaper Builder, Overflow Auditor & Playwright PDF Compiler."""

import os
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
from styles import CSS
from charts import (
    svg_cover_convergence,
    svg_market_trajectory,
    svg_multi_agent_stack,
    svg_humanoid_shipments_2026,
    svg_supply_chain_profit_pool,
    svg_dual_system_architecture,
    svg_convergence_roi_matrix,
    svg_shenzhen_robot_valley,
    svg_sustech_4yr_gantt,
    svg_compensation_trajectory,
)

HUB_DIR = Path("/home/antigravity/ai_strategy_whitepaper_hub")
OUT_HTML = HUB_DIR / "scripts" / "whitepaper_2026.html"
OUT_PDF = Path("/home/antigravity/数字多智能体与物理具身智能产业调研及南科大自动化成长战略白皮书_2026.pdf")
PREVIEW_DIR = HUB_DIR / "scripts" / "preview_pages"


def wrap_page(page_num: int, total: int, badge: str, section: str, body_html: str) -> str:
    return f"""
    <section class="page" data-page="{page_num}">
      <header class="page-header">
        <div class="ph-left">
          <span class="ph-badge">{badge}</span>
          <span class="ph-section">{section}</span>
        </div>
        <div class="ph-right">数字多智能体 × 物理具身智能 · 南科大自动化成长战略白皮书 (2026–2035)</div>
      </header>
      <main class="page-body">
        {body_html}
      </main>
      <footer class="page-footer">
        <div>SUSTech AIM Undergraduate Strategic Playbook · 2026 Edition</div>
        <div>数据基准：2026年11月（Gartner / IDC / Precedence / GGII / Levels.fyi / 深圳发改委）</div>
        <div class="pf-num">第 {page_num} / {total} 页</div>
      </footer>
    </section>
    """


def build_pages() -> list[str]:
    total = 16
    pages = []

    # ==================== PAGE 1: COVER ====================
    pages.append(f"""
    <section class="page page-cover" data-page="1">
      <div class="cover-top-bar">
        <div class="cover-tag">STRATEGIC INDUSTRY RESEARCH &amp; PERSONAL GROWTH PLAYBOOK</div>
        <div class="cover-edition">2026–2035 深度战略版 · V1.0</div>
      </div>

      <div class="cover-hero">
        <div class="cover-kicker">数字世界多智能体 × 物理世界具身机器人 · 跨界跃迁指南</div>
        <h1 class="cover-title">
          数字多智能体 × 物理具身智能：<br/>
          <span class="accent">高附加值产业全景</span>与<br/>
          南科大自动化本科成长战略白皮书
        </h1>
        <p class="cover-subtitle">
          深度拆解 2026–2035 年“数字群智大脑 (System 2) × 物理具身小脑 (System 1)”的万亿级价值捕获规律，
          并为南方科技大学自动化专业大二零基础起步的本科生定制一套可立即执行的大二至大四三年自学资源、六级硬核项目、科研升学与高薪职业跃迁路线图。
        </p>
      </div>

      <div class="cover-visual">
        {svg_cover_convergence()}
      </div>

      <div>
        <div class="cover-kpi-grid">
          <div class="cover-kpi">
            <div class="cover-kpi-val">$294.7B</div>
            <div class="cover-kpi-label">2035 全球 AI Agents 市场规模<br/>2026–2035 CAGR 43.6%</div>
          </div>
          <div class="cover-kpi teal">
            <div class="cover-kpi-val">62,500 台</div>
            <div class="cover-kpi-label">2026 中国人形机器人出货预测<br/>全球均价跌破 $30,000 拐点</div>
          </div>
          <div class="cover-kpi">
            <div class="cover-kpi-val">1,000 亿+</div>
            <div class="cover-kpi-label">深圳机器人谷 2027 产业目标<br/>南科大 15 分钟全产业链闭环</div>
          </div>
          <div class="cover-kpi teal">
            <div class="cover-kpi-val">6 级项目</div>
            <div class="cover-kpi-label">大二起步·三年系统成长路径<br/>从千元机械臂到多智能体协同</div>
          </div>
        </div>

        <div class="cover-footer" style="margin-top: 24px;">
          <div>
            <strong style="color:#F8FAFC;">适用对象：</strong>南方科技大学自动化与智能制造学院 (AIM) 大二零基础/入门起步本科生<br/>
            <strong style="color:#F8FAFC;">核心主题：</strong>高附加值产业拆解 · 大二至大四自学资源 · 六级实战项目 · 保研/海外PhD · 薪资前瞻
          </div>
          <div style="text-align:right;">
            <strong style="color:#FCD34D;">发布日期：2026年11月</strong><br/>
            Obsidian Titanium Executive Edition
          </div>
        </div>
      </div>
    </section>
    """)

    # ==================== PAGE 2: EXECUTIVE SUMMARY ====================
    pages.append(wrap_page(2, total, "CH.01", "执行摘要与核心战略判断", f"""
      <div>
        <h1 class="h1-title">双轮合流：为什么“数字多智能体 × 物理具身智能”是未来十年最高溢价赛道？</h1>
        <div class="h1-sub">2026年标志着人工智能正式跨越“单轮对话生成”的泡沫期，进入“自主执行数字工作流”与“闭环操控物理世界”的双重商业化拐点。</div>
      </div>

      <div class="grid-4">
        <div class="kpi-box amber">
          <div class="kpi-val">$11.55B</div>
          <div class="kpi-lbl">2026 全球 AI Agents 规模<br/>40% 企业应用已嵌入智能体</div>
        </div>
        <div class="kpi-box teal">
          <div class="kpi-val">$23.06B</div>
          <div class="kpi-lbl">2030 全球具身智能规模<br/>2025–2030 CAGR 39.0%</div>
        </div>
        <div class="kpi-box">
          <div class="kpi-val">60% 失败率</div>
          <div class="kpi-lbl">Gartner 2026 警示：缺乏编排<br/>与集成层的单点 Agent 易失败</div>
        </div>
        <div class="kpi-box indigo">
          <div class="kpi-val">10 个月</div>
          <div class="kpi-lbl">南科大“南科盘古”人形机器人<br/>从实验室图纸到整机落地周期</div>
        </div>
      </div>

      <div class="chart-box">
        <div class="chart-title">
          <span>图 1：2025–2035 全球“数字多智能体”与“物理具身智能”双引擎市场规模预测 ($B USD)</span>
          <span class="chart-src">来源：Precedence Research (2026), MarketsandMarkets (2026), 行业综合测算</span>
        </div>
        {svg_market_trajectory()}
      </div>

      <div class="grid-2">
        <div class="card">
          <div class="h2-title"><span class="h2-dot"></span>四大核心产业判断 (2026–2035)</div>
          <ul class="clean">
            <li><strong>纯对话模型走向水电化，利润向“执行层”迁移：</strong>基础大模型 API 价格持续塌陷，真正的高毛利集中在能直接交付结果的<strong>多智能体工作流编排层</strong>与<strong>物理世界闭环执行层</strong>。</li>
            <li><strong>双系统解耦成为终极共识：</strong>数字世界多智能体担任慢思考 <strong>System 2</strong>（任务拆解、A2A 集群调度、异常反思），物理具身模型担任快反应 <strong>System 1</strong>（VLA / 200Hz 全身运控）。</li>
            <li><strong>中国硬件供应链与美国基座算法形成错位竞合：</strong>2026 上半年智元、宇树、优必选领跑全球人形出货量，全球均价降至 $29.6K；核心利润池锁定在芯片、力控传感器、丝杠与灵巧手。</li>
            <li><strong>真实场景数据闭环决定终局：</strong>谁先在汽车制造、半导体无尘室、自驱动实验室形成“部署→采数→微调→提效”飞轮，谁就掌握定价权。</li>
          </ul>
        </div>
        <div class="card-dark">
          <div class="h2-title" style="color:#FFFFFF;"><span class="h2-dot"></span>给南科大自动化大二小白的破局总纲</div>
          <p style="margin-bottom:6px;">传统自动化学生常陷入“只懂经典控制不懂大模型”的困境，而纯 CS 学生则缺乏“动力学、硬件闭环与实时系统”的物理直觉。<strong>大二正是最黄金的切入窗口——数理基础已初步打牢，专业分流与科研进组恰好启动。</strong></p>
          <ul class="clean">
            <li><strong>地缘红利最大化：</strong>走出校门沿留仙大道 15 分钟即覆盖优必选、逐际动力、众擎、帕西尼、奥比中光与中科院先进院，大二下即可切入顶级产业课题。</li>
            <li><strong>T 型复合能力构建：</strong>以“Python/C++ + 控制理论 + ROS 2”为底座，一手抓<strong>数字多智能体 (MCP/LangGraph)</strong>，一手抓<strong>物理具身智能 (LeRobot/Isaac Lab/VLA)</strong>。</li>
            <li><strong>拒绝空谈，以 6 级开源项目建立复利：</strong>大二零基础起步，3 年 6 学期交付 6 个可复现、有视频、有 GitHub Star 的硬核工程，无论保研清北、直博海外还是斩获百万级年包皆具压倒性优势。</li>
          </ul>
        </div>
      </div>
    """))

    # ==================== PAGE 3: DIGITAL MULTI-AGENT STACK ====================
    pages.append(wrap_page(3, total, "CH.02", "数字世界多智能体产业全景与协议栈", f"""
      <div>
        <h1 class="h1-title">数字世界多智能体 (MAS)：从“聊天副驾驶”向“自主数字员工集群”跃迁</h1>
        <div class="h1-sub">Gartner 预测 2026 年 40% 的企业软件已嵌入任务型智能体，到 2030 年智能体将重构价值 $234B 的传统 SaaS 商业模式。</div>
      </div>

      <div class="chart-box">
        <div class="chart-title">
          <span>图 2：2026 企业级多智能体五层技术架构与价值捕获分布</span>
          <span class="chart-src">整理：Gartner Multiagent Systems (2026), MCP / A2A 开放协议生态</span>
        </div>
        {svg_multi_agent_stack()}
      </div>

      <div class="grid-2">
        <div class="card">
          <div class="h2-title"><span class="h2-dot"></span>2026 协议标准化：MCP × A2A 双总线确立</div>
          <ul class="clean">
            <li><strong>MCP (Model Context Protocol)：</strong>解决“智能体如何连接数字工具与企业数据”的 N×M 集成难题，相当于 AI 时代的 <strong>USB-C 接口</strong>，让 Agent 安全读写数据库、Git、ERP 与仿真器。</li>
            <li><strong>A2A (Agent2Agent Protocol)：</strong>解决“异构多智能体之间如何发现、协商与分包任务”的跨组织通信标准，使研发 Agent、采购 Agent 与产线调度 Agent 能够自动协同。</li>
            <li><strong>事件驱动实时上下文 (EDA)：</strong>静态 RAG 已无法满足工业与金融高频变化，2026 生产级多智能体普遍采用 Kafka/MQTT 实时事件流驱动状态机更新。</li>
          </ul>
        </div>
        <div class="card-amber">
          <div class="h2-title"><span class="h2-dot"></span>为什么 60% 企业 Agent 项目失败？——稀缺溢价所在</div>
          <p style="margin-bottom:5px;">Gartner 2026 年初调研指出，高达 <strong>60%</strong> 的企业智能体试点因集成脆弱、幻觉失控与缺乏评估闭环而折戟。这直接催生了三大高薪工程壁垒：</p>
          <ul class="clean">
            <li><strong>确定性状态机编排：</strong>用有向循环图（如 LangGraph）替代不可控的自由对话，确保关键业务节点具备人机审批（Human-in-the-Loop）与事务回滚能力。</li>
            <li><strong>沙箱化 Computer-Use 与安全护栏：</strong>在隔离容器内运行代码与浏览器操控，结合自动化评测集（Evals）实现 99.5%+ 可靠性。</li>
            <li><strong>领域记忆与反馈飞轮：</strong>将企业 SOP、历史故障工单沉淀为可检索的图谱记忆，让多智能体越用越强。</li>
          </ul>
        </div>
      </div>

      <div class="card-white">
        <div class="h2-title"><span class="h2-dot teal"></span>主流多智能体开发框架对比（小白选型参考）</div>
        <table>
          <thead>
            <tr>
              <th style="width:18%;">框架 / SDK</th>
              <th style="width:24%;">核心范式与特点</th>
              <th style="width:28%;">最佳高附加值应用场景</th>
              <th style="width:30%;">对自动化本科生的学习建议</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>LangGraph</strong></td>
              <td>显式状态图 (StateGraph)、持久化检查点、支持循环与中断</td>
              <td>企业级复杂业务流、工业产线调度、人机协同审批</td>
              <td><span class="pill pill-amber">首选必修</span> 工程落地最稳，极易与状态机控制思维对接</td>
            </tr>
            <tr>
              <td><strong>AutoGen / AG2</strong></td>
              <td>多角色异步消息对话、原生强代码执行沙箱</td>
              <td>科研文献分析、自动化仿真脚本编写与调试</td>
              <td><span class="pill pill-teal">科研利器</span> 适合大二快速搭建自动写代码/跑实验助手</td>
            </tr>
            <tr>
              <td><strong>Claude / OpenAI Agents SDK</strong></td>
              <td>极简轻量、原生支持 MCP 工具与 Handoff 移交</td>
              <td>快速原型验证、Computer-Use 自动化操作</td>
              <td><span class="pill pill-indigo">快速上手</span> 1 天即可跑通第一个生产级多智能体 Demo</td>
            </tr>
            <tr>
              <td><strong>CrewAI / Dify</strong></td>
              <td>角色化分工、可视化低代码编排</td>
              <td>垂直行业 SOP 自动化、轻量级商业交付</td>
              <td><span class="pill pill-dark">了解即可</span> 适合快速验证业务逻辑，但核心能力需写代码</td>
            </tr>
          </tbody>
        </table>
      </div>
    """))

    # ==================== PAGE 4: DIGITAL MULTI-AGENT VERTICALS ====================
    pages.append(wrap_page(4, total, "CH.02", "数字多智能体五大高附加值赛道拆解", f"""
      <div>
        <h1 class="h1-title">数字世界五大高附加值多智能体赛道：商业模式、毛利结构与护城河</h1>
        <div class="h1-sub">真正具备 70%+ 软件毛利与高客户留存的赛道，均具备“高客单价、可量化验证结果、强专业工作流深度”三大特征。</div>
      </div>

      <table>
        <thead>
          <tr>
            <th style="width:17%;">高附加值赛道</th>
            <th style="width:21%;">多智能体协同范式</th>
            <th style="width:18%;">代表厂商 / 生态</th>
            <th style="width:20%;">商业化指标与毛利</th>
            <th style="width:24%;">自动化专业切入优势</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>1. 自主软件工程与研发群智</strong><br/><span class="pill pill-amber">最快变现</span></td>
            <td>架构师 Agent + 编码 Agent + 单元测试 Agent + PR 审查 Agent 闭环</td>
            <td>Cursor, Cognition (Devin), Anthropic Claude Code, OpenAI Codex</td>
            <td>按结果/席位订阅；研发人效提升 <strong>2–5×</strong>；毛利 70–80%</td>
            <td>嵌入式 C++/ROS 2/FPGA 底层代码生成与硬件在环 (HIL) 自动测试是蓝海</td>
          </tr>
          <tr>
            <td><strong>2. 供应链与工业 ERP/MES 智能体</strong><br/><span class="pill pill-teal">$53B/2030</span></td>
            <td>需求预测 + 供应商议价 + 动态排产 + 异常物流重路由多智能体</td>
            <td>SAP Joule, Palantir AIP, Salesforce Agentforce, 华为云工业智能体</td>
            <td>Gartner 预测 2030 年供应链智能体渗透率达 <strong>60%</strong>，降库存 15–25%</td>
            <td>结合运筹优化 (MILP/MPC) 与多智能体，直接对接智能制造与黑灯工厂</td>
          </tr>
          <tr>
            <td><strong>3. AI4Science 与自动化科研发现</strong><br/><span class="pill pill-indigo">极高溢价</span></td>
            <td>文献假设生成 + 分子/材料仿真 + 实验方案设计 + 结果归因闭环</td>
            <td>Google Co-Scientist, DeepMind AlphaFold/GNoME, 晶泰科技, 深势科技</td>
            <td>新药/新材料研发周期缩短 <strong>50%+</strong>；单项目授权千万级美元</td>
            <td>南科大强理强工背景，极易结合化学/材料实验室切入“自驱动实验室”</td>
          </tr>
          <tr>
            <td><strong>4. 网络安全与 AIOps 自主攻防</strong><br/><span class="pill pill-rose">刚性预算</span></td>
            <td>威胁狩猎 Agent + 日志溯源 Agent + 自动隔离修复 Agent 7×24 运转</td>
            <td>CrowdStrike Charlotte, Palo Alto, Microsoft Security Copilot</td>
            <td>告警平均响应时间 (MTTR) 下降 <strong>80%</strong>；续费率 >120% NRR</td>
            <td>工业控制系统 (ICS/SCADA) 与机器人车队网络安全防护需求激增</td>
          </tr>
          <tr>
            <td><strong>5. 工业数字孪生与能源微网调度</strong><br/><span class="pill pill-dark">自动化主场</span></td>
            <td>实时传感器感知 + 负荷预测 + 博弈竞价 + 物理控制指令下发</td>
            <td>Siemens Industrial Copilot, NVIDIA Omniverse, Tesla Autobidder</td>
            <td>算力中心/工厂节能 <strong>10–20%</strong>；直接按节能分成或高额年费</td>
            <td>完美融合自动控制理论、电力电子、强化学习与多智能体博弈</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2">
        <div class="card">
          <div class="h2-title"><span class="h2-dot"></span>商业模式演进：从 SaaS 席位费 → 按结果付费 (Outcome-Based)</div>
          <p style="margin-bottom:5px;">传统软件按“人头账号”收费，企业用 AI 提效后反而会缩减席位；2026 年头部多智能体企业全面转向<strong>“数字劳动力外包 / 按交付结果计费”</strong>：</p>
          <ul class="clean">
            <li><strong>代码与测试赛道：</strong>按成功合入的 PR 数量、自动化修复的 Bug 数或节省的工程工时计价。</li>
            <li><strong>制造与供应链赛道：</strong>直接切入企业的<strong>人力成本与库存资金池</strong>（市场规模比软件预算大 10 倍以上），按产线良率提升或 OEE 提升抽成。</li>
            <li><strong>壁垒本质：</strong>模型能力每 6 个月就会趋同，但<strong>私有行业工作流数据 + 物理/业务反馈闭环 + 权限治理体系</strong>构成了极难复制的复利护城河。</li>
          </ul>
        </div>
        <div class="card-teal">
          <div class="h2-title"><span class="h2-dot teal"></span>给自动化同学的洞察：为何不要只做纯文本 Agent？</div>
          <p style="margin-bottom:5px;">纯文本聊天/客服类 Agent 门槛极低，2026 年已沦为红海内卷。自动化专业学生应坚定聚焦<strong>“强约束、强数学、强物理交互”</strong>的硬核多智能体：</p>
          <ul class="clean">
            <li><strong>数学优化 × Agent：</strong>将 LLM 的语义规划能力与经典优化求解器（Gurobi / CasADi / MPC）结合，解决 LLM 算不准的致命短板。</li>
            <li><strong>仿真引擎 × Agent：</strong>让多智能体自动编写 URDF、调节 PID/RL 奖励函数并在 Isaac Sim / MuJoCo 中并行验证，极大加速机器人研发。</li>
            <li><strong>通向物理世界的跳板：</strong>今天你写的 MCP 工具调用的是 Python 脚本，明天同一个 MCP 接口调用的就是机械臂抓取技能与移动底盘导航！</li>
          </ul>
        </div>
      </div>

      <div class="card-dark" style="padding:9px 13px;">
        <p style="margin:0; font-size:10px;"><strong style="color:#FCD34D;">战略小结：</strong>数字世界多智能体的终极价值不是替代搜索引擎，而是成为<strong>复杂工业与科研系统的“自主操作系统”</strong>。当多智能体通过标准化协议接管物理世界的传感器与执行器时，便引爆了下一章我们要剖析的万亿级具身智能浪潮。</p>
      </div>
    """))

    # ==================== PAGE 5: PHYSICAL WORLD EMBODIED ROBOTS ====================
    pages.append(wrap_page(5, total, "CH.03", "物理世界具身智能与人形机器人竞争格局", f"""
      <div>
        <h1 class="h1-title">物理世界具身智能 (Embodied AI)：2026 跨越量产与价格临界点</h1>
        <div class="h1-sub">2026 上半年全球人形机器人均价同比下降 20% 至 $29,600，中国供应链凭借极致工程化率先引爆规模出货，中美形成“量产规模 vs 前沿基座”双雄竞合。</div>
      </div>

      <div class="chart-box">
        <div class="chart-title">
          <span>图 3：2026 上半年全球人形机器人头部厂商出货量格局与商业化拐点指标</span>
          <span class="chart-src">来源：IDC / Forbes / Smart Analytics Global (Sep–Nov 2026), GGII 高工机器人</span>
        </div>
        {svg_humanoid_shipments_2026()}
      </div>

      <div class="grid-2">
        <div class="card">
          <div class="h2-title"><span class="h2-dot"></span>中美竞争格局拆解：工程放量 vs 范式定义</div>
          <ul class="clean">
            <li><strong>中国阵营（量产与成本统治力）：</strong>智元机器人 (AgiBot) 2026 H1 出货超 <strong>8,600 台</strong>领跑全球，自研 ViLLA (GO-1) 架构打通异构数据；宇树科技 (Unitree) 出货约 <strong>5,600 台</strong>，R1 价格下探至 $4,900 且保持 ~60% 核心毛利率；深圳优必选 (UBTECH) Walker S2 实现工业自主换电，2025 全年订单近 14 亿元，率先进入最多汽车工厂实训。</li>
            <li><strong>美国阵营（资本密度与大模型先发）：</strong>Figure AI 估值达 <strong>$39B</strong>，凭借 Helix 双系统 VLA 与 BotQ 产线推进宝马工厂落地；Tesla Optimus Gen 3 依托 FSD 端到端神经网络复用与自有千台级工厂实训，掌握最强垂直闭环；Physical Intelligence (π<sub>0.5</sub>) 与 Google DeepMind (Gemini Robotics 2) 主导通用具身大脑范式。</li>
          </ul>
        </div>
        <div class="card-amber">
          <div class="h2-title"><span class="h2-dot"></span>理性冷思考：从“表演/科研”走向“工业 ROI”的真实瓶颈</div>
          <ul class="clean">
            <li><strong>当前出货结构真相：</strong>2026 H1 工业制造与仓储仅占人形出货的 <strong>17.7%</strong>（约 3,900 台），其余仍以高校科研、数采中心、展厅导览与开发者平台为主。</li>
            <li><strong>效率爬坡曲线：</strong>优必选公开披露当前工业人形在特定工位的效率约为熟练工人的 <strong>30%–50%</strong>，目标 2027 年提升至 <strong>80%</strong> 从而跨过 2 年回本线。</li>
            <li><strong>核心卡点（也是本科生的科研金矿）：</strong>长程灵巧操作的泛化成功率（从 85% 提升到 99.9%）、触觉力控闭环、Sim2Real 物理鸿沟，以及高质量真机遥操作数据的稀缺。</li>
          </ul>
        </div>
      </div>

      <div class="card-white">
        <div class="h2-title"><span class="h2-dot teal"></span>物理世界具身机器人形态谱系：不要只盯着双足人形！</div>
        <table>
          <thead>
            <tr>
              <th style="width:18%;">具身形态</th>
              <th style="width:24%;">核心技术优势</th>
              <th style="width:28%;">2026–2028 最快变现场景</th>
              <th style="width:30%;">代表企业（含深圳本土）</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>轮式双臂复合机器人</strong></td>
              <td>底盘稳定、续航长、无需高能耗双足平衡、部署成本低 50%</td>
              <td>3C 电子装配、晶圆厂上下料、无人仓拣选、商超理货</td>
              <td>银河通用 (Galbot)、智元精灵、优艾智合、越疆</td>
            </tr>
            <tr>
              <td><strong>全尺寸双足人形机器人</strong></td>
              <td>直接适配人类既有产线与狭窄阶梯，无需改造工厂环境</td>
              <td>汽车总装线搬运/质检、特种巡检、未来康养服务</td>
              <td>优必选、宇树、智元、众擎、逐际动力、Figure、Tesla</td>
            </tr>
            <tr>
              <td><strong>四足/轮足特种机器人</strong></td>
              <td>复杂崎岖地形越障能力极强，商业化成熟度最高</td>
              <td>电力/矿山/化工防爆巡检、应急救援、安防测绘</td>
              <td>宇树、云深处、逐际动力 (TRON)、Boston Dynamics</td>
            </tr>
            <tr>
              <td><strong>固定式 AI 灵巧机械臂</strong></td>
              <td>毫米级重复定位精度 + 视觉/力觉 VLA 赋能柔性抓取</td>
              <td>自驱动化学/生物实验室、精密线束插接、医疗手术</td>
              <td>非夕科技 (Flexiv)、珞石、节卡、帕西尼灵巧手</td>
            </tr>
          </tbody>
        </table>
      </div>
    """))

    # ==================== PAGE 6: VLA & SUPPLY CHAIN PROFIT POOLS ====================
    pages.append(wrap_page(6, total, "CH.03", "具身基座大模型与高附加值供应链利润池", f"""
      <div>
        <h1 class="h1-title">技术底座与利润分配：VLA 世界动作模型 × 核心硬件高毛利环节</h1>
        <div class="h1-sub">整机厂在价格战中面临毛利压缩，但掌握“端侧算力、精密传动、多维力控与通用具身大模型”的上游核心环节牢牢占据 45%–62% 的高毛利利润池。</div>
      </div>

      <div class="chart-box">
        <div class="chart-title">
          <span>图 4：人形机器人整机 BOM 成本占比 (%) vs 细分核心环节综合毛利率 (%)</span>
          <span class="chart-src">来源：2026 机器人供应链深度拆解与上市公司财报综合测算</span>
        </div>
        {svg_supply_chain_profit_pool()}
      </div>

      <div class="card-white">
        <div class="h2-title"><span class="h2-dot"></span>2026 全球五大具身基座大模型 (VLA / WAM) 技术路线深度对比</div>
        <table>
          <thead>
            <tr>
              <th style="width:19%;">旗舰模型 / 机构</th>
              <th style="width:23%;">核心架构范式</th>
              <th style="width:28%;">技术突破与控制频率</th>
              <th style="width:30%;">开源程度与对学生科研价值</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>π<sub>0</sub> / π<sub>0.5</sub></strong><br/>Physical Intelligence</td>
              <td>VLM 骨干 + Flow Matching 连续动作流匹配</td>
              <td>50 Hz 连续灵巧操作；π<sub>0.5</sub> 突破开放世界家庭/非结构化环境泛化</td>
              <td><span class="pill pill-teal">OpenPI 开源</span> 必读必复现！工业与学术界最主流基准</td>
            </tr>
            <tr>
              <td><strong>GR00T N1 / N1.7</strong><br/>NVIDIA</td>
              <td>双系统架构：VLM (慢思考) + Diffusion Action Transformer</td>
              <td>深度耦合 <strong>Cosmos 世界模型</strong>与 <strong>Isaac Lab</strong> 合成数据引擎</td>
              <td><span class="pill pill-amber">权重开源</span> 配合 Isaac Lab 仿真，最适合高校低成本训练</td>
            </tr>
            <tr>
              <td><strong>Gemini Robotics 2 &amp; ER 1.6</strong><br/>Google DeepMind</td>
              <td>Embodied Reasoning (ER) 空间推理 + On-Device 2 端侧 VLA</td>
              <td>原生空间理解、透明多步推理与全身协同；ER 1.6 开放 API 调用</td>
              <td><span class="pill pill-indigo">ER API 开放</span> 可直接作为 System 2 具身大脑接入项目</td>
            </tr>
            <tr>
              <td><strong>Helix</strong><br/>Figure AI</td>
              <td>System 2 (7B VLM, 7–9Hz) + System 1 (80M 策略, 200Hz)</td>
              <td>全球首个完全跑在端侧 GPU 上、实现双机协作与全上半身灵巧控制的 VLA</td>
              <td><span class="pill pill-dark">闭源商用</span> 架构思想极具启发：快慢系统解耦最佳实践</td>
            </tr>
            <tr>
              <td><strong>ViLLA (GO-1)</strong><br/>智元机器人 (AgiBot)</td>
              <td>Vision-Language-Latent-Action (隐式动作标记)</td>
              <td>通过 Latent Action Tokens 吸收海量人类视频数据，大幅降低真机采数成本</td>
              <td><span class="pill pill-teal">AgiBot World 开源</span> 百万级真机开源数据集，科研宝库</td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="grid-2">
        <div class="card">
          <div class="h2-title"><span class="h2-dot teal"></span>四大高附加值硬件利润池解析</div>
          <ul class="clean">
            <li><strong>端侧 AI 算力芯片（毛利 ~62%）：</strong>NVIDIA Jetson Thor (2000 TFLOPS FP4) 与华为昇腾/地平线占据咽喉，决定了机器人能否本地运行 VLA 与视觉 SLAM。</li>
            <li><strong>多维力传感器与电子皮肤（毛利 ~54%）：</strong>没有触觉的机器人只能“盲抓”。六维力传感器与深圳帕西尼等阵列式触觉皮肤是实现精密插接与柔顺交互的刚需。</li>
            <li><strong>行星滚柱丝杠与精密减速器（BOM 占比 28%，毛利 ~46%）：</strong>线性关节的核心精密件，国产替代正从 0→1 迈向 1→10，工艺与材料壁垒极深。</li>
            <li><strong>高自由度灵巧手（BOM 占比 16%，毛利 ~48%）：</strong>集成空心杯电机、腱绳/连杆传动与微型力控，是具身智能最后的“最后一厘米”。</li>
          </ul>
        </div>
        <div class="card-dark">
          <div class="h2-title" style="color:#FFFFFF;"><span class="h2-dot"></span>自动化视角洞察：算法与硬件的“软硬协同”壁垒</div>
          <p style="margin-bottom:5px;">为什么纯互联网大模型公司做不好机器人？因为物理世界存在<strong>延迟、摩擦、柔性形变与不可逆损坏</strong>：</p>
          <ul class="clean">
            <li><strong>算法轻量化下沉：</strong>端侧功耗受限（通常 &lt;100W），要求工程师懂 TensorRT 量化、视觉 Token 动态裁剪与 C++ 实时调度。</li>
            <li><strong>阻抗/力位混合控制不可替代：</strong>VLA 输出的是宏观轨迹，真正防止“捏碎鸡蛋或撞坏精密工件”的仍是自动化经典的<strong>力位混合控制与控制障碍函数 (CBF)</strong>。</li>
            <li><strong>数据引擎成为新印钞机：</strong>NVIDIA Cosmos 与上海 AI Lab InternData 证明，能高效生成物理逼真合成数据的仿真工程师估值水涨船高。</li>
          </ul>
        </div>
      </div>
    """))

    # ==================== PAGE 7: CONVERGENCE ARCHITECTURE ====================
    pages.append(wrap_page(7, total, "CH.04", "终极交汇：数字多智能体 × 物理具身集群架构", f"""
      <div>
        <h1 class="h1-title">终极融合架构：当“数字世界多智能体”指挥“物理世界具身集群”</h1>
        <div class="h1-sub">单台具身机器人只是孤立的劳动力，唯有通过数字世界多智能体进行全局订单解析、群智调度与世界模型预演，才能释放指数级工业生产力。</div>
      </div>

      <div class="chart-box">
        <div class="chart-title">
          <span>图 5：数字多智能体 (System 2) × 物理具身机器人 (System 1) 端到端闭环架构</span>
          <span class="chart-src">架构设计：融合 MCP/A2A 协议总线、ROS 2 DDS 实时中间件与 VLA/WBC 双层控制</span>
        </div>
        {svg_dual_system_architecture()}
      </div>

      <div class="grid-3">
        <div class="card">
          <div class="h2-title"><span class="h2-dot"></span>1. 频率与时间尺度解耦</div>
          <p><strong>数字多智能体 (0.2–2 Hz)：</strong>处理秒级至分钟级的语义理解、订单排程、A2A 任务竞标与异常重规划，允许云端/边缘大模型推理延迟。</p>
          <p style="margin-top:4px;"><strong>物理具身小脑 (50–1000 Hz)：</strong>处理毫秒级运动轨迹生成、视觉伺服与关节力矩闭环，绝不依赖公网，确保断网不宕机、碰撞不失稳。</p>
        </div>
        <div class="card">
          <div class="h2-title"><span class="h2-dot teal"></span>2. 协议打通：MCP-to-ROS2</div>
          <p>2026 年最前沿的工程范式是将机器人的原子技能（如 <span class="code-chip">navigate_to()</span>、<span class="code-chip">grasp_object()</span>、<span class="code-chip">insert_cable()</span>）封装为标准 <strong>MCP Tool Server</strong>。</p>
          <p style="margin-top:4px;">上层数字多智能体无需关心底层电机电流，只需像调用软件 API 一样编排异构机器人集群，实现软件世界与物理世界的统一抽象。</p>
        </div>
        <div class="card">
          <div class="h2-title"><span class="h2-dot indigo"></span>3. 安全边界与自进化飞轮</div>
          <p>大模型存在幻觉风险，直接输出关节角极易引发物理事故。系统在总线层引入<strong>世界模型仿真预演</strong>与数学可证的<strong>控制障碍函数 (CBF)</strong> 作为硬安全护栏。</p>
          <p style="margin-top:4px;">每次物理执行失败的触觉/视觉日志自动回传给“反思 Agent”，触发策略微调与 SOP 更新，形成跨机共享的群体进化。</p>
        </div>
      </div>

      <div class="card-amber">
        <div class="h2-title"><span class="h2-dot"></span>典型闭环案例：汽车总装车间的“多智能体 × 具身集群” 60 秒协同实录</div>
        <div class="grid-4" style="margin-top:4px;">
          <div class="card-white" style="padding:7px 8px;">
            <div style="font-weight:700; color:#B45309; font-size:9.5px; margin-bottom:2px;">T+0s · 订单与调度 Agent</div>
            <p style="font-size:9px;">MES 收到紧急混线车型订单，调度 Agent 通过 A2A 协议指派 AMR-04 领料、人形机器人 Walker-02 切换夹具。</p>
          </div>
          <div class="card-white" style="padding:7px 8px;">
            <div style="font-weight:700; color:#0F766E; font-size:9.5px; margin-bottom:2px;">T+15s · 仿真安全校验</div>
            <p style="font-size:9px;">世界模型在 200ms 内完成多机路径与机械臂避障预演，下发无碰撞时空轨迹与 VLA 技能序列。</p>
          </div>
          <div class="card-white" style="padding:7px 8px;">
            <div style="font-weight:700; color:#3730A3; font-size:9.5px; margin-bottom:2px;">T+32s · 物理触觉闭环</div>
            <p style="font-size:9px;">线束插接遇 2mm 偏差，端侧 VLA + 六维力控以 200Hz 自主柔顺搜孔完成插接，无需人工介入。</p>
          </div>
          <div class="card-white" style="padding:7px 8px;">
            <div style="font-weight:700; color:#0F172A; font-size:9.5px; margin-bottom:2px;">T+58s · 质检与经验沉淀</div>
            <p style="font-size:9px;">视觉质检 Agent 确认卡扣到位，将本次偏差修正轨迹同步至厂区记忆库，全厂 50 台机器人即时学会。</p>
          </div>
        </div>
      </div>
    """))

    # ==================== PAGE 8: TOP 5 CONVERGENCE INDUSTRIES ====================
    pages.append(wrap_page(8, total, "CH.04", "五大“多智能体 × 具身机器人”高附加值落地产业", f"""
      <div>
        <h1 class="h1-title">万亿级高附加值落地场景：五大“数字群智 × 物理具身”黄金产业</h1>
        <div class="h1-sub">商业落地的核心准绳并非技术炫酷程度，而是“人工替代成本、7×24 小时连续作业需求、错误容忍度与场景结构化程度”的综合 ROI。</div>
      </div>

      <div class="chart-box">
        <div class="chart-title">
          <span>图 6：五大融合高附加值产业——技术综合壁垒 vs 商业化 ROI 矩阵</span>
          <span class="chart-src">评估维度：单机回本周期、毛利率水平、客户付费意愿与技术替代难度</span>
        </div>
        {svg_convergence_roi_matrix()}
      </div>

      <table>
        <thead>
          <tr>
            <th style="width:18%;">融合高附加值产业</th>
            <th style="width:24%;">数字多智能体 × 物理具身协同点</th>
            <th style="width:17%;">商业 ROI 与痛点</th>
            <th style="width:21%;">核心技术瓶颈</th>
            <th style="width:20%;">全球/中国标杆玩家</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>1. 汽车与 3C 柔性黑灯工厂</strong><br/><span class="pill pill-amber">最大产值</span></td>
            <td>MES 多智能体动态排产 + 人形/双臂机器人柔性分拣、线束插接、质检</td>
            <td>替代三班倒高薪技工；目标回本周期 <strong>1.5–2.5 年</strong></td>
            <td>柔性线缆/软质件操作、节拍追平人类 (80%+)、零停机换电</td>
            <td>优必选+比亚迪/吉利、Figure+BMW、Tesla、智元</td>
          </tr>
          <tr>
            <td><strong>2. 半导体晶圆厂 AMHS 与无尘室运维</strong><br/><span class="pill pill-dark">最高毛利</span></td>
            <td>FAB 调度多智能体 + 洁净室复合移动机械臂执行 FOUP 搬运与机台维护</td>
            <td>减少人为污染提升良率；单台设备溢价极高，毛利 <strong>50%+</strong></td>
            <td>Class-1 超洁净防微尘、微米级防震动定位、零故障可靠性</td>
            <td>优艾智合、大福 (Daifuku)、村田、台积电/中芯生态</td>
          </tr>
          <tr>
            <td><strong>3. 自驱动科学实验室 (Self-Driving Labs)</strong><br/><span class="pill pill-indigo">研发十倍速</span></td>
            <td>AI4Science 科研多智能体提出假设 + 精密机械臂 7×24 配液/合成/表征</td>
            <td>新材料/锂电/生物制药研发提速 <strong>5–10×</strong>，单套系统千万级</td>
            <td>液体/粉末精密移液、透明玻璃器皿视觉感知、多仪器协议兼容</td>
            <td>晶泰科技 (深圳)、Emerald Cloud Lab、中科院深先进院</td>
          </tr>
          <tr>
            <td><strong>4. 无人仓配与多机协同物流</strong><br/><span class="pill pill-teal">最快放量</span></td>
            <td>WMS 群智路径规划 + 异构 AGV/AMR 与拆码垛/拣选具身机器人协同</td>
            <td>电商/跨境物流人力缺口巨大；ROI 清晰可算，<strong>1.5–2 年</strong>回本</td>
            <td>海量非标 SKU 泛化抓取、高峰期百机并发防死锁调度</td>
            <td>Amazon Robotics (Agility)、京东物流、菜鸟、极智嘉、银河通用</td>
          </tr>
          <tr>
            <td><strong>5. 医疗手术辅助与高危特种作业</strong><br/><span class="pill pill-rose">极致刚需</span></td>
            <td>多模态诊断/态势感知 Agent + 精密手术臂或防爆四足/人形特种机器人</td>
            <td>核电/化工/深海/矿山不可由人进入；医疗具备极强支付溢价</td>
            <td>极端温湿度/辐射鲁棒性、低延迟遥操作接管、医疗级安全认证</td>
            <td>直觉外科 (Da Vinci)、微创机器人、云深处、Boston Dynamics</td>
          </tr>
        </tbody>
      </table>

      <div class="card-teal" style="padding:8px 12px;">
        <p style="margin:0; font-size:10px;"><strong>产业选型建议（针对本科生）：</strong>未来 5 年内，<strong>柔性制造、半导体复合机器人、无人仓配与自驱动实验室</strong>将吸纳超过 80% 的高薪研发岗位。而这四大产业，在<strong>深圳大湾区（尤其是南科大周边 30 分钟车程内）</strong>全部拥有世界级龙头企业！</p>
      </div>
    """))

    # ==================== PAGE 9: SUSTECH GEOGRAPHIC & ACADEMIC MOAT ====================
    pages.append(wrap_page(9, total, "CH.05", "南科大自动化本科生的独家地缘与学术红利", f"""
      <div>
        <h1 class="h1-title">天时地利：南方科技大学自动化本科生的“机器人谷”超级护城河</h1>
        <div class="h1-sub">走出南科大校门就是留仙大道“深圳机器人谷”——全中国唯一能让本科生上午听全英文控制课、下午去独角兽企业调试真机的超级生态。</div>
      </div>

      <div class="chart-box" style="background:#0B1120; border-color:#334155;">
        <div class="chart-title" style="color:#F8FAFC;">
          <span>图 7：以南方科技大学为核心的深圳“机器人谷”15 / 30 分钟全产业链创新雷达图</span>
          <span class="chart-src" style="color:#94A3B8;">来源：深圳市发改委《2025–2027 具身智能行动计划》与留仙大道产业集群调研</span>
        </div>
        {svg_shenzhen_robot_valley()}
      </div>

      <div class="grid-2">
        <div class="card">
          <div class="h2-title"><span class="h2-dot"></span>南科大自动化与智能制造学院 (AIM) 四大硬核优势</div>
          <ul class="clean">
            <li><strong>顶配学术与院士引领：</strong>学院设有<strong>段广仁院士工作站（全驱系统方法）</strong>，聚焦控制理论与控制工程、模式识别与智能系统、导航制导与控制、智能制造工程四大方向，数理与控制底蕴深厚。</li>
            <li><strong>“南科盘古”实战基因：</strong>深圳首个完全由高校独立研发的人形机器人“南科盘古”，从图纸到整机落地仅用 <strong>10 个月</strong>，融合了校内多模态大模型与仿生臂原创算法，证明校内科研与工程转化极快。</li>
            <li><strong>全英文教学 + 书院导师制：</strong>全英文教材与课堂大幅降低阅读 arXiv 顶会论文、使用英文开源文档及申请海外名校 PhD 的门槛；本科生大二即可直接联系 PI 进组科研。</li>
            <li><strong>跨院系选课自由：</strong>自动化同学可无缝跨修计算机系（深度学习/NLP/强化学习）与机械系（机器人学/机电设计）核心课，天然适合打造“软硬兼修”复合栈。</li>
          </ul>
        </div>
        <div class="card-amber">
          <div class="h2-title"><span class="h2-dot"></span>如何把“深圳半小时产业圈”转化为个人降维打击优势？</div>
          <ul class="clean">
            <li><strong>硬件打样零摩擦：</strong>做开源机械臂（如 SO-ARM101）或自制小车时，华强北/南山供应链当天即可配齐舵机、摄像头、3D 打印件与 CNC 加工件，试错成本不到欧美高校的 1/5。</li>
            <li><strong>日常化实习与联培：</strong>无需等到大四寒暑假！大三课少时，完全可以在<strong>优必选、逐际动力、众擎、帕西尼、中科院深圳先进院、腾讯 Robotics X</strong> 开展每周 2–3 天的日常研发实习。</li>
            <li><strong>政策红利叠加：</strong>深圳 2025–2027 行动计划明确培育 10 家以上百亿估值具身企业、1,000 亿+ 产业规模，并配套高额人才补贴、算力券与大学生创新创业基金。</li>
            <li><strong>高频学术与产业交流：</strong>西丽湖论坛、深港机器人峰会、各大厂技术沙龙近在咫尺，主动去听报告并提问，是小白建立行业人脉的捷径。</li>
          </ul>
        </div>
      </div>

      <div class="card-dark" style="padding:9px 13px;">
        <p style="margin:0; font-size:10px;"><strong style="color:#FCD34D;">小白心态破冰：</strong>不要因为现在“不会写代码、没碰过硬件”而焦虑。自动化与具身智能是一个高度依赖<strong>工程迭代与系统整合</strong>的领域，南科大极其开放的科研氛围和周边密集的产业机会，意味着只要你从今天开始按图索骥，12 个月内就能超越绝大多数只会刷题的同龄人。</p>
      </div>
    """))

    # ==================== PAGE 10: 3-YEAR GROWTH BLUEPRINT (FROM SOPHOMORE) ====================
    pages.append(wrap_page(10, total, "CH.06", "南科大自动化大二起步·三年系统成长总路线图", f"""
      <div>
        <h1 class="h1-title">大二起步·三年六学期跃迁：从自动化小白到前沿复合人才总路线图</h1>
        <div class="h1-sub">核心原则：大二是专业分流与科研进组的黄金起跑线；坚持“工程速通 + 控制打底 + 数字多智能体与物理具身双线并进 + 每学期交付硬核开源项目”。</div>
      </div>

      <div class="chart-box">
        <div class="chart-title">
          <span>图 8：南科大自动化大二起步本科生三年六学期能力跃迁甘特图（大二上 → 大四下）</span>
          <span class="chart-src">培养目标：构建“自动控制 × 数字多智能体 × 物理具身智能”T型不可替代壁垒</span>
        </div>
        {svg_sustech_4yr_gantt()}
      </div>

      <div class="grid-2">
        <div class="card">
          <div class="h2-title"><span class="h2-dot"></span>大二上（工程破冰 × 首战 Agent）：补齐底座，快速拿正反馈</div>
          <ul class="clean">
            <li><strong>GPA 与专业课并重：</strong>吃透<strong>自动控制原理</strong>（PID/根轨迹/频域）、信号与系统及线性代数复盘（稳住 GPA ≥ 3.6/4.0）。</li>
            <li><strong>工程工具链 30 天速通：</strong>配好 Ubuntu 双系统/WSL2，熟练掌握 Linux、Git/GitHub、VS Code、Docker、Python/PyTorch 与 C++17 基础。</li>
            <li><strong>数字多智能体首战：</strong>调用大模型 API + MCP + LangGraph 做出 <strong>L1 多智能体科研助手</strong>，在 GitHub 发布完整英文 README。</li>
            <li><strong>提前锁定科研雷达：</strong>通读南科大 AIM/机械/CS 机器人方向导师主页与近两年顶会论文，明确大二下进组目标。</li>
          </ul>
        </div>
        <div class="card">
          <div class="h2-title"><span class="h2-dot teal"></span>大二下（双核发力 × 正式进组）：ROS 2 × 千元真机机械臂</div>
          <ul class="clean">
            <li><strong>控制与机器人通关：</strong>吃透现代控制理论（状态空间/LQR/卡尔曼滤波），系统攻克 <strong>ROS 2 (Humble/Jazzy)</strong>、Gazebo/MuJoCo 与 Nav2/MoveIt 2。</li>
            <li><strong>双线硬核项目落地：</strong>完成 <strong>L2 自主移动小车仿真</strong>，并组队组装千元级 <strong>L3 LeRobot SO-ARM101 开源机械臂</strong>，跑通遥操作与 ACT 模仿学习！</li>
            <li><strong>关键跃迁动作（进组）：</strong>大二下开学即携带 L1/L2 GitHub 作品集主动套磁南科大教授，<strong>正式进入课题组</strong>并申报国家级大创/攀登计划（报销硬件费）。</li>
          </ul>
        </div>
      </div>

      <div class="grid-2">
        <div class="card">
          <div class="h2-title"><span class="h2-dot indigo"></span>大三全年（前沿突破期）：具身大模型 × 强化学习 × 顶会/实习</div>
          <ul class="clean">
            <li><strong>算法深水区：</strong>掌握深度强化学习（PPO/SAC）、<strong>NVIDIA Isaac Lab</strong> 并行仿真训练、Diffusion Policy 与 <strong>VLA (OpenVLA / π<sub>0</sub>)</strong> 微调部署。</li>
            <li><strong>系统融合大杀器：</strong>完成 <strong>L4 RL Sim2Real</strong> 与 <strong>L5“LangGraph 多智能体编排 × 双臂 VLA 协同”</strong> 旗舰级项目，录制一镜到底演示视频。</li>
            <li><strong>科研与竞赛收割：</strong>冲击 ICRA/IROS/CoRL/RSS/NeurIPS 投稿（先从二作/Workshop 起步再冲一作）或参加 RoboMaster / 国际具身挑战赛。</li>
            <li><strong>升学/实习分水岭：</strong>大三下考出托福/雅思（出国党），或申请海内外顶级实验室<strong>暑研</strong> / 深圳机器人谷头部企业核心算法实习。</li>
          </ul>
        </div>
        <div class="card-dark">
          <div class="h2-title" style="color:#FFFFFF;"><span class="h2-dot"></span>大四全年（收官变现期）：毕设升维 × 顶级升学/高薪 Offer</div>
          <ul class="clean">
            <li><strong>毕业设计即代表作：</strong>将大三科研或企业实习课题直接深化为高质量毕业设计，力争产出顶会一作论文或高 Star 开源项目。</li>
            <li><strong>双轨精准冲刺：</strong>
              <br/>• <em>升学线：</em>大四上完成国内清北/上交/浙大/港三保研夏令营，或提交北美/欧洲/新加坡 Top PhD 申请。
              <br/>• <em>就业线：</em>秋招直投大疆、华为、腾讯 Robotics X、智元、宇树、优必选、逐际动力、银河通用等核心岗。</li>
            <li><strong>个人品牌复利：</strong>整理个人英文技术主页（GitHub Pages），集中展示 6 级项目视频、论文与开源 PR，成为面试官眼中的“降维打击选手”。</li>
          </ul>
        </div>
      </div>
    """))

    # ==================== PAGE 11: SELF-STUDY RESOURCE MATRIX ====================
    pages.append(wrap_page(11, total, "CH.06", "小白零基础自学资源宝典：从底层代码到具身大模型", f"""
      <div>
        <h1 class="h1-title">零基础自学资源宝典：五大核心模块精选公开课、教材与避坑指南</h1>
        <div class="h1-sub">95% 以上均为全球顶级高校与开源社区免费资源；按“先跑通最小闭环、再补数学推导”原则编排，杜绝劝退。</div>
      </div>

      <table>
        <thead>
          <tr>
            <th style="width:15%;">知识模块</th>
            <th style="width:27%;">零基础入门首选（免费/中文友好）</th>
            <th style="width:30%;">世界顶级进阶公开课与经典教材</th>
            <th style="width:28%;">检验通关标准（不做收藏家）</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>1. 工程与数理地基</strong><br/><span class="pill pill-dark">大二上速通</span></td>
            <td>• MIT <em>Missing Semester</em> (Linux/Git/Shell)<br/>• B站 <strong>3Blue1Brown</strong>《线性代数的本质》<br/>• 哈佛 <strong>CS50P</strong> (Python) / <strong>Cherno C++</strong></td>
            <td>• Gilbert Strang《线性代数导论》(MIT 18.06)<br/>• CMU <strong>15-213 CSAPP</strong> (计算机系统)<br/>• 《Effective Modern C++》</td>
            <td>能用 Linux + Git + Docker 管理代码；手写矩阵运算与 C++ 多线程通信无报错</td>
          </tr>
          <tr>
            <td><strong>2. 深度学习与数字多智能体</strong><br/><span class="pill pill-amber">高薪核心</span></td>
            <td>• 台大<strong>李宏毅</strong>《机器学习/生成式AI》<br/>• <strong>动手学深度学习 (d2l.ai)</strong> PyTorch版<br/>• DeepLearning.AI 免费短课 (MCP / LangGraph)</td>
            <td>• Andrej Karpathy <em>Zero to Hero</em> (手写 GPT)<br/>• Stanford <strong>CS224N / CS231N</strong><br/>• Anthropic / OpenAI 官方 Agent Engineering 指南</td>
            <td>手写 PyTorch 训练循环；用 LangGraph + MCP 写出带工具调用、记忆与评估的多智能体系统</td>
          </tr>
          <tr>
            <td><strong>3. 经典控制与机器人系统</strong><br/><span class="pill pill-teal">自动化护城河</span></td>
            <td>• B站 <strong>DR_CAN</strong>《自动控制/现代控制/卡尔曼滤波》<br/>• <strong>鱼香 ROS (FishROS)</strong>《动手学 ROS 2》</td>
            <td>• Kevin Lynch《<strong>Modern Robotics</strong>》(Coursera)<br/>• Russ Tedrake (MIT) <em>Underactuated Robotics</em><br/>• 高翔《视觉 SLAM 十四讲》</td>
            <td>用 Python/C++ 仿真倒立摆 LQR/MPC 稳定控制；独立配置 ROS 2 Nav2 + MoveIt 2 节点</td>
          </tr>
          <tr>
            <td><strong>4. 强化学习与物理仿真</strong><br/><span class="pill pill-indigo">Sim2Real 引擎</span></td>
            <td>• <strong>蘑菇书 (EasyRL)</strong> + <strong>动手学强化学习 (Hands-on RL)</strong><br/>• MuJoCo 官方 Python 教程</td>
            <td>• Sutton &amp; Barto《Reinforcement Learning》<br/>• UC Berkeley <strong>CS285</strong> (Sergey Levine)<br/>• <strong>NVIDIA Isaac Lab</strong> 官方文档与案例库</td>
            <td>在 MuJoCo 或 Isaac Lab 中用 PPO 训练机械臂抓取或四足机器人行走，理解域随机化</td>
          </tr>
          <tr>
            <td><strong>5. 模仿学习与具身 VLA</strong><br/><span class="pill pill-rose">2026 前沿</span></td>
            <td>• <strong>Hugging Face LeRobot</strong> 官方开源教程<br/>• Seeed Studio <strong>SO-ARM101</strong> 从零装机 Wiki</td>
            <td>• 精读核心论文：<strong>ACT</strong>, <strong>Diffusion Policy</strong>, <strong>OpenVLA</strong>, <strong>π<sub>0</sub>/π<sub>0.5</sub></strong>, <strong>GR00T N1</strong>, <strong>ViLLA</strong><br/>• GitHub: <span class="code-chip">awesome-physical-ai</span></td>
            <td>采集 50 条真机/仿真遥操作数据，成功训练并部署 ACT 或微调 OpenVLA 完成真实抓取</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2">
        <div class="card-amber">
          <div class="h2-title"><span class="h2-dot"></span>本科小白自学最易踩的五大“死坑” (避坑指南)</div>
          <ul class="clean">
            <li><strong>坑 1：死啃厚书不敲代码。</strong>任何教程看超过 2 小时不写代码都是无效学习；先跑通 GitHub 官方 Demo，再带着报错回头看原理。</li>
            <li><strong>坑 2：在 Windows 上硬折腾机器人环境。</strong>ROS 2、Isaac Lab、LeRobot 原生属于 <strong>Ubuntu Linux</strong>，大二第一周就配好 Ubuntu 22.04/24.04 双系统，省下 500 小时无效配环境时间。</li>
            <li><strong>坑 3：沉迷调 Prompt，忽视 C++ 与控制数学。</strong>Prompt 工程师已迅速贬值，自动化同学的核心溢价在于“懂大模型 + 懂实时控制 + 懂底层系统”。</li>
            <li><strong>坑 4：盲目购买昂贵开发板/套件吃灰。</strong>先在 MuJoCo / Gazebo / Isaac Sim 免费仿真跑通，真正需要真机时再买千元级 SO-ARM101 或复用实验室硬件。</li>
            <li><strong>坑 5：闭门造车不输出。</strong>每个项目必须写清楚英文 README、架构图与 30 秒 Demo 视频，这是进组、申研和拿大厂面试的硬通货。</li>
          </ul>
        </div>
        <div class="card">
          <div class="h2-title"><span class="h2-dot teal"></span>高效利用 AI 编程工具加速 3× 自学闭环</div>
          <p style="margin-bottom:5px;">2026 年的本科小白绝不能用 2016 年的方式死记语法，但要防止沦为“只会复制粘贴的空壳”：</p>
          <ul class="clean">
            <li><strong>把 AI 当作 24 小时苏格拉底导师：</strong>遇到公式推导（如卡尔曼增益、Flow Matching 损失函数）或 C++ 指针报错，让 AI 逐行解释原理并出 3 道变式题考你。</li>
            <li><strong>强制“手写核心 20%”原则：</strong>脚手架、数据可视化脚本可交给 Coding Agent 生成，但<strong>控制律、神经网络 Forward、状态机流转</strong>必须自己逐行读懂并能闭卷复现。</li>
            <li><strong>建立个人 Obsidian / GitHub 知识库：</strong>每读一篇 VLA 或 Multi-Agent 论文，用“问题→核心架构→实验缺陷→可复现思路”四段式沉淀笔记，大三套磁直接甩链接。</li>
          </ul>
        </div>
      </div>
    """))

    # ==================== PAGE 12: 6-LEVEL PROGRESSIVE PROJECTS ====================
    pages.append(wrap_page(12, total, "CH.06", "六级阶梯式硬核实战项目路线：从千元桌面臂到多智能体协同", f"""
      <div>
        <h1 class="h1-title">六级阶梯式实战项目矩阵：把简历打造成“面试官无法拒绝”的作品集</h1>
        <div class="h1-sub">从纯软件 0 元起步，到千元级开源硬件，再到“数字多智能体 × 物理具身双臂协同”的工业级架构，每级项目环环相扣、逐步封神。</div>
      </div>

      <div class="grid-2">
        <div class="card-white">
          <div class="h2-title"><span class="step-badge">1</span>L1 · 基于 MCP 的多智能体自动化科研与代码助手</div>
          <p><span class="pill pill-dark">大二上（前2月）</span> <span class="pill pill-amber">预算 ¥0</span> <span class="code-chip">Python</span> <span class="code-chip">MCP</span> <span class="code-chip">LangGraph</span></p>
          <p style="margin-top:4px;"><strong>项目内容：</strong>构建 3 个协作 Agent（arXiv 论文检索 Agent + 公式推导总结 Agent + Python 仿真脚本验证 Agent），通过 MCP 协议读写本地文献库并在沙箱中自动运行代码画图。</p>
          <p style="margin-top:3px;"><strong>交付标准：</strong>完整状态机架构图 + 20 篇自动化/具身论文自动评测报告 + GitHub 开源。</p>
        </div>

        <div class="card-white">
          <div class="h2-title"><span class="step-badge">2</span>L2 · ROS 2 + Nav2 自主移动机器人在环仿真与实车</div>
          <p><span class="pill pill-dark">大二上末–下初</span> <span class="pill pill-teal">预算 ¥0–800</span> <span class="code-chip">ROS 2</span> <span class="code-chip">C++</span> <span class="code-chip">SLAM</span></p>
          <p style="margin-top:4px;"><strong>项目内容：</strong>在 Gazebo/Isaac Sim 中搭建带激光雷达与深度相机的差速小车，跑通 SLAM 建图、Nav2 自主避障导航，并用 C++ 实现自定义 MPC 轨迹跟踪控制器（对比 PID 误差）。</p>
          <p style="margin-top:3px;"><strong>交付标准：</strong>动态障碍物避障对比视频 + 轨迹跟踪误差定量曲线 + 完整 ROS 2 功能包。</p>
        </div>

        <div class="card-white">
          <div class="h2-title"><span class="step-badge">3</span>L3 · LeRobot SO-ARM101 千元开源机械臂模仿学习</div>
          <p><span class="pill pill-dark">大二下</span> <span class="pill pill-amber">预算 ~¥1,500</span> <span class="code-chip">LeRobot</span> <span class="code-chip">ACT</span> <span class="code-chip">PyTorch</span></p>
          <p style="margin-top:4px;"><strong>项目内容：</strong>3D 打印并组装 Hugging Face 生态最火的 6 轴开源主从机械臂 <strong>SO-ARM101</strong>（深圳供应链极易配齐），主从遥操作采集 50–100 条双视角数据，训练 <strong>ACT / Diffusion Policy</strong> 实现真实桌面物体分拣与叠放！</p>
          <p style="margin-top:3px;"><strong>交付标准：</strong>真机一镜到底 10 次连续抓取成功率统计（目标 ≥85%）+ Hugging Face 数据集开源。</p>
        </div>

        <div class="card-white">
          <div class="h2-title"><span class="step-badge">4</span>L4 · Isaac Lab / MuJoCo 强化学习与 Sim2Real 迁移</div>
          <p><span class="pill pill-dark">大三上</span> <span class="pill pill-indigo">算力：校内GPU</span> <span class="code-chip">Isaac Lab</span> <span class="code-chip">PPO</span> <span class="code-chip">DR</span></p>
          <p style="margin-top:4px;"><strong>项目内容：</strong>基于开源 <span class="code-chip">isaac_so_arm101</span> 或 Unitree Go2/G1 仿真环境，在 4,096 个并行物理环境中用 PPO 训练强化学习策略；引入质量/摩擦/延迟<strong>域随机化 (Domain Randomization)</strong>，探索 Sim2Real 零样本迁移。</p>
          <p style="margin-top:3px;"><strong>交付标准：</strong>TensorBoard 奖励收敛曲线 + 抗外力推搡/扰动鲁棒性对比视频 + 策略导出 ONNX/TensorRT。</p>
        </div>

        <div class="card-amber">
          <div class="h2-title"><span class="step-badge">5</span>L5 · 旗舰杀手锏：数字多智能体 × 物理双臂 VLA 协同系统</div>
          <p><span class="pill pill-amber">大三下 · 核心王牌</span> <span class="code-chip">LangGraph</span> <span class="code-chip">MCP-to-ROS2</span> <span class="code-chip">OpenVLA / π0</span></p>
          <p style="margin-top:4px;"><strong>项目内容：</strong>完美打通本白皮书核心架构！上层用 <strong>LangGraph 多智能体</strong>接收自然语言复杂指令（如“整理实验台并按颜色分类装盒”），经 VLM 场景解析与任务拆解，通过 <strong>MCP-to-ROS2 总线</strong>调度下层双臂 SO-ARM101（运行微调 VLA 或技能库）协同执行，并在抓取掉落时触发视觉反思 Agent 自主重试！</p>
          <p style="margin-top:3px;"><strong>交付标准：</strong>端到端长程任务一镜到底演示 + 系统延迟/成功率消融实验报告，<strong>直接对标顶会 Demo 与大厂 SSP 面试</strong>。</p>
        </div>

        <div class="card-dark">
          <div class="h2-title" style="color:#FFFFFF;"><span class="step-badge" style="background:#F59E0B; color:#0B1120;">6</span>L6 · 顶会论文复现、开源 PR 与毕设升维</div>
          <p><span class="pill pill-teal">大四</span> <span class="code-chip">ICRA/CoRL/RSS</span> <span class="code-chip">Open-Source Contributor</span></p>
          <p style="margin-top:4px;"><strong>项目内容：</strong>向 <span class="code-chip">huggingface/lerobot</span>、<span class="code-chip">isaac-sim/IsaacLab</span> 或主流 Agent 框架提交真实 Bug 修复/新特性 PR；结合南科大课题组或深圳企业实习，针对“触觉融合 VLA”或“多机 A2A 调度防死锁”做出原创改进并投稿顶会。</p>
          <p style="margin-top:3px;"><strong>交付标准：</strong>可验证的开源 Merged PR 记录 + 1 篇顶会一作/共一论文（或企业真实产线落地案例）。</p>
        </div>
      </div>

      <div class="card-teal" style="padding:8px 12px;">
        <p style="margin:0; font-size:9.8px;"><strong>硬件与算力省钱攻略：</strong>L1/L2/L4 均可完全免费或依托南科大校内算力集群完成；L3/L5 的 SO-ARM101 套件可与 2–3 位同学组队 AA（人均仅 ¥500），或通过申请<strong>南科大“大创/攀登计划”经费</strong>全额报销硬件采购费！</p>
      </div>
    """))

    # ==================== PAGE 13: RESEARCH, COMPETITIONS & INTERNSHIPS ====================
    pages.append(wrap_page(13, total, "CH.07", "本科科研进组、竞赛规划与深圳实习全攻略", f"""
      <div>
        <h1 class="h1-title">实战突围：南科大科研进组套磁、高含金量竞赛与机器人谷实习 playbook</h1>
        <div class="h1-sub">本科阶段最拉开差距的不是多考了 2 分选修课，而是“大二进对实验室、大三打赢高价值竞赛、大三暑期拿到头部企业/名校暑研背书”。</div>
      </div>

      <div class="grid-2">
        <div class="card">
          <div class="h2-title"><span class="h2-dot"></span>南科大本科进组“三步黄金套磁法”（大二最佳）</div>
          <ul class="clean">
            <li><strong>Step 1 精准筛导师：</strong>浏览南科大自动化与智能制造学院 (AIM)、机械系、计算机系官网，锁定近 2 年在 <strong>ICRA / IROS / TRO / CoRL / RSS / CVPR / NeurIPS</strong> 持续发文的青年活跃教授（助理/副教授往往带学生最细、产出最快）。</li>
            <li><strong>Step 2 带着“投名状”写信：</strong>切忌群发“老师我对机器人很感兴趣”。读懂导师最新 2 篇论文，复现其中一段代码或附上你的 <strong>L1/L2 GitHub 链接</strong>，用简洁英文/中文写明：<em>“我每周可投入 15 小时，已掌握 Linux/ROS 2/PyTorch，希望能协助组里学长做仿真或真机数据采集。”</em></li>
            <li><strong>Step 3 进组后快速拿结果：</strong>前 3 个月甘当靠谱的“工程大腿”（帮学长搭环境、采数据、跑 baseline 消融），迅速赢得信任后，主动争取大三独立负责一个子课题冲刺一作！</li>
          </ul>
        </div>
        <div class="card-white">
          <div class="h2-title"><span class="h2-dot teal"></span>本科竞赛分级指南：把时间花在刀刃上</div>
          <table>
            <thead>
              <tr>
                <th style="width:28%;">竞赛层级与名称</th>
                <th style="width:36%;">核心锻炼能力</th>
                <th style="width:36%;">对升学/求职含金量</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><strong>S 级 · 国际学术挑战赛</strong><br/>ICRA / IROS / CVPR 具身操作与导航 Challenge</td>
                <td>VLA/RL 算法创新、仿真泛化、极高工程严谨度</td>
                <td><span class="pill pill-amber">降维打击</span> 海外 PhD 与头部具身公司直接免初筛</td>
              </tr>
              <tr>
                <td><strong>A 级 · 硬核工程顶赛</strong><br/>RoboMaster 机甲大师 / 全国智能车竞赛</td>
                <td>嵌入式 C++、实时控制、视觉自瞄、高强度团队协作</td>
                <td><span class="pill pill-teal">大疆/硬件大厂最爱</span> 极强工程背书，但注意平衡 GPA</td>
              </tr>
              <tr>
                <td><strong>A 级 · 科研创新基金</strong><br/>大创 (国家级) / 广东“攀登计划”</td>
                <td>完整课题立项、经费报销硬件 (SO-ARM101)、论文孵化</td>
                <td><span class="pill pill-indigo">零成本买硬件</span> 既拿经费又拿保研加分</td>
              </tr>
              <tr>
                <td><strong>慎选 · 纯 PPT 商业赛</strong></td>
                <td>偏向商业计划书包装，缺乏底层代码与硬件壁垒</td>
                <td><span class="pill pill-rose">控制时间</span> 仅作补充，切勿占用核心研发时间</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <div class="card-amber">
        <div class="h2-title"><span class="h2-dot"></span>深圳“机器人谷”实习地图与投递策略（大三下 / 大四上）</div>
        <div class="grid-3" style="margin-top:4px;">
          <div class="card-white" style="padding:8px 9px;">
            <div style="font-weight:700; color:#0F172A; font-size:10px; margin-bottom:3px;">第一梯队：具身与人形独角兽</div>
            <p style="font-size:9.2px;"><strong>优必选、逐际动力、众擎、智平方、帕西尼、越疆</strong>（南山/留仙大道）。节奏极快、真机管够，本科实习生直接接触全身运控、灵巧手触觉与 VLA 落地，留用率高。</p>
          </div>
          <div class="card-white" style="padding:8px 9px;">
            <div style="font-weight:700; color:#0F172A; font-size:10px; margin-bottom:3px;">第二梯队：顶级科技大厂研究院</div>
            <p style="font-size:9.2px;"><strong>大疆创新、腾讯 Robotics X、华为 2012 实验室/具身智能、比亚迪具身团队</strong>。平台光环极强，体系规范，最适合冲刺大厂校招 SP/SSP 或攒强力工业界推荐信。</p>
          </div>
          <div class="card-white" style="padding:8px 9px;">
            <div style="font-weight:700; color:#0F172A; font-size:10px; margin-bottom:3px;">第三梯队：国家级科研院所</div>
            <p style="font-size:9.2px;"><strong>中科院深圳先进院 (SIAT)、鹏城实验室、深港微电子/人工智能研究院</strong>。算力充沛、学术导向强，最适合计划申海外 PhD 或国内顶校直博的同学发顶会论文。</p>
          </div>
        </div>
      </div>

      <div class="card-dark" style="padding:9px 13px;">
        <p style="margin:0; font-size:9.8px;"><strong style="color:#FCD34D;">实习面试通关秘诀：</strong>本科生去面试具身/多智能体实习，面试官并不指望你懂所有前沿数学，而是最看重三点：<strong>① 算法基础</strong>（LeetCode 150 题高频 + PyTorch 手撕模块）、<strong>② 项目真实度</strong>（现场演示你的 SO-ARM101 或 LangGraph Demo 视频，讲清你解决过的最棘手 Bug）、<strong>③ 动手自驱力</strong>（能在 Linux 下独立查文档定位问题）。</p>
      </div>
    """))

    # ==================== PAGE 14: GRADUATE STUDY STRATEGY ====================
    pages.append(wrap_page(14, total, "CH.08", "未来升学战略：国内顶尖保研/直博 vs 海外名校 PhD/MS", f"""
      <div>
        <h1 class="h1-title">升学决策地图：读研还是直博？国内顶校 vs 海外名校全景对标</h1>
        <div class="h1-sub">在“多智能体 × 具身智能”领域，高阶算法与前沿研究岗位高度青睐硕士与博士学历；南科大的国际化基因赋予你国内与海外“双轨通吃”的独特选择权。</div>
      </div>

      <div class="grid-2">
        <div class="card">
          <div class="h2-title"><span class="h2-dot"></span>路径 A：国内顶尖高校保研 / 直博（性价比极高）</div>
          <p style="margin-bottom:5px;">2026 年中国已成为全球具身智能论文与产业双中心，国内顶尖实验室的真机硬件、算力与产业转化资源已不逊于海外：</p>
          <ul class="clean">
            <li><strong>清华系：</strong>交叉信息院 (IIIS) / 自动化系 / 计算机系（高阳、陈建宇、弋力、许华哲、赵行等团队），VLA/RL/人形全栈顶级，直博竞争极激烈，需专业前 5–10% + 顶会论文。</li>
            <li><strong>北大 / 上交 / 浙大：</strong>北大前沿计算中心（王鹤/银河通用、董豪）、上海交大（卢策吾/穹彻）、浙大（高飞/无人机与具身、熊蓉）、上海 AI Lab 联培，学术与创业氛围极浓。</li>
            <li><strong>港三校 (港大/港中文/港科大) &amp; 南科大本校直博：</strong>离深圳机器人谷 30 分钟车程，全英文全奖 PhD，产学研直通大湾区产业集群，对南科大高 GPA + 强科研本科生极为友好。</li>
          </ul>
        </div>
        <div class="card">
          <div class="h2-title"><span class="h2-dot teal"></span>路径 B：海外顶级名校 PhD / Research MS（全球视野）</div>
          <p style="margin-bottom:5px;">瞄准北美硅谷顶级实验室（Physical Intelligence / Figure / DeepMind / OpenAI / NVIDIA）或全球顶尖教职，海外 PhD 仍具备不可替代的跳板价值：</p>
          <ul class="clean">
            <li><strong>美国四大 (CS/Robotics)：</strong><strong>Stanford</strong> (Chelsea Finn / Shuran Song / Fei-Fei Li)、<strong>UC Berkeley</strong> (Sergey Levine / Pieter Abbeel / Ken Goldberg)、<strong>CMU RI</strong> (机器人学院全球第一)、<strong>MIT CSAIL</strong> (Russ Tedrake / Pulkit Agrawal)。</li>
            <li><strong>欧洲与亚太强校（全奖/低学费/签证友好）：</strong><strong>ETH Zurich</strong> (Marco Hutter 腿足具身全球泰斗)、<strong>TU Munich</strong>、<strong>NUS / NTU</strong> (新加坡国立/南洋理工，具身与多智能体崛起极快)、<strong>KAIST</strong> (韩国顶尖机器人重镇)。</li>
            <li><strong>Research MS 过渡跳板：</strong>若大四暂缺顶会一作，可申请 CMU MSR / ETH MSc Robotics / 港新研究型硕士，用 2 年产出顶会再转申北美 Top PhD。</li>
          </ul>
        </div>
      </div>

      <div class="card-white">
        <div class="h2-title"><span class="h2-dot indigo"></span>三大升学目标硬性门槛与时间线总表</div>
        <table>
          <thead>
            <tr>
              <th style="width:20%;">目标赛道</th>
              <th style="width:15%;">GPA 建议</th>
              <th style="width:25%;">科研与论文核心门槛</th>
              <th style="width:18%;">语言 / 标化</th>
              <th style="width:22%;">关键时间节点</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>北美 Top 10 PhD</strong><br/>(Stanford/CMU/UCB/MIT)</td>
              <td><strong>≥ 3.8 / 4.0</strong></td>
              <td>1–2 篇顶会一作 (CoRL/RSS/ICRA/NeurIPS/CVPR) + <strong>海外名导强推信</strong></td>
              <td>TOEFL ≥ 100<br/>(口语 ≥ 23)</td>
              <td>大三寒假套暑研 → 大三暑期海外暑研 → 大四 12 月递交申请</td>
            </tr>
            <tr>
              <td><strong>欧陆 / 港新顶尖 PhD</strong><br/>(ETH/NUS/NTU/港三)</td>
              <td><strong>≥ 3.6 / 4.0</strong></td>
              <td>1 篇顶会论文或高质量开源代表作 + 强工程/仿真能力</td>
              <td>TOEFL ≥ 95 或<br/>IELTS ≥ 7.0</td>
              <td>大三下联系目标 PI 面试 → 大四上 10–12 月首轮申请</td>
            </tr>
            <tr>
              <td><strong>国内顶校保研/直博</strong><br/>(清北/上交/浙大/南科大)</td>
              <td><strong>专业前 10–15%</strong></td>
              <td>南科大校内科研经历 + 1 篇在投/录用论文 + 国家级竞赛/大创</td>
              <td>CET-6 ≥ 550<br/>(英文面试流利)</td>
              <td>大三下 5–7 月夏令营 → 大四上 9 月预推免与正式推免</td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="card-amber" style="padding:9px 12px;">
        <div class="h2-title"><span class="h2-dot"></span>本科直博 vs 先读硕士 vs 直接就业：如何做理性决策？</div>
        <p style="margin:0; font-size:9.8px;"><strong>① 强烈建议读研/读博的情况：</strong>立志做 VLA 基座算法、强化学习前沿研究、世界模型或进入顶薪研究院（华为天才少年/腾讯 Robotics X/北美 Frontier Lab）——硕士是算法岗标配，博士是科研领军入场券。<strong>② 可直接本科就业的情况：</strong>极度热爱系统工程落地（C++/ROS 2/嵌入式/多智能体全栈架构），且大三已在大疆、优必选、逐际动力等斩获核心转正 Offer，可先工作 2 年积累产业红利再决定是否深造。</p>
      </div>
    """))

    # ==================== PAGE 15: CAREER OUTLOOK & COMPENSATION ====================
    pages.append(wrap_page(15, total, "CH.09", "职业前瞻、核心岗位谱系与 2026–2035 薪资复利地图", f"""
      <div>
        <h1 class="h1-title">职业前瞻与薪资地图：未来十年最具复利价值的五大黄金岗位</h1>
        <div class="h1-sub">据 Levels.fyi 2026年11月最新统计，深圳与上海 AI 工程师综合年包中位数已突破 $82K–$85K（约 ¥59–61 万），美国应用 AI 工程师中位数达 $250K，具身与多智能体复合人才享有显著结构性溢价。</div>
      </div>

      <div class="chart-box">
        <div class="chart-title">
          <span>图 9：2026–2035“数字多智能体 × 物理具身智能”核心研发岗位综合年包对比（中国一线 vs 美国硅谷）</span>
          <span class="chart-src">来源：Levels.fyi (Nov 2026), 2026 秋招大厂/具身独角兽公开薪资与猎头调研综合测算</span>
        </div>
        {svg_compensation_trajectory()}
      </div>

      <div class="card-white">
        <div class="h2-title"><span class="h2-dot"></span>2026–2035 五大核心高薪岗位谱系与自动化适配度</div>
        <table>
          <thead>
            <tr>
              <th style="width:20%;">核心岗位名称</th>
              <th style="width:25%;">核心工作职责</th>
              <th style="width:25%;">必备硬核技能栈</th>
              <th style="width:16%;">国内应届硕/博年包</th>
              <th style="width:14%;">10 年抗替代性</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>1. 具身智能算法工程师 (VLA / RL)</strong></td>
              <td>VLA 模型微调、强化学习运动策略、Sim2Real 真机部署</td>
              <td>PyTorch, Isaac Lab, MuJoCo, OpenVLA/π<sub>0</sub>, PPO/Diffusion</td>
              <td>硕 <strong>¥50–75W</strong><br/>博 <strong>¥85–150W+</strong></td>
              <td><span class="pill pill-amber">极强 ★★★★★</span></td>
            </tr>
            <tr>
              <td><strong>2. 全身运动控制与规划 (WBC / MPC)</strong></td>
              <td>双足/人形动态平衡、力位混合控制、灵巧手抓取规划</td>
              <td>C++17, ROS 2, MPC/QP, Pinocchio, 控制理论, 实时 Linux</td>
              <td>硕 <strong>¥45–68W</strong><br/>博 <strong>¥75–120W</strong></td>
              <td><span class="pill pill-amber">极强 ★★★★★</span></td>
            </tr>
            <tr>
              <td><strong>3. 多智能体系统架构师 (Agentic Systems)</strong></td>
              <td>企业/工业多智能体集群编排、MCP/A2A 协议、高可靠评测与沙箱</td>
              <td>Python/Go, LangGraph, MCP, A2A, 分布式系统, Evals</td>
              <td>硕 <strong>¥45–70W</strong><br/>博 <strong>¥80–130W</strong></td>
              <td><span class="pill pill-teal">很强 ★★★★☆</span></td>
            </tr>
            <tr>
              <td><strong>4. 具身仿真与世界模型数据工程师</strong></td>
              <td>大规模物理仿真资产生成、合成数据管线、Cosmos/Omniverse</td>
              <td>Isaac Sim, USD, 3D 视觉/渲染, Python/C++, 分布式集群</td>
              <td>硕 <strong>¥42–65W</strong><br/>博 <strong>¥70–110W</strong></td>
              <td><span class="pill pill-teal">很强 ★★★★☆</span></td>
            </tr>
            <tr>
              <td><strong>5. 机器人软硬协同系统工程师</strong></td>
              <td>端侧 TensorRT 加速、传感器融合、硬件在环与整机量产落地</td>
              <td>C++, CUDA/TensorRT, Jetson Thor, CAN/EtherCAT, Linux</td>
              <td>本 <strong>¥28–42W</strong><br/>硕 <strong>¥40–60W</strong></td>
              <td><span class="pill pill-indigo">稳健 ★★★★☆</span></td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="grid-2">
        <div class="card">
          <div class="h2-title"><span class="h2-dot teal"></span>为什么“双栖人才”享有 30%–50% 的跳槽与晋升溢价？</div>
          <p>产业界正在发生剧烈的人才断层：纯算法研究员写的 Python 代码跑在真机上延迟高达 300ms 导致机器人摔倒；纯传统机电控制工程师不懂多模态大模型与 Agent 编排。<strong>既能用 LangGraph/VLA 搭大脑、又能用 C++/MPC 调通底层控制闭环的南科大自动化复合人才</strong>，在 2028–2035 年将是每家头部企业争抢的 Tech Lead 候选人。</p>
        </div>
        <div class="card-dark">
          <div class="h2-title" style="color:#FFFFFF;"><span class="h2-dot"></span>从工程师到技术合伙人：2030+ 创业与股权跃迁窗口</div>
          <p>2026 年只是具身智能的“2008 年智能手机时刻”。未来 5–8 年，真正百花齐放的不仅是整机巨头，更是<strong>垂直行业“多智能体 × 具身应用集成商”</strong>（如面向半导体、化工、生物制药、特种巡检的整套软硬方案）。本科期间在深圳积累的技术栈、校友网络与供应链认知，将成为你 28–35 岁实现财务与事业非线性跃迁的超级杠杆。</p>
        </div>
      </div>
    """))

    # ==================== PAGE 16: 90-DAY KICKSTART CHECKLIST ====================
    pages.append(wrap_page(16, total, "CH.10", "小白立刻启动的 90 天行动清单与十年复利结语", f"""
      <div>
        <h1 class="h1-title">拒绝拖延：南科大自动化大二小白“今晚就能启动”的 90 天破冰行动清单</h1>
        <div class="h1-sub">大二至大四的三年跃迁必须拆解为未来 12 周可执行、可勾选的具体动作。每完成一个勾选框，你就比昨天更接近前沿阵营。</div>
      </div>

      <div class="grid-3">
        <div class="card-white">
          <div class="h2-title"><span class="h2-dot"></span>第 1–30 天：环境与语言破冰</div>
          <div class="check-item"><div class="check-box"></div><div>在电脑上安装 <strong>Ubuntu 22.04/24.04</strong> 双系统（或 WSL2 + Docker），配好 VS Code 与终端。</div></div>
          <div class="check-item"><div class="check-box"></div><div>学完 MIT <em>Missing Semester</em> 前 4 讲，注册 <strong>GitHub</strong> 账号并提交人生前 10 次 Commit。</div></div>
          <div class="check-item"><div class="check-box"></div><div>用 Python 完成 30 道基础语法与 NumPy 矩阵练习，刷完 3Blue1Brown 线性代数全集。</div></div>
          <div class="check-item"><div class="check-box"></div><div>在 B 站看 <strong>DR_CAN</strong>《自动控制原理》前 10 讲，用 Python 仿真写出一个 PID 弹簧阻尼系统。</div></div>
          <div class="check-item"><div class="check-box"></div><div>搭建个人笔记库（Obsidian / Notion），开启每周一次的“技术复盘日志”。</div></div>
        </div>

        <div class="card-white">
          <div class="h2-title"><span class="h2-dot teal"></span>第 31–60 天：数字多智能体首战</div>
          <div class="check-item"><div class="check-box"></div><div>学习 PyTorch 基础张量与反向传播（d2l.ai 前 4 章），跑通 MNIST 图像分类训练脚本。</div></div>
          <div class="check-item"><div class="check-box"></div><div>完成 DeepLearning.AI 的 <strong>MCP 与 LangGraph</strong> 免费入门短课，理解 Tool Calling 与状态机。</div></div>
          <div class="check-item"><div class="check-box"></div><div>交付 <strong>L1 项目：多智能体科研文献助手</strong>（自动抓取 arXiv 具身论文 + 总结对比表），上传 GitHub。</div></div>
          <div class="check-item"><div class="check-box"></div><div>开始 <strong>鱼香 ROS 2</strong> 教程，跑通乌龟仿真、Topic 发布订阅与 Service 通信节点。</div></div>
          <div class="check-item"><div class="check-box"></div><div>去南科大自动化学院官网通读 5 位机器人方向教授的主页与近两年代表论文摘要。</div></div>
        </div>

        <div class="card-white">
          <div class="h2-title"><span class="h2-dot indigo"></span>第 61–90 天：物理仿真与真机触电</div>
          <div class="check-item"><div class="check-box"></div><div>安装 <strong>MuJoCo</strong>（或 Gazebo），加载一个机械臂 URDF 模型并用 Python 控制关节轨迹运动。</div></div>
          <div class="check-item"><div class="check-box"></div><div>克隆 <strong>Hugging Face LeRobot</strong> 仓库，跑通官方仿真环境的数据回放与 ACT 策略评测 Demo。</div></div>
          <div class="check-item"><div class="check-box"></div><div>找 1–2 位志同道合的南科大同学组队，调研 <strong>SO-ARM101</strong> 开源机械臂 BOM 清单或准备大创申请。</div></div>
          <div class="check-item"><div class="check-box"></div><div>线下参加 1 次深圳南山/西丽湖的机器人技术沙龙或校内学术报告，并主动向讲者提 1 个问题。</div></div>
          <div class="check-item"><div class="check-box"></div><div>整理 90 天成果，发一封高质量英文/中文套磁信给心仪的南科大教授，迈出科研第一步！</div></div>
        </div>
      </div>

      <div class="card-amber">
        <div class="h2-title"><span class="h2-dot"></span>AI 高速迭代时代的“反脆弱”四大底层心法</div>
        <div class="grid-2" style="margin-top:4px;">
          <ul class="clean" style="margin:0;">
            <li><strong>1. 追逐不变的物理与数学规律：</strong>具体框架（LangChain/某个模型版本）18 个月就会过时，但<strong>线性代数、控制论、强化学习思想、操作系统与分布式架构</strong> 20 年不过时。</li>
            <li><strong>2. 保持“端到端闭环”的工程洁癖：</strong>永远追求让代码在真实物理或仿真环境中跑起来、看到量化指标提升，拒绝停留在概念和 PPT 上。</li>
          </ul>
          <ul class="clean" style="margin:0;">
            <li><strong>3. 善用杠杆而非蛮干：</strong>南科大的全英文资源、校内算力、深圳留仙大道的硬件供应链与开源社区，是你免费拥有的超级杠杆，务必主动借力。</li>
            <li><strong>4. 用十年复利对抗短期焦虑：</strong>不必和今天的大神比起点，只需确保自己每 90 天交付一个比上一阶段更硬核的系统。大二至大四 3 年 12 个季度，足以完成阶层与认知的双重跃迁。</li>
          </ul>
        </div>
      </div>

      <div class="card-dark" style="padding:14px 18px; margin-top:auto;">
        <div style="display:flex; justify-content:space-between; align-items:center; gap:16px;">
          <div style="flex:1;">
            <div style="font-size:12.5px; font-weight:700; color:#FCD34D; margin-bottom:4px;">结语：在数字智能溢出物理世界的黄金十年，成为定义时代的那 1%</div>
            <p style="font-size:10px; line-height:1.55; margin:0; color:#E2E8F0;">
              十年前，最幸运的本科生在移动互联网浪潮中写下了第一行 App 代码；今天，站在 2026 年的深圳留仙大道，
              你正身处人类历史上规模最宏大的技术交汇点——<strong>数字世界的多智能体群智</strong>正在被赋予<strong>物理世界的具身躯体</strong>。
              你不需要等到“完全准备好”才出发；合上这份白皮书，打开终端，写下你的第一行代码。未来十年，属于既仰望大模型星空、又脚踏控制论大地的南科大自动化人。
            </p>
          </div>
          <div style="border-left:1px solid #334155; padding-left:14px; text-align:right; min-width:130px;">
            <div style="font-size:16px; font-weight:700; color:#FFFFFF;">2026 → 2035</div>
            <div style="font-size:8.8px; color:#5EEAD4; margin-top:2px;">SUSTech Automation</div>
            <div style="font-size:8.5px; color:#94A3B8; margin-top:2px;">Multi-Agent × Embodied AI</div>
          </div>
        </div>
      </div>
    """))

    return pages


def compile_pdf():
    pages = build_pages()
    html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8"/>
  <title>数字世界多智能体 × 物理世界具身机器人：高附加值产业全景与南科大自动化本科成长战略白皮书 (2026–2035)</title>
  <style>{CSS}</style>
</head>
<body>
  {''.join(pages)}
</body>
</html>
"""
    OUT_HTML.parent.mkdir(parents=True, exist_ok=True)
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    OUT_HTML.write_text(html_doc, encoding="utf-8")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 794, "height": 1123})
        page.goto(f"file://{OUT_HTML}", wait_until="networkidle")
        page.evaluate("() => document.fonts.ready")

        # Audit overflow for every single page
        audit = page.evaluate("""() => {
            const sections = Array.from(document.querySelectorAll('section.page'));
            return sections.map((sec, idx) => {
                const body = sec.querySelector('.page-body');
                return {
                    page: idx + 1,
                    secScroll: sec.scrollHeight,
                    secClient: sec.clientHeight,
                    bodyScroll: body ? body.scrollHeight : sec.scrollHeight,
                    bodyClient: body ? body.clientHeight : sec.clientHeight
                };
            });
        }""")

        print("=== PAGE OVERFLOW AUDIT ===")
        has_overflow = False
        for row in audit:
            sec_ok = row["secScroll"] <= row["secClient"]
            body_ok = row["bodyScroll"] <= row["bodyClient"]
            status = "OK" if (sec_ok and body_ok) else "OVERFLOW!"
            if not (sec_ok and body_ok):
                has_overflow = True
            print(
                f"Page {row['page']:02d}: "
                f"page(scroll={row['secScroll']}/client={row['secClient']}) | "
                f"body(scroll={row['bodyScroll']}/client={row['bodyClient']}) -> {status}"
            )

        # Render PDF
        page.pdf(
            path=str(OUT_PDF),
            format="A4",
            print_background=True,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
        )

        # Capture per-page PNG previews for visual QA
        sections = page.locator("section.page")
        count = sections.count()
        for i in range(count):
            sections.nth(i).screenshot(path=str(PREVIEW_DIR / f"page_{i+1:02d}.png"))

        browser.close()

    print(f"\nPDF written to: {OUT_PDF} ({OUT_PDF.stat().st_size / 1024:.1f} KB)")
    print(f"PNG previews written to: {PREVIEW_DIR} ({count} pages)")
    if has_overflow:
        sys.exit(1)


if __name__ == "__main__":
    compile_pdf()
