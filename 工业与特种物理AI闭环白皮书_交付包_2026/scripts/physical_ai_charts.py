# -*- coding: utf-8 -*-
"""
Vector SVG chart generators for the 2026-2035 Industrial & Special-Purpose Physical AI
Closed-Loop Whitepaper.
Palette: Obsidian Titanium (#0B132B), Cobalt Steel (#1D4ED8), Forge Amber (#D95D24),
Emerald Teal (#0F766E), Slate Neutrals.
All SVG viewBoxes are geometry-locked for strict zero-overflow A4 pagination.
"""

FONT = "'Noto Sans CJK SC', 'Noto Sans', 'PingFang SC', 'Microsoft YaHei', 'SimHei', sans-serif"
MONO = "'Noto Sans Mono CJK SC', 'Consolas', 'Microsoft YaHei', monospace"

C_NAVY = "#0B132B"
C_SLATE = "#1E293B"
C_MUTED = "#64748B"
C_GRID = "#CBD5E1"
C_LIGHT = "#F1F5F9"
C_US = "#1D4ED8"
C_CN = "#D95D24"
C_KR = "#0F766E"
C_CYAN = "#0284C7"
C_PURPLE = "#6D28D9"


def svg_closed_loop_architecture() -> str:
    """Chart 1: Dual-Rate Industrial & Special Physical AI Closed-Loop Architecture."""
    W, H = 740, 262
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{C_NAVY}">工业与特种物理AI“双速率三闭环”工程总架构（10-50Hz认知 × 1kHz力控 × Sim2Real数据飞轮）</text>')

    parts.append('<defs>'
                 '<marker id="a_dark" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M 0 1 L 10 5 L 0 9 z" fill="#1E293B"/></marker>'
                 '<marker id="a_us" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M 0 1 L 10 5 L 0 9 z" fill="#1D4ED8"/></marker>'
                 '<marker id="a_cn" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M 0 1 L 10 5 L 0 9 z" fill="#D95D24"/></marker>'
                 '<marker id="a_kr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M 0 1 L 10 5 L 0 9 z" fill="#0F766E"/></marker>'
                 '</defs>')

    # Outer Loop Banner (Offline Sim2Real)
    parts.append(f'<rect x="16" y="32" width="708" height="44" rx="5" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1" stroke-dasharray="4,2"/>')
    parts.append(f'<text x="28" y="49" font-family="{FONT}" font-size="9.2" font-weight="700" fill="{C_NAVY}">离线闭环 // Sim2Real 合成数据工厂与真机失败案例回流（NVIDIA Cosmos / Isaac Lab / MuJoCo MJX）</text>')
    parts.append(f'<text x="28" y="65" font-family="{FONT}" font-size="8" fill="{C_SLATE}">产线边缘异常（滑脱/微偏位/反光/遮挡）自动录包 → 物理引擎百万次域随机化增强 → WAM/VLA后训练权重OTA下发</text>')

    # Slow Cognitive Loop (10-50 Hz)
    parts.append(f'<rect x="16" y="88" width="212" height="72" rx="5" fill="#EFF6FF" stroke="{C_US}" stroke-width="1.5"/>')
    parts.append(f'<text x="122" y="106" text-anchor="middle" font-family="{FONT}" font-size="9.5" font-weight="700" fill="{C_US}">慢闭环：世界动作模型 (10-50Hz)</text>')
    parts.append(f'<text x="122" y="122" text-anchor="middle" font-family="{FONT}" font-size="8" fill="{C_SLATE}">• GR00T 2 / π0.7 / Helix 02 连续流匹配</text>')
    parts.append(f'<text x="122" y="136" text-anchor="middle" font-family="{FONT}" font-size="8" fill="{C_SLATE}">• 预测未来物理视频 + 动作块 (Action Chunk)</text>')
    parts.append(f'<text x="122" y="150" text-anchor="middle" font-family="{MONO}" font-size="7.6" font-weight="700" fill="{C_NAVY}">端侧算力: Jetson Thor (FP4离线自治)</text>')

    # Arrow Slow -> Fast
    parts.append(f'<line x1="228" y1="124" x2="262" y2="124" stroke="{C_US}" stroke-width="1.8" marker-end="url(#a_us)"/>')
    parts.append(f'<text x="245" y="116" text-anchor="middle" font-family="{MONO}" font-size="7.2" font-weight="700" fill="{C_US}">轨迹目标</text>')

    # Fast Reflex Loop (1kHz)
    parts.append(f'<rect x="264" y="88" width="212" height="72" rx="5" fill="#FFF7ED" stroke="{C_CN}" stroke-width="1.5"/>')
    parts.append(f'<text x="370" y="106" text-anchor="middle" font-family="{FONT}" font-size="9.5" font-weight="700" fill="{C_CN}">快闭环：高频力控小脑 (1kHz)</text>')
    parts.append(f'<text x="370" y="122" text-anchor="middle" font-family="{FONT}" font-size="8" fill="{C_SLATE}">• 阻抗/导纳柔顺控制 + WBC全身动力学</text>')
    parts.append(f'<text x="370" y="136" text-anchor="middle" font-family="{FONT}" font-size="8" fill="{C_SLATE}">• 亚牛顿级力矩限幅 &amp; 碰撞硬件急停</text>')
    parts.append(f'<text x="370" y="150" text-anchor="middle" font-family="{MONO}" font-size="7.6" font-weight="700" fill="{C_NAVY}">确定性总线: EtherCAT / CAN-FD (&lt;1ms)</text>')

    # Arrow Fast -> Physical Plant
    parts.append(f'<line x1="476" y1="124" x2="510" y2="124" stroke="{C_CN}" stroke-width="1.8" marker-end="url(#a_cn)"/>')
    parts.append(f'<text x="493" y="116" text-anchor="middle" font-family="{MONO}" font-size="7.2" font-weight="700" fill="{C_CN}">力矩电流</text>')

    # Physical Plant & Extreme Environment
    parts.append(f'<rect x="512" y="88" width="212" height="72" rx="5" fill="#F0FDFA" stroke="{C_KR}" stroke-width="1.5"/>')
    parts.append(f'<text x="618" y="106" text-anchor="middle" font-family="{FONT}" font-size="9.5" font-weight="700" fill="{C_KR}">物理本体与高危工业现场</text>')
    parts.append(f'<text x="618" y="122" text-anchor="middle" font-family="{FONT}" font-size="8" fill="{C_SLATE}">• 多指灵巧手 / 高爆发行星滚柱丝杠关节</text>')
    parts.append(f'<text x="618" y="136" text-anchor="middle" font-family="{FONT}" font-size="8" fill="{C_SLATE}">• 洁净室(ISO) / 防爆(Ex) / 核辐射 / 产线</text>')
    parts.append(f'<text x="618" y="150" text-anchor="middle" font-family="{MONO}" font-size="7.6" font-weight="700" fill="{C_NAVY}">硬指标: MTBF&gt;2000h / 节拍对齐人工</text>')

    # Feedback Sensor Strip (Bottom)
    parts.append(f'<rect x="16" y="182" width="708" height="48" rx="5" fill="#0B132B"/>')
    parts.append(f'<text x="28" y="200" font-family="{FONT}" font-size="9.2" font-weight="700" fill="#38BDF8">多模态紧耦合感知反馈环（Sensor Fusion Feedback）</text>')
    parts.append(f'<text x="28" y="217" font-family="{FONT}" font-size="8.1" fill="#E2E8F0">视触觉皮肤(GelSight/压阻) + 六维腕力传感器 + 3D LiDAR-Inertial无GPS建图 + 红外热成像穿烟 + 关节编码器</text>')

    # Vertical Loop Arrows
    parts.append(f'<path d="M 618 160 L 618 180" stroke="{C_KR}" stroke-width="1.6" marker-end="url(#a_kr)"/>')
    parts.append(f'<path d="M 370 182 L 370 162" stroke="{C_CN}" stroke-width="1.6" marker-end="url(#a_cn)"/>')
    parts.append(f'<path d="M 122 182 L 122 162" stroke="{C_US}" stroke-width="1.6" marker-end="url(#a_us)"/>')
    parts.append(f'<path d="M 618 88 L 618 78" stroke="#64748B" stroke-width="1.4" stroke-dasharray="3,2" marker-end="url(#a_dark)"/>')
    parts.append(f'<path d="M 122 76 L 122 86" stroke="#64748B" stroke-width="1.4" marker-end="url(#a_dark)"/>')

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.6" fill="{C_MUTED}">核心工程壁垒：纯大模型缺少1kHz力学稳定性，传统PLC缺少泛化语义；只有“双速率硬件闭环+失败数据飞轮”才能穿透工业与特种高毛利场景。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_sector_value_matrix() -> str:
    """Chart 2: 6 High-Value Industrial & Special Physical AI Segments Opportunity Matrix."""
    W, H = 740, 246
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="20" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">2026–2035 工业与特种物理AI六大高附加值垂直赛道价值矩阵（气泡面积=2035预测子市场TAM）</text>')

    x0, y0, pw, ph = 64, 34, 646, 166
    parts.append(f'<rect x="{x0}" y="{y0}" width="{pw}" height="{ph}" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')

    for yr in [2026, 2027, 2028, 2029, 2030, 2031, 2032]:
        gx = x0 + (yr - 2026) / 6.0 * pw
        parts.append(f'<line x1="{gx:.1f}" y1="{y0}" x2="{gx:.1f}" y2="{y0+ph}" stroke="#E2E8F0" stroke-width="0.9" stroke-dasharray="3,2"/>')
        parts.append(f'<text x="{gx:.1f}" y="{y0+ph+13}" text-anchor="middle" font-family="{MONO}" font-size="8.2" fill="{C_MUTED}">{yr}年</text>')

    for mv in [80, 84, 88, 92, 96, 100]:
        gy = y0 + ph - (mv - 80) / 20.0 * ph
        parts.append(f'<line x1="{x0}" y1="{gy:.1f}" x2="{x0+pw}" y2="{gy:.1f}" stroke="#E2E8F0" stroke-width="0.9" stroke-dasharray="3,2"/>')
        parts.append(f'<text x="{x0-8}" y="{gy+3:.1f}" text-anchor="end" font-family="{MONO}" font-size="8" fill="{C_MUTED}">{mv}</text>')

    parts.append(f'<text x="{x0+pw/2:.1f}" y="{H-8}" text-anchor="middle" font-family="{FONT}" font-size="8.5" font-weight="700" fill="{C_SLATE}">规模化商业落地主拐点（Commercial Inflection Window）</text>')
    parts.append(f'<text x="19" y="{y0+ph/2:.1f}" text-anchor="middle" transform="rotate(-90 19 {y0+ph/2:.1f})" font-family="{FONT}" font-size="8.5" font-weight="700" fill="{C_SLATE}">技术壁垒与毛利率护城河</text>')

    # Bubbles carefully placed without label collisions
    items = [
        # (yr, moat, r, col, title, sub, lx_off, ly_off, anc)
        (2027.0, 91.5, 22, C_KR,     "④ 矿山石化防爆巡检", "($85B | Ex/无GPS)", 0, -34, "middle"),
        (2027.2, 84.0, 31, C_US,     "① 汽车总装与分拣", "($165B | ROI 18-24月)", -36, 2, "end"),
        (2028.1, 88.5, 28, C_CN,     "② 3C柔性精密装配", "($135B | 视触觉力控)", 0, 40, "middle"),
        (2028.8, 95.0, 23, C_NAVY,   "③ 半导体先进封装AMHS", "($95B | CoWoS洁净CMM)", 28, -4, "start"),
        (2030.2, 96.2, 19, C_PURPLE, "⑤ 核电退役与高温消防", "($62B | 不可替代刚需)", 24, -6, "start"),
        (2031.0, 93.2, 18, C_CYAN,   "⑥ 深海ROV与海工运维", "($58B | 拒止自主作业)", 0, 31, "middle"),
    ]
    for yr, mv, rad, col, title, sub, ox, oy, anc in items:
        bx = x0 + (yr - 2026) / 6.0 * pw
        by = y0 + ph - (mv - 80) / 20.0 * ph
        parts.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{rad}" fill="{col}" fill-opacity="0.17" stroke="{col}" stroke-width="2"/>')
        parts.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="3.4" fill="{col}"/>')
        lx, ly = bx + ox, by + oy
        parts.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anc}" font-family="{FONT}" font-size="8.7" font-weight="700" fill="{col}">{title}</text>')
        parts.append(f'<text x="{lx:.1f}" y="{ly+11:.1f}" text-anchor="{anc}" font-family="{FONT}" font-size="7.4" fill="{C_SLATE}">{sub}</text>')

    parts.append('</svg>')
    return "\n".join(parts)


def svg_extreme_env_specs() -> str:
    """Chart 3: Special-Purpose Extreme Environment Robotics Constraints & Tech Stack."""
    W, H = 740, 224
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="20" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">特种极端环境物理AI硬核工程约束矩阵（防护等级 × 通信拒止 × 传感载荷）</text>')

    envs = [
        ("防爆油气/化工", C_KR,   "ATEX Zone 1 / IP67",  "离线SLAM + 防爆腔体", "声学+红外测温+气体嗅探", 92, 85, "ANYmal X / 24/7 Shift"),
        ("矿山井下/隧道", C_CN,   "IP67 / 粉尘防震",     "无GPS紧耦合LIO-SLAM", "3D LiDAR+毫米波穿尘",   95, 90, "云深处 X30 / 山猫M20S"),
        ("核电强辐射区",  C_PURPLE,"耐Gy级辐射屏蔽",    "全本地抗单粒子计算",  "耐辐射双目+伽马成像",   98, 96, "福岛废料分拣/无损检测"),
        ("高温消防应急",  C_US,   "IP68 / 耐>100°C瞬温","抗断网Mesh自组网",   "长波红外穿烟+生命探测", 88, 92, "重型履带+四足侦察协同"),
        ("深海ROV/海工", C_CYAN, "3000m+深海耐压",     "水声微带宽完全自治",  "多波束声呐+抗浑浊光视觉",96, 98, "海缆运维/水雷排查/采矿"),
    ]

    headers = [("特种场景", 16), ("物理防护硬门槛", 122), ("通信拒止离线自治", 252), ("多模态传感融合", 390), ("自主度/毛利指数", 528), ("代表标杆", 636)]
    for htxt, hx in headers:
        parts.append(f'<text x="{hx}" y="39" font-family="{FONT}" font-size="8.2" font-weight="700" fill="{C_MUTED}">{htxt}</text>')
    parts.append(f'<line x1="16" y1="45" x2="{W-16}" y2="45" stroke="#CBD5E1" stroke-width="1"/>')

    y = 54
    for name, col, prot, offl, sens, aut, marg, bench in envs:
        parts.append(f'<rect x="16" y="{y}" width="708" height="28" rx="3.5" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="0.8"/>')
        parts.append(f'<rect x="16" y="{y}" width="4" height="28" rx="1" fill="{col}"/>')
        parts.append(f'<text x="26" y="{y+17.5}" font-family="{FONT}" font-size="8.6" font-weight="700" fill="{C_SLATE}">{name}</text>')
        parts.append(f'<text x="122" y="{y+17.5}" font-family="{MONO}" font-size="7.7" font-weight="700" fill="{col}">{prot}</text>')
        parts.append(f'<text x="252" y="{y+17.5}" font-family="{FONT}" font-size="7.9" fill="{C_SLATE}">{offl}</text>')
        parts.append(f'<text x="390" y="{y+17.5}" font-family="{FONT}" font-size="7.9" fill="{C_SLATE}">{sens}</text>')

        # dual tiny bars for autonomy & margin
        parts.append(f'<rect x="528" y="{y+7}" width="88" height="5.5" rx="1.5" fill="#E2E8F0"/>')
        parts.append(f'<rect x="528" y="{y+7}" width="{aut*0.88:.1f}" height="5.5" rx="1.5" fill="{col}"/>')
        parts.append(f'<rect x="528" y="{y+16}" width="88" height="5.5" rx="1.5" fill="#E2E8F0"/>')
        parts.append(f'<rect x="528" y="{y+16}" width="{marg*0.88:.1f}" height="5.5" rx="1.5" fill="{C_NAVY}"/>')

        parts.append(f'<text x="628" y="{y+17.5}" font-family="{FONT}" font-size="7.7" font-weight="600" fill="{C_SLATE}">{bench}</text>')
        y += 32

    parts.append(f'<text x="16" y="{H-6}" font-family="{FONT}" font-size="7.4" fill="{C_MUTED}">注：双色进度条上条为“端侧离线自治要求”，下条为“高危不可替代毛利护城河”；特种场景因无通用人形内卷，单机毛利普遍高于通用商业本体。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_vam_pipeline() -> str:
    """Chart 4: Paradigm Shift from Modular PLC -> Open-Loop VLA -> 2026 World Action Model (WAM)."""
    W, H = 740, 232
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{C_NAVY}">工业控制大脑三代演进：传统刚性PLC → 开环VLA → 2026世界动作模型 (WAM) 架构对比</text>')

    stages = [
        ("1.0 刚性模块化流水线 (2015–2023)", "#64748B", 16, [
            ("核心机制", "硬编码示教 + 二值视觉检测"),
            ("泛化能力", "极差：来料偏移2mm即停机报警"),
            ("换线周期", "数周人工重新标定与治具改造"),
            ("力触闭环", "仅单轴阈值触发，无柔性接触感知"),
        ], "适用：大批量单一SKU刚性件"),
        ("2.0 早期端到端VLA (2024–2025)", C_US, 260, [
            ("核心机制", "VLM直接输出离散/扩散动作Token"),
            ("泛化能力", "中等：依赖大量遥操作真机数据"),
            ("换线周期", "几天微调，但对长程物理因果盲视"),
            ("力触闭环", "以RGB视觉为主，易捏碎/插歪柔性件"),
        ], "代表：RT-2 / OpenVLA / 初代ACT"),
        ("3.0 世界动作模型 WAM (2026+)", C_CN, 504, [
            ("核心机制", "未来物理视频预测 + 连续流匹配动作"),
            ("泛化能力", "极强：融合人手第一视角预训练与仿真"),
            ("换线周期", "小时级语言/示例迁移 (Zero/Few-shot)"),
            ("力触闭环", "视触觉+6维力融合入1kHz高频底层环"),
        ], "代表：GR00T 2 / π0.7 / Helix 02"),
    ]

    for title, col, sx, rows, foot in stages:
        parts.append(f'<rect x="{sx}" y="34" width="220" height="170" rx="5" fill="#F8FAFC" stroke="{col}" stroke-width="1.4"/>')
        parts.append(f'<rect x="{sx}" y="34" width="220" height="24" rx="4" fill="{col}"/>')
        parts.append(f'<text x="{sx+110}" y="50" text-anchor="middle" font-family="{FONT}" font-size="8.8" font-weight="700" fill="#FFFFFF">{title}</text>')
        ry = 74
        for k, v in rows:
            parts.append(f'<text x="{sx+10}" y="{ry}" font-family="{FONT}" font-size="7.8" font-weight="700" fill="{C_NAVY}">{k}：</text>')
            parts.append(f'<text x="{sx+10}" y="{ry+12}" font-family="{FONT}" font-size="7.6" fill="{C_SLATE}">{v}</text>')
            ry += 29
        parts.append(f'<rect x="{sx+8}" y="179" width="204" height="18" rx="3" fill="#FFFFFF" stroke="{col}" stroke-width="0.8"/>')
        parts.append(f'<text x="{sx+110}" y="191.5" text-anchor="middle" font-family="{FONT}" font-size="7.6" font-weight="700" fill="{col}">{foot}</text>')

    parts.append(f'<text x="16" y="{H-7}" font-family="{FONT}" font-size="7.5" fill="{C_MUTED}">关键跃迁：WAM把“物理规律预测（Cosmos/Genie）”与“连续动作生成（Flow Matching）”统一，并跑在2,070 FP4 TFLOPS的Jetson Thor端侧芯片上。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_bom_and_tactile() -> str:
    """Chart 5: Industrial Humanoid BOM Cost Weights + Tactile/Force Sensing Tech Comparison."""
    W, H = 740, 224
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')

    # Left panel: BOM cost bars
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.4" font-weight="700" fill="{C_NAVY}">A. 工业级人形/双臂本体BOM核心成本构成 (%)</text>')
    boms = [
        ("高爆发关节与丝杠", 33, C_US, "行星滚柱丝杠+无框力矩电机"),
        ("多指触觉灵巧手",   25, C_CN, "占整机20-30%，精密操作咽喉"),
        ("结构/能源/散热",   15, "#475569", "轻量化镁铝合金+防爆散热"),
        ("端侧AI算力芯片",   14, C_NAVY, "Jetson Thor / Orin NX 双冗余"),
        ("多模态感知套件",   13, C_KR, "六维腕力+视触觉+3D LiDAR"),
    ]
    by = 40
    for lbl, pct, col, note in boms:
        parts.append(f'<text x="16" y="{by+10}" font-family="{FONT}" font-size="8.4" font-weight="700" fill="{C_SLATE}">{lbl}</text>')
        parts.append(f'<text x="16" y="{by+22}" font-family="{FONT}" font-size="7.2" fill="{C_MUTED}">{note}</text>')
        bx = 160
        bw = pct * 4.1
        parts.append(f'<rect x="{bx}" y="{by+2}" width="145" height="12" rx="2" fill="#F1F5F9"/>')
        parts.append(f'<rect x="{bx}" y="{by+2}" width="{bw:.1f}" height="12" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{bx+bw+5:.1f}" y="{by+11.5}" font-family="{MONO}" font-size="8.2" font-weight="700" fill="{col}">{pct}%</text>')
        by += 33

    parts.append(f'<line x1="348" y1="14" x2="348" y2="{H-20}" stroke="#E2E8F0" stroke-width="1"/>')

    # Right panel: Sim2Real Data Flywheel + Tactile comparison
    parts.append(f'<text x="364" y="21" font-family="{FONT}" font-size="10.4" font-weight="700" fill="{C_NAVY}">B. 工业灵巧手“视觉-触觉-力控”传感与Sim2Real矩阵</text>')
    tactiles = [
        ("视触觉 (GelSight/DIGIT)", "微米级纹理+三维滑移", "软体硅胶易磨损/标定难", "3C排线/精密插拔", C_CN),
        ("六维力矩 (腕/指关节)",    "亚牛顿级碰撞与插装力", "高过载与温漂需补偿",     "汽车轴孔装配/打磨", C_US),
        ("磁电/压阻电子皮肤",       "大面积包覆+高抗冲击",   "空间分辨率低于视触觉",   "人形全身防撞与搬运", C_KR),
        ("Sim2Real 合成触觉",       "Isaac Lab百万级无损生成","接触摩擦与形变物理对齐", "端到端VLA预训练底座", C_NAVY),
    ]
    ty = 40
    for tname, adv, lim, app, col in tactiles:
        parts.append(f'<rect x="364" y="{ty}" width="360" height="35" rx="4" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="0.9"/>')
        parts.append(f'<rect x="364" y="{ty}" width="4" height="35" rx="1" fill="{col}"/>')
        parts.append(f'<text x="374" y="{ty+13}" font-family="{FONT}" font-size="8.4" font-weight="700" fill="{col}">{tname}</text>')
        parts.append(f'<text x="530" y="{ty+13}" font-family="{FONT}" font-size="7.6" font-weight="700" fill="{C_NAVY}">场景：{app}</text>')
        parts.append(f'<text x="374" y="{ty+27}" font-family="{FONT}" font-size="7.4" fill="{C_SLATE}">优势：{adv} ｜ 瓶颈：{lim}</text>')
        ty += 41

    parts.append(f'<text x="16" y="{H-6}" font-family="{FONT}" font-size="7.4" fill="{C_MUTED}">来源：TrendForce (2026) 人形BOM研究、NVIDIA Isaac Lab &amp; GR00T 2 (MANUS/DexUMI人类示教迁移) 产业测算。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_roi_economics() -> str:
    """Chart 6: Industrial Physical AI Hourly TCO vs Human Labor & Special Downtime Avoidance."""
    W, H = 740, 226
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">工业物理AI“算得清账”的商业临界点：等效小时成本与回本周期对比 (2026)</text>')

    # Left: Hourly Cost Comparison ($/hr)
    parts.append(f'<text x="16" y="40" font-family="{FONT}" font-size="9.2" font-weight="700" fill="{C_SLATE}">A. 汽车/制造业等效小时综合用工成本 ($/hr)</text>')
    bars = [
        ("北美汽车产线人工(含社保/加班)", 42.0, "#64748B"),
        ("欧洲高端制造产线人工",          38.0, "#94A3B8"),
        ("早期试产工业人形 (1班制估算)",  31.0, C_US),
        ("规模化工业人形目标 (2班制/RaaS)",25.0, C_CN),
        ("中国华南3C产线人工(含管理)",    11.5, "#64748B"),
        ("中国高性价比双臂/轮式具身单元",  8.5, C_KR),
    ]
    by = 54
    for lbl, val, col in bars:
        parts.append(f'<text x="16" y="{by+10}" font-family="{FONT}" font-size="8" font-weight="600" fill="{C_SLATE}">{lbl}</text>')
        bw = val * 3.3
        parts.append(f'<rect x="206" y="{by+1}" width="{bw:.1f}" height="12" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{206+bw+5:.1f}" y="{by+10.5}" font-family="{MONO}" font-size="8" font-weight="700" fill="{col}">${val:.1f}/h</text>')
        by += 25

    parts.append(f'<line x1="406" y1="30" x2="406" y2="{H-20}" stroke="#E2E8F0" stroke-width="1"/>')

    # Right: Special-Purpose & High-Value Value Levers
    parts.append(f'<text x="420" y="40" font-family="{FONT}" font-size="9.2" font-weight="700" fill="{C_SLATE}">B. 四大非人头替代型“暴利价值杠杆”</text>')
    levers = [
        ("1. 避免产线/炼厂非计划停机", "石化/晶圆厂停机损失达$5万-$30万/小时；防爆四足24/7预警直接创造数百万美元ROI。", C_KR),
        ("2. 良率与工艺一致性溢价",   "3C/先进封装微牛顿级力控减少碎片与虚焊，良率每提升0.5%即可覆盖整套机器人CAPEX。", C_US),
        ("3. 极端高危岗刚性替代",     "核电辐射、深海排爆、地下矿山面临法规禁入与招工归零，属于无天花板刚需定价。", C_PURPLE),
        ("4. RaaS (机器人即服务) 转型","ANYbotics Shift等模式将$10万+重资产转为按月订阅巡检数据流，毛利率推升至55%+。", C_CN),
    ]
    ly = 54
    for ttl, desc, col in levers:
        parts.append(f'<rect x="420" y="{ly}" width="304" height="35" rx="4" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="0.9"/>')
        parts.append(f'<rect x="420" y="{ly}" width="4" height="35" rx="1" fill="{col}"/>')
        parts.append(f'<text x="430" y="{ly+13}" font-family="{FONT}" font-size="8.2" font-weight="700" fill="{col}">{ttl}</text>')
        parts.append(f'<text x="430" y="{ly+26}" font-family="{FONT}" font-size="7.3" fill="{C_SLATE}">{desc}</text>')
        ly += 39

    parts.append(f'<text x="16" y="{H-6}" font-family="{FONT}" font-size="7.4" fill="{C_MUTED}">结论：在华南3C用“昂贵双足人形”硬算替人账很难回本，但用“轮臂复合/洁净CMM/防爆四足”切入停机避免、良率与高危岗则ROI极陡峭。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_ecosystem_comp() -> str:
    """Chart 7: Global/Shenzhen Players Map & Track-B Specialized Compensation Comparison."""
    W, H = 740, 236
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')

    # Left: 3-Pole Ecosystem Clusters
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.4" font-weight="700" fill="{C_NAVY}">A. 工业与特种物理AI三极核心玩家阵营</text>')
    poles = [
        ("美国/欧洲：WAM大脑与特种标杆", C_US, 34, "NVIDIA (Cosmos/GR00T 2/Thor) · Figure AI (Helix 02)", "Physical Intelligence (π0.7) · Boston Dynamics · ANYbotics"),
        ("中国(含深圳南山)：量产与闭环霸主", C_CN, 94, "逐际动力LimX(2亿B轮+2亿Pre-IPO) · 优必选 · 众擎T800", "越疆Dobot · 宇树Unitree · 智元 · 银河通用 · 云深处(特种)"),
        ("韩国：财阀重工与半导体内生闭环", C_KR, 154, "现代汽车+波士顿动力(电动Atlas进HMGMA) · 三星+Rainbow", "SK海力士/三星晶圆厂AMHS + K-Moonshot 3万台计划"),
    ]
    for ttl, col, py, l1, l2 in poles:
        parts.append(f'<rect x="16" y="{py}" width="352" height="52" rx="4" fill="#F8FAFC" stroke="{col}" stroke-width="1.2"/>')
        parts.append(f'<rect x="16" y="{py}" width="5" height="52" rx="1.5" fill="{col}"/>')
        parts.append(f'<text x="27" y="{py+15}" font-family="{FONT}" font-size="8.7" font-weight="700" fill="{col}">{ttl}</text>')
        parts.append(f'<text x="27" y="{py+30}" font-family="{FONT}" font-size="7.7" font-weight="600" fill="{C_SLATE}">{l1}</text>')
        parts.append(f'<text x="27" y="{py+44}" font-family="{FONT}" font-size="7.7" fill="{C_MUTED}">{l2}</text>')

    parts.append(f'<line x1="382" y1="14" x2="382" y2="{H-20}" stroke="#E2E8F0" stroke-width="1"/>')

    # Right: Specialized Track B Compensation (USD $10K)
    parts.append(f'<text x="396" y="21" font-family="{FONT}" font-size="10.4" font-weight="700" fill="{C_NAVY}">B. 物理AI闭环三大核心岗年总包中位数 (万美元)</text>')
    leg = [("美国 US", C_US, 396), ("中国 CN", C_CN, 466), ("韩国 KR", C_KR, 536)]
    for lbl, col, lx in leg:
        parts.append(f'<rect x="{lx}" y="30" width="8" height="8" rx="1.5" fill="{col}"/>')
        parts.append(f'<text x="{lx+11}" y="37.5" font-family="{FONT}" font-size="8" font-weight="700" fill="{C_SLATE}">{lbl}</text>')

    # Grouped vertical bars for Entry / Senior / Staff across Physical AI closed-loop tracks
    comp_groups = [
        ("应届 (WAM/RL/控制)", 17.5, 6.2, 6.0),
        ("骨干 (Sim2Real/VLA)", 29.0, 11.8, 9.5),
        ("资深 (闭环主架构师)", 50.0, 24.5, 17.0),
    ]
    gx0, base_y, ph = 414, 194, 134
    max_v = 56.0
    for gv in [0, 15, 30, 45]:
        gy = base_y - (gv / max_v) * ph
        parts.append(f'<line x1="{gx0}" y1="{gy:.1f}" x2="{W-18}" y2="{gy:.1f}" stroke="#E2E8F0" stroke-width="0.8" stroke-dasharray="3,2"/>')
        parts.append(f'<text x="{gx0-4}" y="{gy+3:.1f}" text-anchor="end" font-family="{MONO}" font-size="7.5" fill="{C_MUTED}">${gv}万</text>')

    gw = 102
    for gi, (gname, vus, vcn, vkr) in enumerate(comp_groups):
        gx = gx0 + 12 + gi * gw
        bw = 21
        for bi, (val, col) in enumerate([(vus, C_US), (vcn, C_CN), (vkr, C_KR)]):
            bx = gx + bi * 25
            bh = (val / max_v) * ph
            by = base_y - bh
            parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw}" height="{bh:.1f}" rx="2" fill="{col}"/>')
            parts.append(f'<text x="{bx+bw/2:.1f}" y="{by-3:.1f}" text-anchor="middle" font-family="{MONO}" font-size="7.4" font-weight="700" fill="{col}">${val:.1f}</text>')
        parts.append(f'<text x="{gx+35:.1f}" y="{base_y+12}" text-anchor="middle" font-family="{FONT}" font-size="7.6" font-weight="600" fill="{C_SLATE}">{gname}</text>')

    parts.append(f'<line x1="{gx0}" y1="{base_y}" x2="{W-18}" y2="{base_y}" stroke="#64748B" stroke-width="1"/>')
    parts.append(f'<text x="16" y="{H-6}" font-family="{FONT}" font-size="7.4" fill="{C_MUTED}">注：2026年“控制+C+++RL/VLA”跨界全栈人才在中国稀缺度极高，比单一机械或纯算法岗溢价25%–45%（深圳年产值超2400亿集群强劲拉动）。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_lab_heatmap() -> str:
    """Chart 8: Global Top 10 Industrial & Special Physical AI Labs Heatmap."""
    W, H = 740, 248
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="20" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{C_NAVY}">全球工业与特种物理AI十大顶尖实验室/院校五维实力评估矩阵 (1-10分)</text>')

    cols = ["足式与特种运控", "灵巧手与触觉", "WAM/VLA大脑", "Sim2Real仿真", "产业转化/资助"]
    labs = [
        ("US", "CMU RI 机器人研究所",        [9.6, 9.8, 9.7, 9.8, 9.4]),
        ("US", "Stanford SAIL 具身实验室",   [8.9, 9.9, 9.9, 9.5, 9.6]),
        ("US", "MIT CSAIL 欠驱动与控制",     [9.9, 9.5, 9.4, 9.6, 9.4]),
        ("US", "UC Berkeley BAIR 操作学习",  [9.0, 9.7, 9.9, 9.5, 9.5]),
        ("CH", "ETH Zürich RSL (ANYmal摇篮)",[10.0, 8.8, 8.7, 9.7, 9.8]),
        ("US", "UCSD Contextual Robotics",   [9.2, 9.4, 9.3, 9.6, 9.0]),
        ("US", "Georgia Tech IRIM 控制系",   [9.4, 9.0, 8.8, 9.1, 9.2]),
        ("KR", "KAIST HUBO & KIST联合",      [9.6, 9.1, 8.9, 9.2, 9.8]),
        ("KR", "SNU 首尔大机器人与触觉",     [9.1, 9.3, 8.8, 8.9, 9.4]),
        ("CN", "南科大 AIM (ACT/全驱控制)",  [9.0, 8.9, 8.7, 9.0, 9.7]),
    ]

    def cell_color(v):
        if v >= 9.7: return "#0B132B", "#FFFFFF"
        if v >= 9.3: return "#1D4ED8", "#FFFFFF"
        if v >= 8.9: return "#3B82F6", "#FFFFFF"
        return "#93C5FD", "#0F172A"

    x0, cw, y0, rh = 216, 101, 39, 18.6
    for j, c in enumerate(cols):
        cx = x0 + j * cw + cw / 2
        parts.append(f'<text x="{cx:.1f}" y="34" text-anchor="middle" font-family="{FONT}" font-size="8.4" font-weight="700" fill="{C_SLATE}">{c}</text>')

    for i, (reg, name, scores) in enumerate(labs):
        y = y0 + i * rh
        bcol = C_US if reg == "US" else (C_KR if reg == "KR" else (C_CN if reg == "CN" else "#6D28D9"))
        parts.append(f'<rect x="16" y="{y+1.8}" width="24" height="14" rx="2.5" fill="{bcol}"/>')
        parts.append(f'<text x="28" y="{y+11.5}" text-anchor="middle" font-family="{MONO}" font-size="7.5" font-weight="700" fill="#FFFFFF">{reg}</text>')
        parts.append(f'<text x="46" y="{y+12}" font-family="{FONT}" font-size="8.6" font-weight="600" fill="{C_SLATE}">{name}</text>')
        for j, sc in enumerate(scores):
            bg, fg = cell_color(sc)
            rx = x0 + j * cw + 3
            parts.append(f'<rect x="{rx}" y="{y+1}" width="{cw-6}" height="{rh-3.4}" rx="2.5" fill="{bg}"/>')
            parts.append(f'<text x="{rx+(cw-6)/2:.1f}" y="{y+12}" text-anchor="middle" font-family="{MONO}" font-size="8.5" font-weight="700" fill="{fg}">{sc:.1f}</text>')

    parts.append(f'<text x="16" y="{H-6}" font-family="{FONT}" font-size="7.4" fill="{C_MUTED}">亮点：ETH Zürich RSL是全球四足与防爆特种机器人的第一圣殿；南科大AIM依托深圳15km具身硅谷，产业直通度居国内极高梯队。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_physical_ai_gantt() -> str:
    """Chart 9: 24-30 Month Industrial & Special Physical AI Combat Gantt for SUSTech AIM."""
    W, H = 740, 224
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">南科大自动化(AIM)冲刺“工业与特种物理AI全栈工程师”24–30个月作战甘特图</text>')

    phases = ["大二下 (打底进组)", "大二暑 (仿真突围)", "大三上 (真机闭环)", "大三下/暑 (顶会/实习)", "大四 (收割与深造)"]
    x0 = 132
    pw = (W - x0 - 16) / len(phases)

    for i, ph in enumerate(phases):
        px = x0 + i * pw
        bg = "#0B132B" if i % 2 == 0 else "#1E293B"
        parts.append(f'<rect x="{px:.1f}" y="31" width="{pw-2:.1f}" height="21" rx="2" fill="{bg}"/>')
        parts.append(f'<text x="{px+pw/2:.1f}" y="44.5" text-anchor="middle" font-family="{FONT}" font-size="8.1" font-weight="700" fill="#FFFFFF">{ph}</text>')
        parts.append(f'<line x1="{px:.1f}" y1="52" x2="{px:.1f}" y2="{H-22}" stroke="#E2E8F0" stroke-width="1"/>')

    tracks = [
        ("控制与机电底座", C_NAVY, [
            (0.0, 1.2, "ROS2+C+++现代控制/MPC"),
            (1.2, 2.5, "刚体动力学/URDF/EtherCAT"),
            (2.5, 4.0, "6维力阻抗控制+防爆/安全规范"),
            (4.0, 5.0, "全栈系统主程能力定型"),
        ]),
        ("Sim2Real与RL", C_US, [
            (0.2, 1.3, "MuJoCo/LeRobot机械臂复现"),
            (1.3, 2.7, "IsaacLab+PPO训练四足/人形"),
            (2.7, 4.1, "接触力学域随机化Sim2Real"),
            (4.1, 5.0, "开源高星仿真环境贡献"),
        ]),
        ("WAM/VLA与触觉", C_CN, [
            (0.8, 1.9, "Diffusion/ACT手撕"),
            (1.9, 3.1, "π0/GR00T微调+触觉"),
            (3.1, 4.1, "Thor端侧TensorRT量化"),
            (4.1, 5.0, "真机闭环Demo库"),
        ]),
        ("科研与湾区实战", C_KR, [
            (0.0, 1.1, "进AIM/ACT/CSE实验室"),
            (1.2, 2.8, "校内真机平台跑通闭环"),
            (2.8, 4.0, "逐际/众擎/越疆/ETH/CMU实习"),
            (4.0, 5.0, "ICRA/CoRL/RSS一作+Offer"),
        ]),
    ]

    y = 62
    for tname, col, bars in tracks:
        parts.append(f'<rect x="14" y="{y}" width="112" height="27" rx="3" fill="#F8FAFC" stroke="{col}" stroke-width="1"/>')
        parts.append(f'<rect x="14" y="{y}" width="4" height="27" rx="1" fill="{col}"/>')
        parts.append(f'<text x="24" y="{y+17}" font-family="{FONT}" font-size="8.4" font-weight="700" fill="{C_SLATE}">{tname}</text>')
        for s, e, txt in bars:
            bx = x0 + s * pw + 2
            bw = (e - s) * pw - 5
            parts.append(f'<rect x="{bx:.1f}" y="{y+2}" width="{bw:.1f}" height="23" rx="3" fill="{col}" fill-opacity="0.92"/>')
            parts.append(f'<text x="{bx+bw/2:.1f}" y="{y+16.5}" text-anchor="middle" font-family="{FONT}" font-size="7.1" font-weight="600" fill="#FFFFFF">{txt}</text>')
        y += 34

    parts.append(f'<text x="16" y="{H-7}" font-family="{FONT}" font-size="7.4" fill="{C_MUTED}">核心原则：大二攻克“动力学+Isaac Lab”，大三在真机上用触觉/力控解决1个实际装配或复杂地形问题，即具备降维打击竞争力。</text>')
    parts.append('</svg>')
    return "\n".join(parts)
