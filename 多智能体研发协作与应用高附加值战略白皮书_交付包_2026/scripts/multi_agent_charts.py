# -*- coding: utf-8 -*-
"""
Vector SVG Chart Generators for Multi-Agent Strategy & SUSTech AIM Whitepaper (2026-2035).
10 pure-vector charts with locked viewBox dimensions for zero-overflow A4 layout.
Palette: Obsidian Titanium (#0B132B), Cobalt Steel (#1D4ED8), Forge Amber (#D95D24),
Emerald Teal (#0F766E), Royal Purple (#6D28D9).
"""
import math

FONT = "'Noto Sans CJK SC', 'Noto Sans', 'PingFang SC', 'Microsoft YaHei', 'SimHei', sans-serif"
MONO = "'Noto Sans Mono CJK SC', 'Consolas', 'Microsoft YaHei', monospace"

C_NAVY = "#0B132B"
C_SLATE = "#1E293B"
C_MUTED = "#64748B"
C_GRID = "#CBD5E1"
C_LIGHT = "#F8FAFC"
C_US = "#1D4ED8"
C_CN = "#D95D24"
C_KR = "#0F766E"
C_CYAN = "#0284C7"
C_PURPLE = "#6D28D9"


def svg_ma_radar() -> str:
    """Chart 1 (P.03): US vs China vs South Korea 6-Dimension Multi-Agent Capability Radar."""
    W, H = 740, 270
    cx, cy, R = 236, 138, 92
    axes = [
        ("Agentic RL与基座", 0, -14),
        ("MCP/A2A协议标准", 16, -4),
        ("企业多智能体工作流", 16, 10),
        ("具身多机Fleet/Swarm", 0, 18),
        ("云原生沙箱与Infra", -16, 10),
        ("开源生态与推理降本", -16, -4),
    ]
    n = len(axes)
    us = [98, 97, 94, 86, 96, 85]
    cn = [90, 82, 92, 95, 89, 97]
    kr = [68, 65, 76, 85, 74, 70]

    def pt(i, val):
        ang = -math.pi / 2 + i * (2 * math.pi / n)
        r = R * (val / 100.0)
        return cx + r * math.cos(ang), cy + r * math.sin(ang)

    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')

    for lvl in [20, 40, 60, 80, 100]:
        pts = " ".join(f"{pt(i, lvl)[0]:.1f},{pt(i, lvl)[1]:.1f}" for i in range(n))
        fill = "#F8FAFC" if lvl == 100 else "none"
        stroke = "#94A3B8" if lvl == 100 else "#E2E8F0"
        parts.append(f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="1"/>')
        lx, ly = pt(0, lvl)
        parts.append(f'<text x="{lx+4:.1f}" y="{ly+3:.1f}" font-family="{MONO}" font-size="7.6" fill="#94A3B8">{lvl}</text>')

    for i, (label, dx, dy) in enumerate(axes):
        x2, y2 = pt(i, 100)
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#CBD5E1" stroke-width="0.9"/>')
        lx, ly = pt(i, 114)
        anchor = "middle" if abs(lx - cx) < 15 else ("start" if lx > cx else "end")
        parts.append(f'<text x="{lx + dx*0.35:.1f}" y="{ly + dy*0.30:.1f}" text-anchor="{anchor}" font-family="{FONT}" font-size="9.6" font-weight="700" fill="{C_SLATE}">{label}</text>')

    series = [
        ("美国 US", us, C_US, "0.16"),
        ("中国 CN", cn, C_CN, "0.16"),
        ("韩国 KR", kr, C_KR, "0.18"),
    ]
    for _, vals, col, op in series:
        pts = " ".join(f"{pt(i, vals[i])[0]:.1f},{pt(i, vals[i])[1]:.1f}" for i in range(n))
        parts.append(f'<polygon points="{pts}" fill="{col}" fill-opacity="{op}" stroke="{col}" stroke-width="2.1"/>')
        for i, v in enumerate(vals):
            x, y = pt(i, v)
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.9" fill="{col}" stroke="#FFFFFF" stroke-width="1"/>')

    rx = 466
    parts.append(f'<rect x="{rx}" y="12" width="260" height="246" rx="5" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="{rx+14}" y="32" font-family="{FONT}" font-size="10.4" font-weight="700" fill="{C_NAVY}">三国多智能体六维战略评分</text>')
    parts.append(f'<line x1="{rx+14}" y1="40" x2="{rx+246}" y2="40" stroke="#CBD5E1" stroke-width="1"/>')

    leg = [("美国 US", C_US, rx + 14), ("中国 CN", C_CN, rx + 96), ("韩国 KR", C_KR, rx + 178)]
    for lbl, col, lx in leg:
        parts.append(f'<rect x="{lx}" y="47" width="9" height="9" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{lx+13}" y="55.5" font-family="{FONT}" font-size="9" font-weight="700" fill="{C_SLATE}">{lbl}</text>')

    short_names = ["Agentic RL", "MCP/A2A协议", "企业工作流", "具身Swarm", "沙箱与Infra", "开源与降本"]
    y0 = 78
    for i, sn in enumerate(short_names):
        y = y0 + i * 26.5
        parts.append(f'<text x="{rx+14}" y="{y}" font-family="{FONT}" font-size="9" font-weight="600" fill="{C_SLATE}">{sn}</text>')
        bx = rx + 96
        for idx, (val, col) in enumerate([(us[i], C_US), (cn[i], C_CN), (kr[i], C_KR)]):
            by = y - 10 + idx * 6.0
            bw = val * 1.16
            parts.append(f'<rect x="{bx}" y="{by:.1f}" width="{bw:.1f}" height="4.3" rx="1.5" fill="{col}"/>')
            parts.append(f'<text x="{bx + bw + 4:.1f}" y="{by+4.0:.1f}" font-family="{MONO}" font-size="7.3" fill="{col}" font-weight="700">{val}</text>')

    parts.append(f'<text x="{rx+14}" y="248" font-family="{FONT}" font-size="7.5" fill="{C_MUTED}">注：综合2026开源贡献、协议主导权、企业部署与量产闭环评估</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_ma_architecture_stack() -> str:
    """Chart 2 (P.04): 4-Layer Multi-Agent R&D, Collaboration & Application Stack."""
    W, H = 740, 248
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.8" font-weight="800" fill="{C_NAVY}">2026 多智能体全栈工程架构：从底层 Agentic RL 到高层协作与可验证闭环</text>')

    layers = [
        ("L4 应用与可验证闭环层", "SDLC软件工程(SWE) · 企业SOP数字员工 · AI Scientist虚拟实验室 · 具身多机Fleet/MAPF",
         "评测基准: SWE-bench Pro / Tau-bench / OSWorld / GAIA", C_CN, "#FFF7ED"),
        ("L3 编排、Harness与沙箱层", "LangGraph(图状态) · Google ADK · MS Agent Framework · 大规模MicroVM沙箱 · 记忆与防退化(Anti-Rot)",
         "确定性状态机 / Time-Travel回滚 / 权限Auth网关", C_US, "#EFF6FF"),
        ("L2 协议与通信总线层", "MCP (Model Context Protocol 接工具/数据) · A2A (跨框架Agent互操作) · DDS/gRPC (低延迟具身协同)",
         "Linux基金会Agentic AI标准 / 异构任务委派与上下文协商", C_KR, "#F0FDFA"),
        ("L1 基座训练与Agentic RL层", "多轮环境试错强化学习(SWE-RL) · 长程信用分配 · 异构KV缓存池(3FS/Mooncake) · 算力路由与降本",
         "可验证奖励(Verifiable Rewards) / 推理-执行混合调度", C_NAVY, "#F1F5F9"),
    ]

    y = 32
    for idx, (title, mid, right, col, bg) in enumerate(layers):
        parts.append(f'<rect x="16" y="{y}" width="708" height="43" rx="5" fill="{bg}" stroke="{col}" stroke-width="1.3"/>')
        parts.append(f'<rect x="16" y="{y}" width="152" height="43" rx="5" fill="{col}"/>')
        parts.append(f'<rect x="160" y="{y}" width="8" height="43" fill="{col}"/>')
        parts.append(f'<text x="24" y="{y+18.5}" font-family="{FONT}" font-size="9.2" font-weight="800" fill="#FFFFFF">{title}</text>')
        parts.append(f'<text x="24" y="{y+32.5}" font-family="{MONO}" font-size="7.1" fill="#E2E8F0">HIGH-MOAT LAYER {4-idx}</text>')

        parts.append(f'<text x="178" y="{y+17.5}" font-family="{FONT}" font-size="8.6" font-weight="700" fill="{C_NAVY}">{mid}</text>')
        parts.append(f'<text x="178" y="{y+33.5}" font-family="{FONT}" font-size="7.7" fill="{C_MUTED}">核心壁垒：{right}</text>')

        if idx < 3:
            ay = y + 44.5
            parts.append(f'<line x1="370" y1="{ay}" x2="370" y2="{ay+7.5}" stroke="#64748B" stroke-width="1.5"/>')
            parts.append(f'<polygon points="366,{ay+4.5} 374,{ay+4.5} 370,{ay+8.5}" fill="#64748B"/>')
        y += 54

    parts.append('</svg>')
    return "\n".join(parts)


def svg_ma_salary_benchmarks() -> str:
    """Chart 3 (P.06): US vs CN vs KR Multi-Agent High-Value Role Compensation ($10K USD)."""
    W, H = 740, 254
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')

    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.8" font-weight="800" fill="{C_NAVY}">2026 中美韩多智能体高附加值岗位族总包中位数对比（单位：万美元 / 年）</text>')
    leg = [("美国 US (含RSU股权)", C_US, 420), ("中国 CN (7.2汇率折算)", C_CN, 540), ("韩国 KR (1400汇率)", C_KR, 648)]
    for lbl, col, lx in leg:
        parts.append(f'<rect x="{lx}" y="12" width="9" height="9" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{lx+12}" y="20" font-family="{FONT}" font-size="8" font-weight="700" fill="{C_SLATE}">{lbl}</text>')

    panels = [
        ("族1: Agentic RL与核心算法", [(26.0, 8.0, 6.5), (54.0, 16.5, 10.5), (92.0, 32.0, 19.0)], 16),
        ("族2: Agent Infra/沙箱/Harness", [(22.0, 7.2, 6.2), (42.0, 14.5, 9.8), (70.0, 26.0, 17.5)], 258),
        ("族3: 具身多机协同与行业架构", [(18.0, 6.2, 5.8), (31.0, 12.0, 9.0), (52.0, 22.0, 16.0)], 500),
    ]
    tiers = ["应届/Entry", "Senior(3-5年)", "Staff/专家"]
    pw = 224
    chart_top, chart_bot = 52, 212
    chart_h = chart_bot - chart_top
    max_val = 100.0

    for ptitle, data, px in panels:
        parts.append(f'<rect x="{px}" y="30" width="{pw}" height="214" rx="5" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1"/>')
        parts.append(f'<text x="{px + pw/2:.1f}" y="45" text-anchor="middle" font-family="{FONT}" font-size="9.1" font-weight="800" fill="{C_NAVY}">{ptitle}</text>')

        for gv in [0, 25, 50, 75, 100]:
            gy = chart_bot - (gv / max_val) * chart_h
            parts.append(f'<line x1="{px+24}" y1="{gy:.1f}" x2="{px+pw-8}" y2="{gy:.1f}" stroke="#E2E8F0" stroke-width="0.8"/>')
            parts.append(f'<text x="{px+21}" y="{gy+3:.1f}" text-anchor="end" font-family="{MONO}" font-size="7" fill="{C_MUTED}">{gv}</text>')

        gw = (pw - 36) / 3.0
        bw = 13.5
        for ti, (u, c, k) in enumerate(data):
            gx = px + 28 + ti * gw
            parts.append(f'<text x="{gx + 22:.1f}" y="{chart_bot+13}" text-anchor="middle" font-family="{FONT}" font-size="7.6" font-weight="700" fill="{C_SLATE}">{tiers[ti]}</text>')
            for bi, (val, col) in enumerate([(u, C_US), (c, C_CN), (k, C_KR)]):
                bh = max(2.0, (val / max_val) * chart_h)
                bx = gx + bi * (bw + 2.5)
                by = chart_bot - bh
                parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw}" height="{bh:.1f}" rx="1.5" fill="{col}"/>')
                parts.append(f'<text x="{bx + bw/2:.1f}" y="{by - 3:.1f}" text-anchor="middle" font-family="{MONO}" font-size="6.8" font-weight="700" fill="{col}">{val:g}</text>')

        parts.append(f'<text x="{px+pw/2:.1f}" y="238" text-anchor="middle" font-family="{FONT}" font-size="7" fill="{C_MUTED}">基准: Levels.fyi / 2026大厂SSP与Top Seed</text>')

    parts.append('</svg>')
    return "\n".join(parts)


def svg_ma_comp_structure_ppp() -> str:
    """Chart 4 (P.07): Pay Structure Split + Nominal USD vs After-Tax PPP Index."""
    W, H = 740, 222
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')

    # Left: Stacked bars
    parts.append(f'<rect x="12" y="10" width="366" height="202" rx="5" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="24" y="29" font-family="{FONT}" font-size="10" font-weight="800" fill="{C_NAVY}">A. 典型多智能体岗位总包结构拆分 (%)</text>')
    sleg = [("固定Base", C_NAVY, 24), ("绩效/签约Bonus", C_CN, 100), ("股票/期权RSU", C_US, 206)]
    for lbl, col, lx in sleg:
        parts.append(f'<rect x="{lx}" y="38" width="8" height="8" rx="1.5" fill="{col}"/>')
        parts.append(f'<text x="{lx+11}" y="45" font-family="{FONT}" font-size="7.6" font-weight="700" fill="{C_SLATE}">{lbl}</text>')

    groups = [
        ("美前沿Lab (OpenAI/Anthropic)", 28, 8, 64),
        ("美大厂/具身 (GDM/Robotics)", 46, 12, 42),
        ("中大厂Infra (字节/腾讯/阿里)", 56, 20, 24),
        ("中具身协同独角兽 (深/沪)", 62, 16, 22),
        ("韩国AI研究院 (Naver/LG AI)", 72, 18, 10),
    ]
    bx0, max_bw = 166, 198
    for i, (gname, b, bo, eq) in enumerate(groups):
        y = 66 + i * 28.5
        parts.append(f'<text x="22" y="{y+11}" font-family="{FONT}" font-size="7.7" font-weight="600" fill="{C_SLATE}">{gname}</text>')
        w1 = max_bw * b / 100.0
        w2 = max_bw * bo / 100.0
        w3 = max_bw * eq / 100.0
        parts.append(f'<rect x="{bx0}" y="{y}" width="{w1:.1f}" height="15" fill="{C_NAVY}"/>')
        parts.append(f'<rect x="{bx0+w1:.1f}" y="{y}" width="{w2:.1f}" height="15" fill="{C_CN}"/>')
        parts.append(f'<rect x="{bx0+w1+w2:.1f}" y="{y}" width="{w3:.1f}" height="15" fill="{C_US}"/>')
        parts.append(f'<text x="{bx0+w1/2:.1f}" y="{y+10.5}" text-anchor="middle" font-family="{MONO}" font-size="7.1" font-weight="700" fill="#FFFFFF">{b}%</text>')
        if bo >= 10:
            parts.append(f'<text x="{bx0+w1+w2/2:.1f}" y="{y+10.5}" text-anchor="middle" font-family="{MONO}" font-size="7" font-weight="700" fill="#FFFFFF">{bo}%</text>')
        parts.append(f'<text x="{bx0+w1+w2+w3/2:.1f}" y="{y+10.5}" text-anchor="middle" font-family="{MONO}" font-size="7.1" font-weight="700" fill="#FFFFFF">{eq}%</text>')

    # Right: Nominal vs PPP
    parts.append(f'<rect x="388" y="10" width="340" height="202" rx="5" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="400" y="29" font-family="{FONT}" font-size="10" font-weight="800" fill="{C_NAVY}">B. 名义USD vs 税后PPP购买力 (硅谷=100)</text>')
    parts.append(f'<rect x="400" y="38" width="8" height="8" rx="1.5" fill="#94A3B8"/>')
    parts.append(f'<text x="411" y="45" font-family="{FONT}" font-size="7.6" font-weight="700" fill="{C_SLATE}">名义美元指数</text>')
    parts.append(f'<rect x="500" y="38" width="8" height="8" rx="1.5" fill="{C_KR}"/>')
    parts.append(f'<text x="511" y="45" font-family="{FONT}" font-size="7.6" font-weight="700" fill="{C_KR}">税后PPP实际购买力 (扣除税与居住成本)</text>')

    ppp_data = [
        ("硅谷/西雅图 (Infra/RL)", 100, 100),
        ("深圳/北京 (Agent Infra SSP)", 40, 71),
        ("深圳南山 (具身多机协同Lead)", 38, 67),
        ("首尔/板桥 (AI软研与Agent)", 29, 43),
    ]
    px0, pmax = 532, 166
    for i, (cname, nom, ppp) in enumerate(ppp_data):
        y = 67 + i * 33.5
        parts.append(f'<text x="400" y="{y+12}" font-family="{FONT}" font-size="7.7" font-weight="600" fill="{C_SLATE}">{cname}</text>')
        wn = pmax * nom / 100.0
        wp = pmax * ppp / 100.0
        parts.append(f'<rect x="{px0}" y="{y}" width="{wn:.1f}" height="8.5" rx="1.5" fill="#94A3B8"/>')
        parts.append(f'<text x="{px0+wn+4:.1f}" y="{y+7.5}" font-family="{MONO}" font-size="7.2" font-weight="700" fill="#64748B">{nom}</text>')
        parts.append(f'<rect x="{px0}" y="{y+10.5}" width="{wp:.1f}" height="9.5" rx="1.5" fill="{C_KR}"/>')
        parts.append(f'<text x="{px0+wp+4:.1f}" y="{y+18.5}" font-family="{MONO}" font-size="7.5" font-weight="800" fill="{C_KR}">{ppp}</text>')

    parts.append(f'<text x="400" y="203" font-family="{FONT}" font-size="7.3" fill="{C_MUTED}">结论：深圳Agent Infra与具身协同实际购买力达硅谷67%-71%，性价比极高</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_cybernetic_ma_bridge() -> str:
    """Chart 5 (P.08): Control Theory & Automation Foundations -> Multi-Agent Systems Isomorphism."""
    W, H = 740, 220
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="800" fill="{C_NAVY}">南科大自动化(AIM)底层基因 → 多智能体高壁垒工程的“同构降维打击”</text>')

    pairs = [
        ("控制论基础：分布式一致性 (Consensus)", "多智能体核心：跨Agent信念对齐、辩论收敛与死锁消解",
         "高薪壁垒：用图论与Laplacian边界收敛消除无限互怼", "防止群聊幻觉雪崩", C_US),
        ("控制论基础：模型预测控制 (MPC) 与最优控制", "多智能体核心：长程规划Tree Search、Token预算与时延最优调度",
         "高薪壁垒：滚动时域重规划平衡推理深度与推理成本", "解决多步规划发散", C_CN),
        ("控制论基础：卡尔曼滤波与状态观测器", "多智能体核心：上下文防退化(Anti-Rot)、沙箱轨迹可观测性与纠偏",
         "高薪壁垒：从噪声观测中实时估计真实任务状态与漂移", "保障生产级确定性", C_KR),
        ("控制论基础：多智能体协同控制与MAPF", "多智能体核心：千台AMR/无人机/人形机器人Swarm与Fleet调度",
         "高薪壁垒：满足运动学与通信延迟约束的零碰撞协同", "直通深圳具身产业", C_PURPLE),
    ]

    y = 32
    for left, right, sub, tag, col in pairs:
        parts.append(f'<rect x="16" y="{y}" width="256" height="38" rx="4" fill="#F8FAFC" stroke="{C_NAVY}" stroke-width="1.2"/>')
        parts.append(f'<text x="26" y="{y+16}" font-family="{FONT}" font-size="8.2" font-weight="800" fill="{C_NAVY}">{left}</text>')
        parts.append(f'<text x="26" y="{y+30}" font-family="{MONO}" font-size="7.1" fill="{C_MUTED}">SUSTech AIM Core Control Foundation</text>')

        parts.append(f'<line x1="274" y1="{y+19}" x2="314" y2="{y+19}" stroke="{col}" stroke-width="2"/>')
        parts.append(f'<polygon points="311,{y+15} 320,{y+19} 311,{y+23}" fill="{col}"/>')

        parts.append(f'<rect x="322" y="{y}" width="300" height="38" rx="4" fill="#F8FAFC" stroke="{col}" stroke-width="1.4"/>')
        parts.append(f'<text x="332" y="{y+16}" font-family="{FONT}" font-size="8.2" font-weight="800" fill="{col}">{right}</text>')
        parts.append(f'<text x="332" y="{y+30}" font-family="{FONT}" font-size="7.2" fill="{C_SLATE}">{sub}</text>')

        parts.append(f'<rect x="630" y="{y+6}" width="94" height="26" rx="4" fill="{col}"/>')
        parts.append(f'<text x="677" y="{y+22}" text-anchor="middle" font-family="{FONT}" font-size="7.9" font-weight="700" fill="#FFFFFF">{tag}</text>')
        y += 45

    parts.append('</svg>')
    return "\n".join(parts)


def svg_ma_skill_tree() -> str:
    """Chart 6 (P.09): SUSTech AIM Undergraduate L0->L3 Multi-Agent Skill Tree."""
    W, H = 740, 218
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="800" fill="{C_NAVY}">南科大自动化(AIM)本科生 L0→L3 多智能体系统工程能力树</text>')

    cols = [
        ("L0 数理与控制底座", "大一 - 大二上", C_NAVY, [
            ("线代 / 概率 / 最优化", "图论与博弈论基础"),
            ("现代控制理论 / 状态空间", "稳定性与反馈控制思维"),
            ("C++ / Python工程规范", "Linux Shell / Git / Docker"),
        ]),
        ("L1 系统与通信工程", "大二下 - 大二暑", C_US, [
            ("OS / 计算机网络 / 并发", "异步I/O · gRPC · WebSocket"),
            ("分布式系统与一致性", "状态机复制 · 队列 · Redis"),
            ("ROS2 / DDS中间件", "实时节点通信与仿真总线"),
        ]),
        ("L2 协议与Runtime实战", "大三上 - 大三下", C_KR, [
            ("MCP / A2A 协议深潜", "手写Tool网关与Auth权限"),
            ("LangGraph / ADK 状态图", "循环纠偏与Time-Travel"),
            ("MicroVM沙箱与评测", "Firecracker / SWE-bench复现"),
        ]),
        ("L3 顶层跃迁方向", "大三暑 - 大四", C_CN, [
            ("Agentic RL &amp; Post-Train", "多轮环境强化学习与微调"),
            ("大规模Agent Runtime", "千并发沙箱调度与KV优化"),
            ("具身多机Swarm/Fleet", "VLA + MAPF 深圳真机闭环"),
        ]),
    ]

    xs = [16, 198, 380, 562]
    cw = 162
    for ci, (ctitle, csub, ccol, nodes) in enumerate(cols):
        x = xs[ci]
        parts.append(f'<rect x="{x}" y="32" width="{cw}" height="176" rx="5" fill="#F8FAFC" stroke="{ccol}" stroke-width="1.3"/>')
        parts.append(f'<rect x="{x}" y="32" width="{cw}" height="32" rx="5" fill="{ccol}"/>')
        parts.append(f'<rect x="{x}" y="56" width="{cw}" height="8" fill="{ccol}"/>')
        parts.append(f'<text x="{x+cw/2:.1f}" y="47" text-anchor="middle" font-family="{FONT}" font-size="8.7" font-weight="800" fill="#FFFFFF">{ctitle}</text>')
        parts.append(f'<text x="{x+cw/2:.1f}" y="59" text-anchor="middle" font-family="{MONO}" font-size="7.1" fill="#E2E8F0">{csub}</text>')

        for ni, (nt, nd) in enumerate(nodes):
            ny = 73 + ni * 44
            parts.append(f'<rect x="{x+8}" y="{ny}" width="{cw-16}" height="37" rx="4" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>')
            parts.append(f'<text x="{x+14}" y="{ny+15}" font-family="{FONT}" font-size="7.9" font-weight="800" fill="{C_NAVY}">{nt}</text>')
            parts.append(f'<text x="{x+14}" y="{ny+29}" font-family="{FONT}" font-size="7.1" fill="{C_MUTED}">{nd}</text>')

        if ci < 3:
            ax = x + cw
            parts.append(f'<line x1="{ax+2}" y1="120" x2="{ax+16}" y2="120" stroke="#64748B" stroke-width="1.8"/>')
            parts.append(f'<polygon points="{ax+12},116 {ax+19},120 {ax+12},124" fill="#64748B"/>')

    parts.append('</svg>')
    return "\n".join(parts)


def svg_ma_labs_heatmap() -> str:
    """Chart 7 (P.12): Global Top-12 Multi-Agent Labs 5-Dimension Heatmap."""
    W, H = 740, 278
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="20" font-family="{FONT}" font-size="10.6" font-weight="800" fill="{C_NAVY}">全球 12 大多智能体与协同系统顶尖机构五维战力热力矩阵 (满分 10.0)</text>')

    cols = ["Agentic RL", "Infra与沙箱", "多机/具身协同", "产业直通度", "资助/申博友好"]
    rows = [
        ("CMU (LTI / RI / MLD)", "US", [9.6, 9.2, 9.8, 9.4, 7.6]),
        ("Stanford (SISL / Virtual Lab)", "US", [9.7, 9.1, 9.2, 9.9, 6.8]),
        ("UC Berkeley (BAIR / CHAI / Sky)", "US", [9.6, 9.8, 9.0, 9.6, 7.0]),
        ("MIT (CSAIL MLA@CSAIL)", "US", [9.5, 9.2, 9.5, 9.3, 7.4]),
        ("UW / UIUC / GT (联合梯队)", "US", [8.9, 9.1, 9.3, 8.9, 8.2]),
        ("ETH Zürich (ASL / Control)", "EU", [8.4, 8.3, 9.7, 8.8, 9.4]),
        ("清华大学 (CST / MARL)", "CN", [9.4, 9.1, 8.9, 9.3, 8.6]),
        ("北京大学 (PKU-MASI)", "CN", [9.5, 8.7, 8.6, 9.0, 8.5]),
        ("上海交大 / 浙江大学", "CN", [8.9, 8.8, 9.2, 9.1, 8.7]),
        ("南方科技大学 (AIM × CSE)", "CN", [8.4, 8.5, 9.3, 9.6, 9.5]),
        ("KAIST (GSAI / Robotics)", "KR", [8.8, 8.4, 9.2, 8.8, 9.7]),
        ("SNU (IPAI) / POSTECH", "KR", [8.6, 8.2, 8.6, 8.5, 9.4]),
    ]

    def cell_color(v):
        if v >= 9.5:
            return "#0B132B", "#FFFFFF"
        if v >= 9.0:
            return "#1D4ED8", "#FFFFFF"
        if v >= 8.5:
            return "#0F766E", "#FFFFFF"
        if v >= 7.8:
            return "#CBD5E1", "#0B132B"
        return "#F1F5F9", "#475569"

    x_name, w_name = 16, 212
    x_reg, w_reg = 232, 36
    x_cols = [274, 364, 454, 544, 634]
    cw = 84

    parts.append(f'<rect x="16" y="28" width="708" height="22" rx="3" fill="#0B132B"/>')
    parts.append(f'<text x="24" y="42.5" font-family="{FONT}" font-size="8.2" font-weight="700" fill="#FFFFFF">顶尖机构 / 重点实验室</text>')
    parts.append(f'<text x="{x_reg+w_reg/2:.1f}" y="42.5" text-anchor="middle" font-family="{FONT}" font-size="8.2" font-weight="700" fill="#FFFFFF">区域</text>')
    for ci, cname in enumerate(cols):
        parts.append(f'<text x="{x_cols[ci]+cw/2:.1f}" y="42.5" text-anchor="middle" font-family="{FONT}" font-size="8.2" font-weight="700" fill="#FFFFFF">{cname}</text>')

    reg_col = {"US": C_US, "CN": C_CN, "KR": C_KR, "EU": C_PURPLE}
    y0 = 54
    rh = 17.6
    for ri, (name, reg, vals) in enumerate(rows):
        y = y0 + ri * rh
        row_bg = "#F8FAFC" if ri % 2 == 0 else "#FFFFFF"
        parts.append(f'<rect x="16" y="{y:.1f}" width="708" height="{rh-1.2:.1f}" fill="{row_bg}"/>')
        parts.append(f'<text x="22" y="{y+12:.1f}" font-family="{FONT}" font-size="8.0" font-weight="700" fill="{C_NAVY}">{name}</text>')
        parts.append(f'<rect x="{x_reg+4}" y="{y+2:.1f}" width="28" height="12.5" rx="2.5" fill="{reg_col[reg]}"/>')
        parts.append(f'<text x="{x_reg+18}" y="{y+11:.1f}" text-anchor="middle" font-family="{MONO}" font-size="7.2" font-weight="700" fill="#FFFFFF">{reg}</text>')

        for ci, v in enumerate(vals):
            bg, fg = cell_color(v)
            parts.append(f'<rect x="{x_cols[ci]+2}" y="{y+1.2:.1f}" width="{cw-4}" height="{rh-3.4:.1f}" rx="2.5" fill="{bg}"/>')
            parts.append(f'<text x="{x_cols[ci]+cw/2:.1f}" y="{y+11.5:.1f}" text-anchor="middle" font-family="{MONO}" font-size="7.8" font-weight="700" fill="{fg}">{v:.1f}</text>')

    parts.append(f'<text x="16" y="271" font-family="{FONT}" font-size="7.3" fill="{C_MUTED}">色阶：■ 9.5+ 全球统治级 · ■ 9.0-9.4 顶尖第一梯队 · ■ 8.5-8.9 高性价比强项 · 浅灰 &lt;8.5 门槛较高/非主攻</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_sustech_ma_gantt() -> str:
    """Chart 8 (P.14): 30-Month Sophomore-to-Senior Multi-Agent Tactical Roadmap Gantt."""
    W, H = 740, 230
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="20" font-family="{FONT}" font-size="10.6" font-weight="800" fill="{C_NAVY}">南科大自动化(AIM)大二至大四 30个月多智能体跃迁作战甘特图</text>')

    sems = ["大二下\n2027春", "大二暑\n2027夏", "大三上\n2027秋", "大三下\n2028春", "大三暑\n2028夏", "大四\n28秋-29春"]
    gx0, gw = 166, 558
    sw = gw / 6.0

    for si, sl in enumerate(sems):
        sx = gx0 + si * sw
        bg = "#F8FAFC" if si % 2 == 0 else "#FFFFFF"
        parts.append(f'<rect x="{sx:.1f}" y="28" width="{sw:.1f}" height="186" fill="{bg}" stroke="#E2E8F0" stroke-width="0.8"/>')
        lines = sl.split("\n")
        parts.append(f'<text x="{sx+sw/2:.1f}" y="41" text-anchor="middle" font-family="{FONT}" font-size="8.0" font-weight="800" fill="{C_NAVY}">{lines[0]}</text>')
        parts.append(f'<text x="{sx+sw/2:.1f}" y="52" text-anchor="middle" font-family="{MONO}" font-size="6.9" fill="{C_MUTED}">{lines[1]}</text>')

    tracks = [
        ("轨道1: AIM+CSE双核课", C_NAVY, [
            (0, 1.0, "自控+OS/数据结构"),
            (1, 1.0, "分布式/计算机网络"),
            (2, 1.0, "ML/RL/现代控制"),
            (3, 1.0, "多智能体协同/VLA"),
        ]),
        ("轨道2: 开源基建与靶场", C_US, [
            (0, 1.0, "手写MCP+异步网关"),
            (1, 1.0, "LangGraph状态机+评测"),
            (2, 1.0, "沙箱Runtime/SWE复现"),
            (3, 1.5, "开源顶星PR / Agentic RL"),
        ]),
        ("轨道3: 校内科研与顶会", C_KR, [
            (0, 0.9, "套磁AIM/CSE导师"),
            (0.9, 1.6, "进CLEAR/MARL组打杂→二作"),
            (2.5, 1.5, "一作冲NeurIPS/ICLR/ICRA"),
            (4.0, 1.5, "毕设深化/强推信"),
        ]),
        ("轨道4: 南山实习与申研", C_CN, [
            (1.0, 1.0, "备考托福/GRE"),
            (2.0, 1.2, "南山具身/大厂日常实习"),
            (3.2, 0.8, "海内外暑研陶瓷"),
            (4.0, 1.0, "美韩/港大暑研+大厂SSP"),
            (5.0, 1.0, "保研直博/申博收割"),
        ]),
    ]

    ty0 = 64
    th = 37
    for ti, (tname, tcol, bars) in enumerate(tracks):
        y = ty0 + ti * th
        parts.append(f'<rect x="16" y="{y}" width="146" height="30" rx="4" fill="#F1F5F9" stroke="{tcol}" stroke-width="1.1"/>')
        parts.append(f'<text x="24" y="{y+18.5}" font-family="{FONT}" font-size="8.1" font-weight="800" fill="{tcol}">{tname}</text>')
        for s_idx, span, label in bars:
            bx = gx0 + s_idx * sw + 3
            bw = span * sw - 6
            parts.append(f'<rect x="{bx:.1f}" y="{y+3}" width="{bw:.1f}" height="24" rx="3.5" fill="{tcol}"/>')
            parts.append(f'<text x="{bx+bw/2:.1f}" y="{y+18}" text-anchor="middle" font-family="{FONT}" font-size="7.1" font-weight="700" fill="#FFFFFF">{label}</text>')

    parts.append(f'<text x="16" y="224" font-family="{FONT}" font-size="7.3" fill="{C_MUTED}">硬性红线：GPA始终守住3.70+(冲3.85+)；每学期至少1个可公开验证的GitHub闭环工程交付物</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_pid_inner_drive() -> str:
    """Chart 9 (P.15): Cybernetic PID + Kalman Filter Inner-Drive Feedback Control Loop."""
    W, H = 740, 222
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="20" font-family="{FONT}" font-size="10.6" font-weight="800" fill="{C_NAVY}">长期主义控制论：南科大学生的“PID 自驱闭环 + 卡尔曼抗噪”个人成长架构</text>')

    # Setpoint r(t)
    parts.append(f'<rect x="16" y="54" width="112" height="54" rx="5" fill="#F8FAFC" stroke="{C_NAVY}" stroke-width="1.4"/>')
    parts.append(f'<text x="72" y="72" text-anchor="middle" font-family="{FONT}" font-size="8.2" font-weight="800" fill="{C_NAVY}">参考目标 r(t)</text>')
    parts.append(f'<text x="72" y="86" text-anchor="middle" font-family="{FONT}" font-size="7.1" fill="{C_MUTED}">30个月多智能体</text>')
    parts.append(f'<text x="72" y="99" text-anchor="middle" font-family="{FONT}" font-size="7.1" fill="{C_MUTED}">能力/论文/Offer靶标</text>')

    # Summing junction
    parts.append(f'<line x1="128" y1="81" x2="152" y2="81" stroke="{C_NAVY}" stroke-width="1.6"/>')
    parts.append(f'<circle cx="164" cy="81" r="12" fill="#FFFFFF" stroke="{C_NAVY}" stroke-width="1.6"/>')
    parts.append(f'<text x="164" y="84.5" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="800" fill="{C_NAVY}">Σ</text>')
    parts.append(f'<text x="145" y="74" font-family="{MONO}" font-size="8" font-weight="700" fill="{C_US}">+</text>')
    parts.append(f'<text x="168" y="102" font-family="{MONO}" font-size="8" font-weight="700" fill="{C_CN}">−</text>')

    # Error arrow to PID
    parts.append(f'<line x1="176" y1="81" x2="212" y2="81" stroke="{C_CN}" stroke-width="1.6"/>')
    parts.append(f'<polygon points="208,77 216,81 208,85" fill="{C_CN}"/>')
    parts.append(f'<text x="195" y="73" text-anchor="middle" font-family="{MONO}" font-size="7.5" font-weight="700" fill="{C_CN}">e(t)</text>')

    # PID Controller
    parts.append(f'<rect x="216" y="42" width="166" height="78" rx="5" fill="#EFF6FF" stroke="{C_US}" stroke-width="1.6"/>')
    parts.append(f'<text x="299" y="59" text-anchor="middle" font-family="{FONT}" font-size="8.6" font-weight="800" fill="{C_US}">PID 战术执行控制器</text>')
    parts.append(f'<text x="226" y="74" font-family="{FONT}" font-size="7.2" fill="{C_SLATE}">P (比例): 周五微交付闭环</text>')
    parts.append(f'<text x="226" y="88" font-family="{FONT}" font-size="7.2" fill="{C_SLATE}">I (积分): 复利积累(Commit/笔记)</text>')
    parts.append(f'<text x="226" y="102" font-family="{FONT}" font-size="7.2" fill="{C_SLATE}">D (微分): 预判趋势防滞后焦虑</text>')
    parts.append(f'<text x="226" y="114" font-family="{MONO}" font-size="6.8" fill="{C_MUTED}">Anti-Windup: 睡眠7h+体能限幅</text>')

    # Arrow to Plant
    parts.append(f'<line x1="382" y1="81" x2="416" y2="81" stroke="{C_US}" stroke-width="1.6"/>')
    parts.append(f'<polygon points="412,77 420,81 412,85" fill="{C_US}"/>')
    parts.append(f'<text x="401" y="73" text-anchor="middle" font-family="{MONO}" font-size="7.5" font-weight="700" fill="{C_US}">u(t)</text>')

    # Plant (SUSTech Student)
    parts.append(f'<rect x="420" y="48" width="154" height="66" rx="5" fill="#FFF7ED" stroke="{C_CN}" stroke-width="1.6"/>')
    parts.append(f'<text x="497" y="66" text-anchor="middle" font-family="{FONT}" font-size="8.5" font-weight="800" fill="{C_CN}">被控对象：个体工程系统</text>')
    parts.append(f'<text x="497" y="81" text-anchor="middle" font-family="{FONT}" font-size="7.2" fill="{C_SLATE}">代码库 · 科研实验 · 身体精力</text>')
    parts.append(f'<text x="497" y="95" text-anchor="middle" font-family="{FONT}" font-size="7.2" fill="{C_SLATE}">南山实习 · 跨院系知识图谱</text>')

    # Output y(t)
    parts.append(f'<line x1="574" y1="81" x2="626" y2="81" stroke="{C_KR}" stroke-width="1.8"/>')
    parts.append(f'<polygon points="622,77 630,81 622,85" fill="{C_KR}"/>')
    parts.append(f'<rect x="630" y="56" width="94" height="50" rx="5" fill="{C_NAVY}"/>')
    parts.append(f'<text x="677" y="76" text-anchor="middle" font-family="{FONT}" font-size="8.2" font-weight="800" fill="#FFFFFF">实际输出 y(t)</text>')
    parts.append(f'<text x="677" y="92" text-anchor="middle" font-family="{FONT}" font-size="7.0" fill="#93C5FD">可验收硬实力</text>')

    # External Disturbance d(t)
    parts.append(f'<line x1="497" y1="26" x2="497" y2="44" stroke="#DC2626" stroke-width="1.4"/>')
    parts.append(f'<polygon points="493,41 497,48 501,41" fill="#DC2626"/>')
    parts.append(f'<text x="580" y="34" font-family="{FONT}" font-size="7.3" font-weight="700" fill="#DC2626">外部扰动 d(t): 社媒FOMO / 模考波动 / 同学内卷</text>')

    # Feedback Kalman Filter
    parts.append(f'<line x1="600" y1="81" x2="600" y2="165" stroke="{C_KR}" stroke-width="1.6"/>')
    parts.append(f'<line x1="600" y1="165" x2="478" y2="165" stroke="{C_KR}" stroke-width="1.6"/>')
    parts.append(f'<polygon points="482,161 474,165 482,169" fill="{C_KR}"/>')

    parts.append(f'<rect x="230" y="138" width="244" height="54" rx="5" fill="#F0FDFA" stroke="{C_KR}" stroke-width="1.6"/>')
    parts.append(f'<text x="352" y="156" text-anchor="middle" font-family="{FONT}" font-size="8.5" font-weight="800" fill="{C_KR}">卡尔曼状态估计器 (双周复盘滤波)</text>')
    parts.append(f'<text x="352" y="171" text-anchor="middle" font-family="{FONT}" font-size="7.2" fill="{C_SLATE}">融合客观产出(PR/实验/GPA) + 滤除情绪噪声</text>')
    parts.append(f'<text x="352" y="184" text-anchor="middle" font-family="{FONT}" font-size="7.1" fill="{C_MUTED}">输出真实能力估计 ŷ(t)，杜绝自我否定与盲目乐观</text>')

    parts.append(f'<line x1="230" y1="165" x2="164" y2="165" stroke="{C_KR}" stroke-width="1.6"/>')
    parts.append(f'<line x1="164" y1="165" x2="164" y2="96" stroke="{C_KR}" stroke-width="1.6"/>')
    parts.append(f'<polygon points="160,100 164,93 168,100" fill="{C_KR}"/>')

    parts.append(f'<text x="16" y="212" font-family="{FONT}" font-size="7.3" fill="{C_MUTED}">控制律原则：把焦虑转化为误差梯度 e(t)=r(t)−ŷ(t)，拒绝开环空想，用每周可见的小闭环稳定系统。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_ma_blue_ocean_bubble() -> str:
    """Chart 10 (P.16): 2026-2035 Five High-Moat Multi-Agent Blue Ocean Tracks Bubble Chart."""
    W, H = 740, 266
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.8" font-weight="800" fill="{C_NAVY}">2026–2035 多智能体五大高壁垒蓝海赛道：产业拐点 × 护城河 × 2035 TAM ($B)</text>')

    x0, y0, x1, y1 = 68, 36, 696, 228
    pw, ph = x1 - x0, y1 - y0
    parts.append(f'<rect x="{x0}" y="{y0}" width="{pw}" height="{ph}" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')

    # Grid lines X: 2026 to 2031
    for yr in [2026, 2027, 2028, 2029, 2030, 2031]:
        gx = x0 + ((yr - 2026.0) / 5.0) * pw
        parts.append(f'<line x1="{gx:.1f}" y1="{y0}" x2="{gx:.1f}" y2="{y1}" stroke="#E2E8F0" stroke-width="0.9"/>')
        parts.append(f'<text x="{gx:.1f}" y="{y1+14}" text-anchor="middle" font-family="{MONO}" font-size="7.8" fill="{C_SLATE}">{yr}</text>')
    parts.append(f'<text x="{(x0+x1)/2:.1f}" y="{y1+29}" text-anchor="middle" font-family="{FONT}" font-size="8.2" font-weight="700" fill="{C_NAVY}">规模化商业拐点年份 (Inflection Year) →</text>')

    # Grid lines Y: Moat 8.0 to 10.2
    for mv in [8.0, 8.5, 9.0, 9.5, 10.0]:
        gy = y1 - ((mv - 8.0) / 2.2) * ph
        parts.append(f'<line x1="{x0}" y1="{gy:.1f}" x2="{x1}" y2="{gy:.1f}" stroke="#E2E8F0" stroke-width="0.9"/>')
        parts.append(f'<text x="{x0-6}" y="{gy+3:.1f}" text-anchor="end" font-family="{MONO}" font-size="7.8" fill="{C_SLATE}">{mv:.1f}</text>')
    parts.append(f'<text x="20" y="{(y0+y1)/2:.1f}" text-anchor="middle" transform="rotate(-90 20 {(y0+y1)/2:.1f})" font-family="{FONT}" font-size="8.2" font-weight="700" fill="{C_NAVY}">技术护城河评分</text>')

    bubbles = [
        ("企业Agent Runtime/沙箱/治理", 2026.8, 8.9, 95, C_US, 0, 34),
        ("Agentic RL与自演化环境", 2027.2, 9.3, 68, C_PURPLE, -22, -40),
        ("具身多机Fleet与Swarm控制", 2027.8, 9.5, 115, C_CN, 26, -45),
        ("跨企业A2A金融/供应链网络", 2028.4, 8.6, 78, C_KR, 0, 32),
        ("AI Scientist多智能体科研", 2029.2, 9.1, 54, C_NAVY, 0, -36),
    ]

    for name, yr, moat, tam, col, dx, dy in bubbles:
        bx = x0 + ((yr - 2026.0) / 5.0) * pw
        by = y1 - ((moat - 8.0) / 2.2) * ph
        r = math.sqrt(tam) * 2.35
        parts.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{r:.1f}" fill="{col}" fill-opacity="0.22" stroke="{col}" stroke-width="2.2"/>')
        parts.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="3.5" fill="{col}"/>')
        parts.append(f'<text x="{bx+dx:.1f}" y="{by+dy:.1f}" text-anchor="middle" font-family="{FONT}" font-size="8.2" font-weight="800" fill="{col}">{name}</text>')
        parts.append(f'<text x="{bx+dx:.1f}" y="{by+dy+11:.1f}" text-anchor="middle" font-family="{MONO}" font-size="7.2" font-weight="700" fill="{C_SLATE}">2035 TAM: ${tam}B</text>')

    parts.append('</svg>')
    return "\n".join(parts)
