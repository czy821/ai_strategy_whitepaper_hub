# -*- coding: utf-8 -*-
"""
9 Vector SVG Chart Generators for the 2026-2035 Prof. Xiaochen Zheng (AI4DESE)
& SUSTech Automation Sophomore Strategy Whitepaper.
Theme: Obsidian Titanium (#0B132B) & Forge Amber (#D95D24) + Cobalt (#1D4ED8) + Teal (#0F766E).
All charts use viewBox="0 0 740 H" for crisp A4 rendering with zero label overlap.
"""
import math

NAVY = "#0B132B"
SLATE = "#475569"
MUTED = "#64748B"
BORDER = "#CBD5E1"
BG_LIGHT = "#F8FAFC"
BLUE = "#1D4ED8"
SKY = "#0EA5E9"
AMBER = "#D95D24"
GOLD = "#F59E0B"
TEAL = "#0F766E"


def svg_radar_zheng_pillars() -> str:
    """Chart 1: 5-Axis Radar (Traditional Automation vs AI4DESE) + Academic Timeline."""
    cx, cy, r = 175, 132, 82
    axes = [
        ("MBSE与SysML v2", 95, 42),
        ("工业本体/知识图谱", 96, 28),
        ("认知数字孪生(CDT)", 94, 48),
        ("GraphRAG/AI智能体", 92, 45),
        ("控制与物理仿真闭环", 88, 82),
    ]
    n = len(axes)

    def pt(idx, val):
        ang = -math.pi / 2 + 2 * math.pi * idx / n
        rr = r * (val / 100.0)
        return cx + rr * math.cos(ang), cy + rr * math.sin(ang)

    parts = [
        '<svg viewBox="0 0 740 250" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#F8FAFC;border:1px solid #E2E8F0;border-radius:4px;">',
        f'<text x="16" y="20" font-size="11" font-weight="800" fill="{NAVY}">图1｜郑晓晨课题组(AI4DESE)五维能力增益雷达与学术演进谱系 (2018–2026)</text>',
    ]
    for ring in (25, 50, 75, 100):
        pts = " ".join(f"{pt(i, ring)[0]:.1f},{pt(i, ring)[1]:.1f}" for i in range(n))
        parts.append(f'<polygon points="{pts}" fill="none" stroke="#CBD5E1" stroke-width="0.9" stroke-dasharray="2,2"/>')
    for i, (lbl, _, _) in enumerate(axes):
        x2, y2 = pt(i, 100)
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#CBD5E1" stroke-width="0.9"/>')
        lx, ly = pt(i, 118)
        anchor = "middle"
        if lx < cx - 18:
            anchor = "end"
        elif lx > cx + 18:
            anchor = "start"
        parts.append(f'<text x="{lx:.1f}" y="{ly + 3:.1f}" font-size="8.6" font-weight="700" fill="{NAVY}" text-anchor="{anchor}">{lbl}</text>')

    trad_pts = " ".join(f"{pt(i, a[2])[0]:.1f},{pt(i, a[2])[1]:.1f}" for i, a in enumerate(axes))
    lab_pts = " ".join(f"{pt(i, a[1])[0]:.1f},{pt(i, a[1])[1]:.1f}" for i, a in enumerate(axes))
    parts.append(f'<polygon points="{trad_pts}" fill="rgba(100,116,139,0.20)" stroke="{MUTED}" stroke-width="1.6"/>')
    parts.append(f'<polygon points="{lab_pts}" fill="rgba(217,93,36,0.22)" stroke="{AMBER}" stroke-width="2.2"/>')
    for i, (_, v1, v2) in enumerate(axes):
        x1, y1 = pt(i, v1)
        x2, y2 = pt(i, v2)
        parts.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="3.2" fill="{AMBER}"/>')
        parts.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="2.6" fill="{MUTED}"/>')

    # Legend under radar
    parts.append(f'<rect x="52" y="232" width="10" height="6" fill="{AMBER}"/><text x="66" y="238" font-size="8" font-weight="700" fill="{NAVY}">AI4DESE课题组赋能后</text>')
    parts.append(f'<rect x="182" y="232" width="10" height="6" fill="{MUTED}"/><text x="196" y="238" font-size="8" fill="{SLATE}">传统自动化本科培养</text>')

    # Right side: Academic Lineage Timeline
    tx = 355
    parts.append(f'<line x1="{tx}" y1="42" x2="{tx}" y2="225" stroke="{BLUE}" stroke-width="2.2"/>')
    milestones = [
        ("2018–2019", "西班牙马德里理工大学(UPM)博士", "Sensors / JMIR: 工业4.0传感与IoT分布式账本", BLUE),
        ("2019–2022", "瑞士EPFL ICT4SM博士后 (EU H2020)", "IJPR 2022高被引: 提出认知数字孪生(CDT)与RMPFQ本体", TEAL),
        ("2023–2024", "加入南科大自动化与智能制造学院", "创立AI4DESE实验室; JMS 2023航空制造本体工程系统", NAVY),
        ("2025–2026", "AI4MBSE + GraphRAG 范式突破", "CAIE 2026综述 + Design-on-Graph + 制药/航空语义运维", AMBER),
    ]
    for idx, (yr, head, sub, col) in enumerate(milestones):
        yy = 50 + idx * 46
        parts.append(f'<circle cx="{tx}" cy="{yy + 6}" r="5.5" fill="{col}" stroke="#FFFFFF" stroke-width="1.5"/>')
        parts.append(f'<rect x="{tx + 14}" y="{yy - 6}" width="355" height="36" rx="4" fill="#FFFFFF" stroke="#E2E8F0"/>')
        parts.append(f'<rect x="{tx + 14}" y="{yy - 6}" width="4" height="36" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{tx + 24}" y="{yy + 7}" font-size="8.6" font-weight="800" fill="{col}">{yr} · {head}</text>')
        parts.append(f'<text x="{tx + 24}" y="{yy + 21}" font-size="7.8" fill="{SLATE}">{sub}</text>')

    parts.append("</svg>")
    return "".join(parts)


def svg_ai4mbse_architecture() -> str:
    """Chart 2: 4-Layer Closed-Loop Architecture of AI4DESE Lab."""
    parts = [
        '<svg viewBox="0 0 740 232" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#F8FAFC;border:1px solid #E2E8F0;border-radius:4px;">',
        f'<text x="16" y="20" font-size="11" font-weight="800" fill="{NAVY}">图2｜AI4DESE 实验室核心技术栈：AI4MBSE × 工业本体 × 认知数字孪生四层闭环架构</text>',
    ]
    layers = [
        ("L4 · 智能体与认知推理层", "AI4MBSE & GraphRAG Agents", "Design-on-Graph · LLM需求解析 · 多智能体协同 · 根因推理", AMBER, "#FFF7ED"),
        ("L3 · 模型驱动与数字孪生层", "MBSE & Cognitive Digital Twin", "SysML v2 / KARMA · NVIDIA Omniverse · Simulink/ROS 2联合仿真", BLUE, "#EFF6FF"),
        ("L2 · 语义建模与知识图谱层", "Industrial Ontology & KG", "BFO / IOF-Core · OWL/RDF · RMPFQ质量本体 · Neo4j / SPARQL", TEAL, "#F0FDFA"),
        ("L1 · 物理系统与感知执行层", "Physical Assets & IoT Telemetry", "航空制造产线 · eVTOL/机器人 · PLC/嵌入式传感 · 实时状态流", NAVY, "#F1F5F9"),
    ]
    bx, bw, bh = 28, 520, 38
    for i, (title, tag, desc, col, bg) in enumerate(layers):
        yy = 36 + i * 47
        parts.append(f'<rect x="{bx}" y="{yy}" width="{bw}" height="{bh}" rx="4" fill="{bg}" stroke="{col}" stroke-width="1.4"/>')
        parts.append(f'<rect x="{bx}" y="{yy}" width="6" height="{bh}" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{bx + 15}" y="{yy + 15}" font-size="9.2" font-weight="800" fill="{NAVY}">{title}</text>')
        parts.append(f'<text x="{bx + 215}" y="{yy + 15}" font-size="8" font-weight="700" fill="{col}">[{tag}]</text>')
        parts.append(f'<text x="{bx + 15}" y="{yy + 30}" font-size="8" fill="{SLATE}">{desc}</text>')
        if i < 3:
            mx = bx + bw / 2
            parts.append(f'<line x1="{mx - 30}" y1="{yy + bh}" x2="{mx - 30}" y2="{yy + 47}" stroke="{MUTED}" stroke-width="1.4"/>')
            parts.append(f'<polygon points="{mx - 33},{yy + 44} {mx - 27},{yy + 44} {mx - 30},{yy + 48}" fill="{MUTED}"/>')
            parts.append(f'<line x1="{mx + 30}" y1="{yy + 47}" x2="{mx + 30}" y2="{yy + bh}" stroke="{AMBER}" stroke-width="1.4"/>')
            parts.append(f'<polygon points="{mx + 27},{yy + bh + 4} {mx + 33},{yy + bh + 4} {mx + 30},{yy + bh}" fill="{AMBER}"/>')

    # Right closed-loop panel
    rx, ry, rw, rh = 568, 36, 152, 179
    parts.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="5" fill="{NAVY}"/>')
    parts.append(f'<text x="{rx + 12}" y="{ry + 22}" font-size="9.5" font-weight="800" fill="{GOLD}">核心闭环价值链</text>')
    bullets = [
        ("1. 消除语义鸿沟", "自然语言需求 → SysML v2"),
        ("2. 可追溯性验证", "OWL/SPARQL 自动一致性检查"),
        ("3. 虚实同步演化", "物理IoT实时驱动孪生体"),
        ("4. 认知决策反哺", "GraphRAG生成最优控制/维保"),
    ]
    for idx, (b1, b2) in enumerate(bullets):
        by = ry + 45 + idx * 33
        parts.append(f'<text x="{rx + 12}" y="{by}" font-size="8.2" font-weight="700" fill="#FFFFFF">{b1}</text>')
        parts.append(f'<text x="{rx + 12}" y="{by + 13}" font-size="7.3" fill="#CBD5E1">{b2}</text>')

    parts.append("</svg>")
    return "".join(parts)


def svg_industry_bubble() -> str:
    """Chart 3: High-Value Industries Bubble Matrix (Barrier vs CAGR, Size=Fit)."""
    parts = [
        '<svg viewBox="0 0 740 242" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#F8FAFC;border:1px solid #E2E8F0;border-radius:4px;">',
        f'<text x="16" y="20" font-size="11" font-weight="800" fill="{NAVY}">图3｜强相关高附加值未来产业矩阵：技术壁垒 × 2026–2030年均增速(CAGR) × 课题组契合度</text>',
    ]
    ox, oy, pw, ph = 64, 36, 500, 172
    parts.append(f'<rect x="{ox}" y="{oy}" width="{pw}" height="{ph}" fill="#FFFFFF" stroke="#CBD5E1"/>')
    # Grid lines
    for xv in (75, 80, 85, 90, 95):
        xx = ox + (xv - 72) / 26.0 * pw
        parts.append(f'<line x1="{xx:.1f}" y1="{oy}" x2="{xx:.1f}" y2="{oy + ph}" stroke="#E2E8F0" stroke-dasharray="3,3"/>')
        parts.append(f'<text x="{xx:.1f}" y="{oy + ph + 13}" font-size="8" fill="{MUTED}" text-anchor="middle">{xv}</text>')
    for yv in (20, 30, 40):
        yy = oy + ph - (yv - 15) / 32.0 * ph
        parts.append(f'<line x1="{ox}" y1="{yy:.1f}" x2="{ox + pw}" y2="{yy:.1f}" stroke="#E2E8F0" stroke-dasharray="3,3"/>')
        parts.append(f'<text x="{ox - 8}" y="{yy + 3:.1f}" font-size="8" fill="{MUTED}" text-anchor="end">{yv}%</text>')

    parts.append(f'<text x="{ox + pw / 2}" y="{oy + ph + 27}" font-size="8.5" font-weight="700" fill="{NAVY}" text-anchor="middle">技术与适航/行业壁垒指数 (0–100)</text>')
    parts.append(f'<text x="18" y="{oy + ph / 2}" font-size="8.5" font-weight="700" fill="{NAVY}" transform="rotate(-90, 18, {oy + ph / 2})" text-anchor="middle">市场复合增速 CAGR (%)</text>')

    bubbles = [
        ("低空经济与eVTOL/航空", 92, 38, 96, AMBER, 0, -35, "middle"),
        ("国产工业软件 CAx/PLM", 89, 26, 94, BLUE, 32, 4, "start"),
        ("半导体/智能制造CDT", 86, 29, 90, TEAL, -29, 3, "end"),
        ("具身智能与机器人系统", 85, 42, 84, "#7C3AED", -24, -14, "end"),
        ("智能汽车E/E与功能安全", 80, 22, 88, NAVY, -27, 4, "end"),
    ]
    for name, bar, cagr, fit, col, dx, dy, anchor in bubbles:
        bx = ox + (bar - 72) / 26.0 * pw
        by = oy + ph - (cagr - 15) / 32.0 * ph
        rr = (fit - 72) * 0.85 + 8
        parts.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{rr:.1f}" fill="{col}" fill-opacity="0.22" stroke="{col}" stroke-width="2"/>')
        parts.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="3" fill="{col}"/>')
        parts.append(f'<text x="{bx + dx:.1f}" y="{by + dy:.1f}" font-size="8.0" font-weight="800" fill="{col}" text-anchor="{anchor}">{name}({fit})</text>')

    # Right summary box
    parts.append(f'<rect x="578" y="36" width="146" height="172" rx="4" fill="#FFFFFF" stroke="#E2E8F0"/>')
    parts.append(f'<text x="588" y="54" font-size="9" font-weight="800" fill="{NAVY}">战略卡位优先级</text>')
    notes = [
        ("T1 首选卡位", "低空eVTOL & 航空MBSE", "适航刚需 + 郑老师强项", AMBER),
        ("T1 并行卡位", "国产工业软件 / SysML v2", "信创替代 + AI4MBSE", BLUE),
        ("T2 高弹赛道", "半导体/高端装备CDT", "粤港澳大湾区产线密集", TEAL),
        ("T2 长期期权", "具身智能系统工程", "V&V验证 + 语义本体", "#7C3AED"),
    ]
    for idx, (t1, t2, t3, col) in enumerate(notes):
        ny = 72 + idx * 35
        parts.append(f'<text x="588" y="{ny}" font-size="7.5" font-weight="800" fill="{col}">{t1}: {t2}</text>')
        parts.append(f'<text x="588" y="{ny + 12}" font-size="7.1" fill="{SLATE}">{t3}</text>')

    parts.append("</svg>")
    return "".join(parts)


def svg_salary_benchmarks() -> str:
    """Chart 4: 2026 Compensation Benchmarks (China RMB vs US USD)."""
    parts = [
        '<svg viewBox="0 0 740 230" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#F8FAFC;border:1px solid #E2E8F0;border-radius:4px;">',
        f'<text x="16" y="20" font-size="11" font-weight="800" fill="{NAVY}">图4｜2026年强相关核心岗位薪酬穿透对比（中国大湾区/长三角 vs. 美国主流市场）</text>',
    ]
    roles = [
        ("MBSE / 系统架构师 (适航/E/E)", 40, 80, 175, 320),
        ("GraphRAG / 工业知识图谱专家", 38, 75, 180, 310),
        ("认知数字孪生 / Omniverse仿真", 35, 68, 165, 285),
        ("AI系统 / 具身智能架构师", 45, 90, 210, 420),
    ]
    # Left panel: China RMB (万/年)
    parts.append(f'<text x="20" y="42" font-size="9" font-weight="800" fill="{AMBER}">中国一线城市 3–6年经验 (万RMB/年)</text>')
    lx, ly, lw = 195, 54, 155
    for i, (role, c_lo, c_hi, _, _) in enumerate(roles):
        yy = ly + i * 40
        parts.append(f'<text x="18" y="{yy + 14}" font-size="8" font-weight="700" fill="{NAVY}">{role}</text>')
        parts.append(f'<rect x="{lx}" y="{yy + 2}" width="{lw}" height="16" rx="2" fill="#E2E8F0"/>')
        x1 = lx + (c_lo / 100.0) * lw
        w1 = ((c_hi - c_lo) / 100.0) * lw
        parts.append(f'<rect x="{x1:.1f}" y="{yy + 2}" width="{w1:.1f}" height="16" rx="2" fill="{AMBER}"/>')
        parts.append(f'<text x="{x1 + w1 + 5:.1f}" y="{yy + 13}" font-size="7.8" font-weight="800" fill="{AMBER}">{c_lo}–{c_hi}万</text>')

    # Right panel: US USD ($k/年)
    parts.append(f'<text x="415" y="42" font-size="9" font-weight="800" fill="{BLUE}">美国 Senior/Staff 总包 ($k USD/年)</text>')
    rx, rw = 415, 250
    for i, (_, _, _, u_lo, u_hi) in enumerate(roles):
        yy = ly + i * 40
        parts.append(f'<rect x="{rx}" y="{yy + 2}" width="{rw}" height="16" rx="2" fill="#E2E8F0"/>')
        x2 = rx + (u_lo / 480.0) * rw
        w2 = ((u_hi - u_lo) / 480.0) * rw
        parts.append(f'<rect x="{x2:.1f}" y="{yy + 2}" width="{w2:.1f}" height="16" rx="2" fill="{BLUE}"/>')
        parts.append(f'<text x="{x2 + w2 + 5:.1f}" y="{yy + 13}" font-size="7.8" font-weight="800" fill="{BLUE}">${u_lo}k–${u_hi}k</text>')

    parts.append(f'<text x="16" y="218" font-size="7.5" fill="{MUTED}">注：国内应届硕士起薪普遍22–38万；具备CAAC适航/SysML v2/GraphRAG落地经验者3–5年即可触达50–80万区间。</text>')
    parts.append("</svg>")
    return "".join(parts)


def svg_career_scissor() -> str:
    """Chart 5: 10-Year Value Scissor (Traditional Engineer vs AI4MBSE+CDT Architect)."""
    parts = [
        '<svg viewBox="0 0 740 210" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#F8FAFC;border:1px solid #E2E8F0;border-radius:4px;">',
        f'<text x="16" y="20" font-size="11" font-weight="800" fill="{NAVY}">图5｜2026–2035 十年期岗位价值剪刀差：传统单一执行层 vs. AI4MBSE与认知数字孪生架构师</text>',
    ]
    ox, oy, pw, ph = 65, 36, 480, 140
    parts.append(f'<rect x="{ox}" y="{oy}" width="{pw}" height="{ph}" fill="#FFFFFF" stroke="#CBD5E1"/>')
    years = [2026, 2028, 2030, 2032, 2035]
    trad = [25, 27, 26, 24, 22]
    comp = [32, 50, 75, 105, 145]

    def px(idx):
        return ox + idx / 4.0 * pw

    def py(val):
        return oy + ph - (val / 160.0) * ph

    for yv in (40, 80, 120):
        yy = py(yv)
        parts.append(f'<line x1="{ox}" y1="{yy:.1f}" x2="{ox + pw}" y2="{yy:.1f}" stroke="#E2E8F0" stroke-dasharray="3,3"/>')
        parts.append(f'<text x="{ox - 8}" y="{yy + 3:.1f}" font-size="8" fill="{MUTED}" text-anchor="end">{yv}万</text>')

    for idx, yr in enumerate(years):
        xx = px(idx)
        parts.append(f'<text x="{xx:.1f}" y="{oy + ph + 14}" font-size="8.2" font-weight="700" fill="{NAVY}" text-anchor="middle">{yr}</text>')

    t_pts = " ".join(f"{px(i):.1f},{py(v):.1f}" for i, v in enumerate(trad))
    c_pts = " ".join(f"{px(i):.1f},{py(v):.1f}" for i, v in enumerate(comp))
    parts.append(f'<polyline points="{t_pts}" fill="none" stroke="{MUTED}" stroke-width="2.2" stroke-dasharray="5,3"/>')
    parts.append(f'<polyline points="{c_pts}" fill="none" stroke="{AMBER}" stroke-width="2.8"/>')
    for i in range(5):
        parts.append(f'<circle cx="{px(i):.1f}" cy="{py(trad[i]):.1f}" r="3.2" fill="{MUTED}"/>')
        parts.append(f'<circle cx="{px(i):.1f}" cy="{py(comp[i]):.1f}" r="3.8" fill="{AMBER}"/>')
        lx = px(i) + (16 if i == 0 else (-10 if i == 4 else 0))
        ly = py(comp[i]) + (14 if i == 0 else -8)
        parts.append(f'<text x="{lx:.1f}" y="{ly:.1f}" font-size="8" font-weight="800" fill="{AMBER}" text-anchor="middle">{comp[i]}万</text>')

    # Callout box
    parts.append(f'<rect x="562" y="36" width="162" height="140" rx="4" fill="{NAVY}"/>')
    parts.append(f'<text x="574" y="56" font-size="9" font-weight="800" fill="{GOLD}">剪刀差核心机制</text>')
    parts.append(f'<text x="574" y="76" font-size="7.8" fill="#FFFFFF" font-weight="700">1. LLM吞噬纯编码/画图</text>')
    parts.append(f'<text x="574" y="90" font-size="7.3" fill="#CBD5E1">基础PLC/简单CAD/CRUD</text>')
    parts.append(f'<text x="574" y="102" font-size="7.3" fill="#CBD5E1">边际溢价持续走低</text>')
    parts.append(f'<text x="574" y="124" font-size="7.8" fill="#38BDF8" font-weight="700">2. 系统定义权溢价飙升</text>')
    parts.append(f'<text x="574" y="138" font-size="7.3" fill="#CBD5E1">懂物理控制+SysML本体</text>')
    parts.append(f'<text x="574" y="150" font-size="7.3" fill="#CBD5E1">+GraphRAG的架构师稀缺</text>')
    parts.append("</svg>")
    return "".join(parts)


def svg_skill_tree() -> str:
    """Chart 6: 4-Column Competency Tree mapping SUSTech Courses + Self-Study."""
    parts = [
        '<svg viewBox="0 0 740 242" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#F8FAFC;border:1px solid #E2E8F0;border-radius:4px;">',
        f'<text x="16" y="20" font-size="11" font-weight="800" fill="{NAVY}">图6｜南科大自动化大二起步四维能力树：校内课程 × 开源硬核技术栈映射</text>',
    ]
    cols = [
        ("柱1 · 系统与控制底座", BLUE, ["SUSTech: 自控/现控/信号", "SysML v2 文本与图形建模", "INCOSE SE Handbook v5", "Cameo / SysIDE 工具链", "适航标准 ARP4754A 入门"]),
        ("柱2 · 本体与知识图谱", TEAL, ["BFO 顶层本体 & IOF-Core", "OWL 2 / RDF / SHACL 校验", "Protégé 本体构建实战", "Neo4j + Cypher 图数据库", "SPARQL 语义推理查询"]),
        ("柱3 · LLM与GraphRAG", AMBER, ["Python / PyTorch / FastAPI", "Microsoft GraphRAG 源码", "LlamaIndex / LangGraph", "实体抽取与本体对齐Prompt", "Design-on-Graph 自动化"]),
        ("柱4 · 物理仿真与孪生", NAVY, ["C++ / ROS 2 Humble/Jazzy", "MATLAB / Simulink 联合仿真", "NVIDIA Omniverse Isaac Sim", "MQTT / OPC-UA 工业通信", "虚实同步与闭环控制验证"]),
    ]
    w = 166
    for idx, (title, col, items) in enumerate(cols):
        xx = 16 + idx * 180
        parts.append(f'<rect x="{xx}" y="34" width="{w}" height="194" rx="4" fill="#FFFFFF" stroke="{col}" stroke-width="1.3"/>')
        parts.append(f'<rect x="{xx}" y="34" width="{w}" height="24" rx="3" fill="{col}"/>')
        parts.append(f'<text x="{xx + w / 2}" y="50" font-size="8.6" font-weight="800" fill="#FFFFFF" text-anchor="middle">{title}</text>')
        for j, it in enumerate(items):
            yy = 76 + j * 30
            parts.append(f'<rect x="{xx + 8}" y="{yy - 11}" width="{w - 16}" height="22" rx="3" fill="#F8FAFC" stroke="#E2E8F0"/>')
            parts.append(f'<text x="{xx + 14}" y="{yy + 3}" font-size="7.6" font-weight="600" fill="{NAVY}">{it}</text>')

    parts.append("</svg>")
    return "".join(parts)


def svg_uni_heatmap() -> str:
    """Chart 7: Global Graduate Program Heatmap (Research Fit x Advisor Leverage x Career)."""
    parts = [
        '<svg viewBox="0 0 740 252" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#F8FAFC;border:1px solid #E2E8F0;border-radius:4px;">',
        f'<text x="16" y="19" font-size="11" font-weight="800" fill="{NAVY}">图7｜全球深造名校战略热力矩阵：研究契合度 × 郑晓晨教授学术人脉杠杆 × 产业转化</text>',
    ]
    headers = ["目标院校与项目方向", "课题契合", "导师杠杆", "产业转化", "推荐优先级"]
    rows = [
        ("EPFL (瑞士洛桑) · 机械/机器人/ICT4SM", 98, 99, 90, "T0 极力冲刺"),
        ("ETH Zurich (苏黎世联邦) · 机器人与系统", 94, 92, 93, "T0 极力冲刺"),
        ("TU Munich (慕尼黑工大) · 智能制造/航空", 93, 90, 92, "T1 欧洲主申"),
        ("Georgia Tech (佐治亚理工) · ISyE / AE", 95, 86, 94, "T1 北美首选"),
        ("MIT (SDM) / CMU (RI) · 系统与机器人", 91, 82, 97, "T1 顶尖冲刺"),
        ("KAIST (韩国) · ISysE / 机械与数字孪生", 93, 88, 92, "T1 亚洲高性价比"),
        ("NUS / NTU (新加坡) · 工业4.0与AI系统", 92, 90, 89, "T1 稳健保底+"),
        ("清华 / 上交 / 浙大 / 南科大直博", 90, 96, 91, "T1 国内保研"),
    ]
    col_x = [16, 290, 390, 490, 595]
    parts.append(f'<rect x="16" y="30" width="708" height="20" fill="{NAVY}" rx="3"/>')
    for idx, h in enumerate(headers):
        anchor = "start" if idx == 0 else "middle"
        hx = col_x[idx] + (8 if idx == 0 else 45)
        parts.append(f'<text x="{hx}" y="44" font-size="8.2" font-weight="700" fill="#FFFFFF" text-anchor="{anchor}">{h}</text>')

    def cell_color(v):
        if v >= 95:
            return "#D95D24", "#FFFFFF"
        if v >= 90:
            return "#1D4ED8", "#FFFFFF"
        return "#0F766E", "#FFFFFF"

    for r_idx, (uni, s1, s2, s3, tier) in enumerate(rows):
        yy = 54 + r_idx * 24
        bg = "#FFFFFF" if r_idx % 2 == 0 else "#F1F5F9"
        parts.append(f'<rect x="16" y="{yy}" width="708" height="21" fill="{bg}" stroke="#E2E8F0" stroke-width="0.6"/>')
        parts.append(f'<text x="24" y="{yy + 14}" font-size="8.0" font-weight="700" fill="{NAVY}">{uni}</text>')
        for c_idx, val in enumerate((s1, s2, s3)):
            cc, tc = cell_color(val)
            cx = col_x[c_idx + 1] + 15
            parts.append(f'<rect x="{cx}" y="{yy + 2.5}" width="60" height="16" rx="3" fill="{cc}"/>')
            parts.append(f'<text x="{cx + 30}" y="{yy + 13.5}" font-size="7.8" font-weight="800" fill="{tc}" text-anchor="middle">{val}</text>')
        parts.append(f'<text x="{col_x[4] + 45}" y="{yy + 14}" font-size="7.8" font-weight="800" fill="{AMBER}" text-anchor="middle">{tier}</text>')

    parts.append("</svg>")
    return "".join(parts)


def svg_roadmap_gantt() -> str:
    """Chart 8: 3-Year Execution Gantt Roadmap (2026.11 - 2029.06)."""
    parts = [
        '<svg viewBox="0 0 740 245" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#F8FAFC;border:1px solid #E2E8F0;border-radius:4px;">',
        f'<text x="16" y="20" font-size="11" font-weight="800" fill="{NAVY}">图8｜南科大自动化大二至大四（2026.11–2029.06）三年期执行甘特图</text>',
    ]
    quarters = ["26冬/27春", "27夏(大二暑)", "27秋(大三上)", "28春(大三下)", "28夏(大三暑)", "28秋–29春(大四)"]
    gx, gw = 165, 555
    qw = gw / len(quarters)
    for i, q in enumerate(quarters):
        xx = gx + i * qw
        parts.append(f'<rect x="{xx:.1f}" y="32" width="{qw:.1f}" height="196" fill="{"#FFFFFF" if i%2==0 else "#F1F5F9"}" stroke="#CBD5E1" stroke-width="0.6"/>')
        parts.append(f'<text x="{xx + qw/2:.1f}" y="46" font-size="7.8" font-weight="800" fill="{NAVY}" text-anchor="middle">{q}</text>')

    tracks = [
        ("GPA与专业核心课", [(0, 2.2, "大二数理/电路/C++", BLUE), (2.2, 4.0, "大三自控/嵌入式/AI", BLUE), (4.0, 6.0, "高阶选修与毕设", NAVY)]),
        ("AI4DESE进组与论文", [(0, 1.0, "精读3篇代表作+1v1", TEAL), (1.0, 3.0, "承接图谱/解析子模块", TEAL), (3.0, 5.2, "一作/二作论文投稿", AMBER)]),
        ("L1→L3 硬核项目", [(0, 1.2, "L1: SysML+Neo4j", AMBER), (1.2, 3.2, "L2: GraphRAG+ROS2", AMBER), (3.2, 5.5, "L3: eVTOL/产线CDT", BLUE)]),
        ("竞赛 / 大创 / 实习", [(0.8, 2.8, "大创立项/RoboMaster", "#7C3AED"), (3.5, 5.0, "暑研(EPFL)或名企实习", "#7C3AED")]),
        ("深造与求职冲刺", [(2.5, 4.2, "托福/GRE与套磁准备", MUTED), (4.2, 6.0, "保研/欧陆北美Offer收割", AMBER)]),
    ]
    for idx, (tname, bars) in enumerate(tracks):
        yy = 62 + idx * 34
        parts.append(f'<text x="16" y="{yy + 14}" font-size="8.2" font-weight="800" fill="{NAVY}">{tname}</text>')
        for s, e, lbl, col in bars:
            bx = gx + s * qw + 3
            bw = (e - s) * qw - 6
            parts.append(f'<rect x="{bx:.1f}" y="{yy + 2}" width="{bw:.1f}" height="20" rx="3" fill="{col}"/>')
            parts.append(f'<text x="{bx + bw/2:.1f}" y="{yy + 15}" font-size="7.2" font-weight="700" fill="#FFFFFF" text-anchor="middle">{lbl}</text>')

    parts.append("</svg>")
    return "".join(parts)


def svg_cybernetic_loop() -> str:
    """Chart 9: Personal Growth Cybernetic Feedback Control Loop."""
    parts = [
        '<svg viewBox="0 0 740 205" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#F8FAFC;border:1px solid #E2E8F0;border-radius:4px;">',
        f'<text x="16" y="20" font-size="11" font-weight="800" fill="{NAVY}">图9｜大二学生个人成长自适应闭环控制系统 (Cybernetic Growth Loop)</text>',
    ]
    boxes = [
        (22, 62, 118, 52, NAVY, "目标设定 r(t)", "GPA ≥ 3.7 + 论文\n+ L1–L3 开源项目"),
        (178, 62, 138, 52, BLUE, "控制器 Controller", "每周2h组会对齐\n月度能力偏差审计"),
        (356, 62, 162, 52, AMBER, "被控对象 Plant", "课程学习 + AI4DESE科研\n+ 硬核工程实战"),
        (558, 62, 160, 52, TEAL, "可验证产出 y(t)", "顶刊/顶会论文 · GitHub\n顶校推荐信 · 高薪Offer"),
    ]
    for x, y, w, h, col, t1, t2 in boxes:
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="#FFFFFF" stroke="{col}" stroke-width="1.8"/>')
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="18" rx="3" fill="{col}"/>')
        parts.append(f'<text x="{x + w/2}" y="{y + 12}" font-size="8.2" font-weight="800" fill="#FFFFFF" text-anchor="middle">{t1}</text>')
        for li, line in enumerate(t2.split("\n")):
            parts.append(f'<text x="{x + w/2}" y="{y + 32 + li * 12}" font-size="7.6" font-weight="600" fill="{NAVY}" text-anchor="middle">{line}</text>')

    # Forward arrows
    for x1, x2 in [(140, 178), (316, 356), (518, 558)]:
        parts.append(f'<line x1="{x1}" y1="88" x2="{x2 - 4}" y2="88" stroke="{NAVY}" stroke-width="1.8"/>')
        parts.append(f'<polygon points="{x2 - 6},84 {x2},88 {x2 - 6},92" fill="{NAVY}"/>')

    # Feedback path
    parts.append(f'<polyline points="638,114 638,162 247,162 247,114" fill="none" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="4,3"/>')
    parts.append(f'<polygon points="243,118 251,118 247,112" fill="{AMBER}"/>')
    parts.append(f'<rect x="330" y="148" width="220" height="24" rx="4" fill="#FFF7ED" stroke="{AMBER}"/>')
    parts.append(f'<text x="440" y="163" font-size="8" font-weight="800" fill="{AMBER}" text-anchor="middle">反馈传感器：代码PR合并率 / 导师反馈 / 绩点</text>')
    parts.append("</svg>")
    return "".join(parts)
