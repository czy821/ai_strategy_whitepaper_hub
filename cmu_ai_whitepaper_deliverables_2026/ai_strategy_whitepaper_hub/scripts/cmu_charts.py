# -*- coding: utf-8 -*-
"""
Vector SVG chart generators for the CMU Graduate Programs & AI Frontier Industry Whitepaper (2026).
Palette: Obsidian Titanium (#0B132B), CMU Crimson (#B91C1C), Cobalt Steel (#1D4ED8),
Forge Amber (#D95D24), Emerald Teal (#0F766E), Slate Neutrals.
"""
import math

FONT = "'Noto Sans CJK SC', 'Noto Sans', sans-serif"
MONO = "'Noto Sans Mono CJK SC', monospace"

C_NAVY = "#0B132B"
C_SLATE = "#1E293B"
C_MUTED = "#64748B"
C_GRID = "#CBD5E1"
C_LIGHT = "#F1F5F9"
C_US = "#1D4ED8"       # Track A: AI Systems & Memory
C_CN = "#D95D24"       # Track B: Physical AI & Robotics
C_KR = "#0F766E"       # Track C: Frontier LLM & Agents
C_CMU = "#B91C1C"      # CMU Tartan Crimson
C_PURPLE = "#6D28D9"   # Blue Ocean / Cross-disciplinary


def svg_cmu_benchmark_and_org() -> str:
    """Chart 1: CMU vs Global Peers 5D Capability Comparison + CMU AI Ecosystem Org Map."""
    W, H = 740, 248
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')

    # LEFT PANEL: 5-Dimension Peer Benchmark (CMU vs Stanford / MIT / UCB / KAIST)
    parts.append(f'<text x="16" y="22" font-family="{FONT}" font-size="10.4" font-weight="700" fill="{C_NAVY}">A. CMU vs 全球四大标杆名校五维量化对标 (引自原白皮书基准)</text>')

    dims = ["物理AI与机器人", "大模型与Agent", "AI系统与内存", "产业直通度", "硕博资助友好"]
    cmu_v = [10.0, 9.7, 9.4, 9.5, 7.0]
    peers = [
        ("CMU", cmu_v, C_CMU),
        ("Stanford", [9.8, 10.0, 9.8, 10.0, 6.8], C_US),
        ("MIT", [9.9, 9.5, 9.7, 9.6, 8.5], "#475569"),
        ("KAIST", [9.3, 8.6, 9.8, 9.6, 9.8], C_KR),
    ]

    # Legend
    lx = 16
    for name, _, col in peers:
        parts.append(f'<rect x="{lx}" y="30" width="9" height="9" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{lx+13}" y="38" font-family="{FONT}" font-size="8.4" font-weight="700" fill="{C_SLATE}">{name}</text>')
        lx += 78 if name != "Stanford" else 88

    # Grouped horizontal bars
    y0 = 56
    bar_x = 114
    max_w = 210
    for i, d in enumerate(dims):
        gy = y0 + i * 36
        parts.append(f'<text x="16" y="{gy+14}" font-family="{FONT}" font-size="8.8" font-weight="700" fill="{C_SLATE}">{d}</text>')
        # background track
        parts.append(f'<rect x="{bar_x}" y="{gy}" width="{max_w}" height="28" rx="3" fill="#F8FAFC"/>')
        for j, (name, vals, col) in enumerate(peers):
            val = vals[i]
            bw = (val / 10.0) * (max_w - 28)
            by = gy + 2 + j * 6.5
            h_bar = 5.2 if j == 0 else 4.5
            op = "1.0" if j == 0 else "0.72"
            parts.append(f'<rect x="{bar_x+2}" y="{by:.1f}" width="{bw:.1f}" height="{h_bar}" rx="1.5" fill="{col}" fill-opacity="{op}"/>')
            if j == 0:
                parts.append(f'<text x="{bar_x + bw + 6:.1f}" y="{by + 4.8:.1f}" font-family="{MONO}" font-size="7.6" font-weight="800" fill="{C_CMU}">{val:.1f}</text>')

    parts.append(f'<text x="16" y="240" font-family="{FONT}" font-size="7.4" fill="{C_MUTED}">注：CMU在物理AI/机器人以10.0满分居全球第一，在AI系统与大模型均居第一梯队。</text>')

    # Divider
    parts.append(f'<line x1="348" y1="14" x2="348" y2="236" stroke="#E2E8F0" stroke-width="1"/>')

    # RIGHT PANEL: CMU AI & Robotics Institutional Topology
    rx = 364
    parts.append(f'<text x="{rx}" y="22" font-family="{FONT}" font-size="10.4" font-weight="700" fill="{C_NAVY}">B. CMU AI与机器人双引擎学院架构图 (2026版)</text>')

    # Top hub
    parts.append(f'<rect x="{rx+75}" y="32" width="210" height="24" rx="4" fill="{C_NAVY}"/>')
    parts.append(f'<text x="{rx+180}" y="48" text-anchor="middle" font-family="{FONT}" font-size="8.8" font-weight="700" fill="#FFFFFF">卡内基梅隆大学 CMU (匹兹堡主校区)</text>')

    # Connector lines
    parts.append(f'<line x1="{rx+180}" y1="56" x2="{rx+180}" y2="68" stroke="{C_NAVY}" stroke-width="1.2"/>')
    parts.append(f'<line x1="{rx+90}" y1="68" x2="{rx+270}" y2="68" stroke="{C_NAVY}" stroke-width="1.2"/>')
    parts.append(f'<line x1="{rx+90}" y1="68" x2="{rx+90}" y2="78" stroke="{C_CMU}" stroke-width="1.2"/>')
    parts.append(f'<line x1="{rx+270}" y1="68" x2="{rx+270}" y2="78" stroke="{C_US}" stroke-width="1.2"/>')

    # Left College: Griffin SCS
    parts.append(f'<rect x="{rx}" y="78" width="180" height="114" rx="4" fill="#FEF2F2" stroke="{C_CMU}" stroke-width="1.2"/>')
    parts.append(f'<rect x="{rx}" y="78" width="180" height="20" rx="4" fill="{C_CMU}"/>')
    parts.append(f'<text x="{rx+90}" y="91.5" text-anchor="middle" font-family="{FONT}" font-size="8.2" font-weight="700" fill="#FFFFFF">Griffin 计算机科学学院 (SCS · 7系)</text>')
    scs_items = [
        ("RI 机器人研究所", "MSR/MRSD/MSCV/PhD", C_CN),
        ("LTI 语言技术所", "MLT/MIIS/MSAII/MCDS", C_KR),
        ("MLD 机器学习系", "MSML / PhD ML", C_KR),
        ("CSD 计算机系", "MSCS / PhD CS", C_US),
        ("CBD / S3D / HCII", "MSAS(AI4S) / 软件系统", C_PURPLE),
    ]
    for idx, (dept, progs, col) in enumerate(scs_items):
        iy = 109 + idx * 16.5
        parts.append(f'<circle cx="{rx+10}" cy="{iy-3}" r="2.8" fill="{col}"/>')
        parts.append(f'<text x="{rx+17}" y="{iy}" font-family="{FONT}" font-size="7.6" font-weight="700" fill="{C_SLATE}">{dept}</text>')
        parts.append(f'<text x="{rx+174}" y="{iy}" text-anchor="end" font-family="{MONO}" font-size="6.8" fill="{C_MUTED}">{progs}</text>')

    # Right College: CIT (Engineering)
    parts.append(f'<rect x="{rx+190}" y="78" width="170" height="114" rx="4" fill="#EFF6FF" stroke="{C_US}" stroke-width="1.2"/>')
    parts.append(f'<rect x="{rx+190}" y="78" width="170" height="20" rx="4" fill="{C_US}"/>')
    parts.append(f'<text x="{rx+275}" y="91.5" text-anchor="middle" font-family="{FONT}" font-size="8.2" font-weight="700" fill="#FFFFFF">工学院 (CIT · 硬件与物理底座)</text>')
    cit_items = [
        ("ECE 电子计算机", "MS/PhD · MS AIE-ECE", C_US),
        ("MechE 机械工程", "MS/PhD · MS AIE-ME", C_CN),
        ("INI 信息网络所", "MSIN / MSIS (系统安全)", C_US),
        ("CALCM / PDL", "内存层级/缓存/存储架构", C_US),
        ("Safe AI / Bio", "自动驾驶与控制安全", C_CN),
    ]
    for idx, (dept, progs, col) in enumerate(cit_items):
        iy = 109 + idx * 16.5
        parts.append(f'<circle cx="{rx+200}" cy="{iy-3}" r="2.8" fill="{col}"/>')
        parts.append(f'<text x="{rx+207}" y="{iy}" font-family="{FONT}" font-size="7.6" font-weight="700" fill="{C_SLATE}">{dept}</text>')
        parts.append(f'<text x="{rx+354}" y="{iy}" text-anchor="end" font-family="{MONO}" font-size="6.8" fill="{C_MUTED}">{progs}</text>')

    # Bottom Shared Flagship Hub: 2026 RIC + Mill 19 + NREC
    parts.append(f'<rect x="{rx}" y="200" width="360" height="36" rx="4" fill="{C_NAVY}"/>')
    parts.append(f'<text x="{rx+180}" y="214" text-anchor="middle" font-family="{FONT}" font-size="8.3" font-weight="700" fill="#FDBA74">跨院系超级物理载体：2026全新 RIC (15万ft²) + Mill 19 + NREC</text>')
    parts.append(f'<text x="{rx+180}" y="228" text-anchor="middle" font-family="{FONT}" font-size="7.4" fill="#CBD5E1">SCS(RI) 与 CIT(MechE) 联手入驻Hazelwood Green · 1.5英亩户外测试场 · FieldAI/Skild AI生态</text>')

    parts.append('</svg>')
    return "\n".join(parts)


def svg_program_positioning_map() -> str:
    """Chart 2: 2D Positioning Map of 12 CMU Graduate Programs (Research vs Engineering vs Selectivity)."""
    W, H = 740, 232
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="19" font-family="{FONT}" font-size="10.2" font-weight="700" fill="{C_NAVY}">CMU 12大产业强相关硕博项目战略定位图：学术原研 vs 工程实战 × 录取竞争烈度</text>')

    # Legend cleanly on second row
    legs = [("方向A: AI系统/内存", C_US), ("方向B: 物理AI/机器人", C_CN), ("方向C: 大模型/Agent", C_KR), ("蓝海5: AI4S", C_PURPLE)]
    lx = 16
    for lbl, col in legs:
        parts.append(f'<circle cx="{lx+4}" cy="31" r="3.6" fill="{col}"/>')
        parts.append(f'<text x="{lx+11}" y="34" font-family="{FONT}" font-size="7.6" font-weight="700" fill="{C_SLATE}">{lbl}</text>')
        lx += 116 if "AI4S" not in lbl else 90

    # Plot area
    px, py, pw, ph = 58, 42, 656, 156
    parts.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')

    # Quadrant dividers
    qx = px + pw * 0.5
    qy = py + ph * 0.5
    parts.append(f'<line x1="{qx}" y1="{py}" x2="{qx}" y2="{py+ph}" stroke="#CBD5E1" stroke-width="1" stroke-dasharray="4,3"/>')
    parts.append(f'<line x1="{px}" y1="{qy}" x2="{px+pw}" y2="{qy}" stroke="#CBD5E1" stroke-width="1" stroke-dasharray="4,3"/>')

    # Quadrant subtle labels
    parts.append(f'<text x="{px+8}" y="{py+12}" font-family="{FONT}" font-size="7.2" font-weight="700" fill="#94A3B8">左上象限：极高门槛 · 硬核科研原研 (PhD直博/顶会跳板)</text>')
    parts.append(f'<text x="{px+pw-8}" y="{py+12}" text-anchor="end" font-family="{FONT}" font-size="7.2" font-weight="700" fill="#94A3B8">右上象限：极高门槛 · 顶级系统/大厂收割机</text>')
    parts.append(f'<text x="{px+8}" y="{py+ph-6}" font-family="{FONT}" font-size="7.2" font-weight="700" fill="#94A3B8">左下象限：中高友好 · 细分科研与交叉蓝海</text>')
    parts.append(f'<text x="{px+pw-8}" y="{py+ph-6}" text-anchor="end" font-family="{FONT}" font-size="7.2" font-weight="700" fill="#94A3B8">右下象限：南科大工科高ROI实战主攻区</text>')

    # Axes labels
    parts.append(f'<text x="{px + pw/2}" y="{py+ph+22}" text-anchor="middle" font-family="{FONT}" font-size="8.5" font-weight="700" fill="{C_NAVY}">培养重心光谱：深度学术原研 / 论文导向 (0)  ◀━━━━━━━━━━▶  全栈工程交付 / 产业直通 (100)</text>')
    parts.append(f'<text x="18" y="{py + ph/2}" text-anchor="middle" font-family="{FONT}" font-size="8.5" font-weight="700" fill="{C_NAVY}" transform="rotate(-90 18 {py+ph/2})">录取竞争烈度 (高=极难)</text>')

    # Program bubbles: (name, x_eng 0-100, y_diff 0-100, r, color, dx_lbl, dy_lbl)
    progs = [
        ("SCS PhD (RI/MLD/LTI/CSD)", 11, 80, 11, C_CMU, 14, 3),
        ("MSCS", 56, 86, 10, C_US, 13, 3),
        ("MSML", 38, 76, 10, C_KR, 13, 3),
        ("MLT (LTI研究)", 22, 62, 9, C_KR, 12, 3),
        ("MSR (RI研究)", 28, 46, 10, C_CN, 13, 3),
        ("MCDS (系统Track)", 74, 76, 10, C_US, 13, 3),
        ("MSAII", 82, 62, 9, C_KR, 12, 3),
        ("MIIS", 68, 52, 9, C_KR, 12, 3),
        ("MRSD (具身工程)", 86, 38, 10, C_CN, 13, 3),
        ("MSCV (3D视觉)", 62, 34, 9, C_CN, 12, 3),
        ("ECE MS / AIE-ECE", 76, 20, 10, C_US, 13, 3),
        ("MechE AIE / MSAS", 42, 22, 9, C_PURPLE, 12, 3),
    ]

    for name, x_eng, y_diff, r, col, dxl, dyl in progs:
        cx = px + (x_eng / 100.0) * pw
        cy = py + ph - (y_diff / 100.0) * ph
        parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{col}" fill-opacity="0.22" stroke="{col}" stroke-width="1.8"/>')
        parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3" fill="{col}"/>')
        anchor = "end" if dxl < 0 else "start"
        parts.append(f'<text x="{cx+dxl:.1f}" y="{cy+dyl:.1f}" text-anchor="{anchor}" font-family="{FONT}" font-size="8.0" font-weight="700" fill="{C_SLATE}">{name}</text>')

    parts.append('</svg>')
    return "\n".join(parts)


def svg_ri_four_programs() -> str:
    """Chart 3: CMU Robotics Institute (RI) 4 Flagship Programs Multi-Dimensional Comparison."""
    W, H = 740, 214
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.4" font-weight="700" fill="{C_NAVY}">CMU 机器人研究所 (RI) 四大王牌硕博项目五维能力画像 (满分10分)</text>')

    progs = [
        ("PhD in Robotics (5–6年全奖)", C_CMU, [10.0, 8.2, 9.6, 10.0, 9.2]),
        ("MSR (2年研究型硕士·带论文)", C_CN,  [9.2,  8.0, 8.8, 9.5,  9.5]),
        ("MRSD (2年工程实战+商科Capstone)", C_US,  [6.8, 10.0, 9.5, 6.5,  9.8]),
        ("MSCV (16月3D视觉与世界模型)", C_KR,  [7.6,  8.8, 9.0, 7.2,  8.8]),
    ]
    metrics = ["学术科研深度", "硬件/系统实战", "北美产业ROI", "读博跳板价值", "南科大AIM适配"]

    # Legend
    lx = 16
    for name, col, _ in progs:
        parts.append(f'<rect x="{lx}" y="30" width="9" height="9" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{lx+13}" y="38" font-family="{FONT}" font-size="7.8" font-weight="700" fill="{C_SLATE}">{name}</text>')
        lx += 180

    # Grouped vertical bar chart
    gx0, gy0, gw, gh = 46, 52, 672, 126
    for val in [0, 2, 4, 6, 8, 10]:
        y = gy0 + gh - (val / 10.0) * gh
        parts.append(f'<line x1="{gx0}" y1="{y:.1f}" x2="{gx0+gw}" y2="{y:.1f}" stroke="#E2E8F0" stroke-width="0.9"/>')
        parts.append(f'<text x="{gx0-6}" y="{y+3:.1f}" text-anchor="end" font-family="{MONO}" font-size="7.6" fill="{C_MUTED}">{val}</text>')

    group_w = gw / len(metrics)
    bw = 24
    for m_idx, m_lbl in enumerate(metrics):
        cx = gx0 + m_idx * group_w + group_w / 2
        start_x = cx - (len(progs) * bw + 3 * 4) / 2
        for p_idx, (_, col, vals) in enumerate(progs):
            v = vals[m_idx]
            bh = (v / 10.0) * gh
            bx = start_x + p_idx * (bw + 4)
            by = gy0 + gh - bh
            parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw}" height="{bh:.1f}" rx="2" fill="{col}"/>')
            parts.append(f'<text x="{bx+bw/2:.1f}" y="{by-3:.1f}" text-anchor="middle" font-family="{MONO}" font-size="7.2" font-weight="700" fill="{col}">{v:.1f}</text>')
        parts.append(f'<text x="{cx:.1f}" y="{gy0+gh+16}" text-anchor="middle" font-family="{FONT}" font-size="8.6" font-weight="700" fill="{C_NAVY}">{m_lbl}</text>')

    parts.append(f'<text x="16" y="207" font-family="{FONT}" font-size="7.3" fill="{C_MUTED}">注：2026年2月启用的15万ft² Hazelwood Green RIC中心面向全部RI硕博生及MechE合作课题组开放实机测试。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_selectivity_and_roi() -> str:
    """Chart 4: Dual-Panel (A) CMU Official SCS Master's Selectivity & Offers + (B) 5-Year Net Cash Flow ROI."""
    W, H = 740, 232
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')

    # PANEL A: Selectivity & Offer Volume
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.0" font-weight="700" fill="{C_NAVY}">A. CMU SCS 核心硕士录取率与Offer数 (官方统计)</text>')
    data_a = [
        ("MSCS", 5.2, 107, C_US),
        ("MCDS", 12.5, 140, C_US),
        ("MSML", 14.1, 106, C_KR),
        ("MSAII", 15.2, 59, C_KR),
        ("MIIS", 16.5, 58, C_KR),
        ("MSCV", 19.8, 69, C_CN),
        ("MRSD", 21.0, 72, C_CN),
        ("MSR", 22.0, 91, C_CN),
    ]
    y0 = 36
    for i, (prog, rate, offers, col) in enumerate(data_a):
        y = y0 + i * 22.5
        parts.append(f'<text x="16" y="{y+12}" font-family="{MONO}" font-size="8.2" font-weight="700" fill="{C_SLATE}">{prog}</text>')
        bx = 64
        max_bw = 195
        bw = (rate / 26.0) * max_bw
        parts.append(f'<rect x="{bx}" y="{y+3}" width="{max_bw}" height="12" rx="2" fill="#F1F5F9"/>')
        parts.append(f'<rect x="{bx}" y="{y+3}" width="{bw:.1f}" height="12" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{bx+bw+5:.1f}" y="{y+12}" font-family="{MONO}" font-size="7.6" font-weight="700" fill="{col}">{rate:.1f}%</text>')
        parts.append(f'<text x="336" y="{y+12}" text-anchor="end" font-family="{MONO}" font-size="7.4" fill="{C_MUTED}">{offers} offers</text>')

    parts.append(f'<text x="16" y="224" font-family="{FONT}" font-size="7.2" fill="{C_MUTED}">数据来源：CMU SCS官方硕士对比表(2025秋更新)；GRE Quant 25–75th普遍167–170。</text>')

    # Divider
    parts.append(f'<line x1="350" y1="14" x2="350" y2="222" stroke="#E2E8F0" stroke-width="1"/>')

    # PANEL B: 5-Year Cumulative Net Cash Flow (USD $10k)
    rx = 364
    parts.append(f'<text x="{rx}" y="21" font-family="{FONT}" font-size="10.0" font-weight="700" fill="{C_NAVY}">B. 5年累计净现金流推演 (万美元 · 扣除学费与生活费)</text>')

    # Legend
    b_series = [
        ("自费MS → 美国大厂/Lab", [-8.5, -16.5, -4.5, 11.5, 31.0, 56.0], C_US),
        ("全奖PhD (5年津贴+实习)", [1.8, 4.0, 7.2, 11.0, 15.5, 38.0], C_CMU),
        ("自费MS → 回国头部AI/具身", [-8.5, -16.5, -11.5, -4.5, 4.5, 16.0], C_CN),
    ]
    ly = 34
    for idx, (lbl, _, col) in enumerate(b_series):
        lx_i = rx + (0 if idx == 0 else (182 if idx == 1 else 0))
        ly_i = ly + (0 if idx < 2 else 13)
        parts.append(f'<line x1="{lx_i}" y1="{ly_i}" x2="{lx_i+14}" y2="{ly_i}" stroke="{col}" stroke-width="2.2"/>')
        parts.append(f'<text x="{lx_i+18}" y="{ly_i+3}" font-family="{FONT}" font-size="7.4" font-weight="700" fill="{C_SLATE}">{lbl}</text>')

    # Plot box
    px, py, pw, ph = rx + 34, 58, 322, 134
    min_v, max_v = -20.0, 60.0
    def y_map(v):
        return py + ph - ((v - min_v) / (max_v - min_v)) * ph

    for gv in [-20, 0, 20, 40, 60]:
        gy = y_map(gv)
        sw = "1.3" if gv == 0 else "0.8"
        sc = "#64748B" if gv == 0 else "#E2E8F0"
        parts.append(f'<line x1="{px}" y1="{gy:.1f}" x2="{px+pw}" y2="{gy:.1f}" stroke="{sc}" stroke-width="{sw}"/>')
        parts.append(f'<text x="{px-5}" y="{gy+3:.1f}" text-anchor="end" font-family="{MONO}" font-size="7.3" fill="{C_MUTED}">{gv:+d}</text>')

    years = ["Y1", "Y2", "Y3", "Y4", "Y5", "Y6"]
    for i, yr in enumerate(years):
        tx = px + (i / 5.0) * pw
        parts.append(f'<text x="{tx:.1f}" y="{py+ph+13}" text-anchor="middle" font-family="{MONO}" font-size="7.6" font-weight="700" fill="{C_SLATE}">{yr}</text>')

    for lbl, vals, col in b_series:
        pts = " ".join(f"{px + (i/5.0)*pw:.1f},{y_map(v):.1f}" for i, v in enumerate(vals))
        parts.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.2"/>')
        for i, v in enumerate(vals):
            cx = px + (i / 5.0) * pw
            cy = y_map(v)
            parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="2.8" fill="{col}" stroke="#FFFFFF" stroke-width="0.8"/>')
        # End label
        end_y = y_map(vals[-1])
        parts.append(f'<text x="{px+pw-2:.1f}" y="{end_y-5:.1f}" text-anchor="end" font-family="{MONO}" font-size="7.6" font-weight="800" fill="{col}">${vals[-1]:.0f}万</text>')

    parts.append(f'<text x="{rx}" y="224" font-family="{FONT}" font-size="7.2" fill="{C_MUTED}">注：自费MS总投入约$16.5万(2年含生活费)；赴美大厂约1.5年回本，Y6净值跃升显著。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_24m_application_roadmap() -> str:
    """Chart 5: 24-Month Reverse-Engineered CMU Application Roadmap for SUSTech AIM Undergrads."""
    W, H = 740, 186
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="20" font-family="{FONT}" font-size="10.2" font-weight="700" fill="{C_NAVY}">南科大自动化 (AIM) 冲刺 CMU 24个月倒排作战甘特图 (大二下 → 大四上)</text>')

    phases = ["大二下\n(S4)", "大二暑\n(Sum2)", "大三上\n(S5)", "大三下\n(S6)", "大三暑\n(Sum3)", "大四上\n(S7·网申)"]
    x0, y0, gw = 136, 32, 586
    col_w = gw / len(phases)

    for i, ph in enumerate(phases):
        px = x0 + i * col_w
        parts.append(f'<rect x="{px:.1f}" y="{y0}" width="{col_w:.1f}" height="24" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="0.7"/>')
        lines = ph.split("\n")
        parts.append(f'<text x="{px+col_w/2:.1f}" y="{y0+10}" text-anchor="middle" font-family="{FONT}" font-size="7.8" font-weight="700" fill="{C_NAVY}">{lines[0]}</text>')
        parts.append(f'<text x="{px+col_w/2:.1f}" y="{y0+20}" text-anchor="middle" font-family="{MONO}" font-size="6.8" fill="{C_MUTED}">{lines[1]}</text>')
        parts.append(f'<line x1="{px:.1f}" y1="{y0+24}" x2="{px:.1f}" y2="174" stroke="#E2E8F0" stroke-width="0.8"/>')

    tracks = [
        ("GPA & 硬核先修课", C_US, 0, 4.2, "稳住3.8+ · 跨选CSE OS/架构/ML + 现代控制/RL"),
        ("南科大进组 & 顶会", C_CN, 0.2, 4.6, "大二下进AIM/CSE组 → 大三下冲击ICRA/CoRL/NeurIPS投稿"),
        ("标化 TOEFL & GRE", C_MUTED, 1.5, 3.3, "TOEFL 105+ (口语23+) · GRE Quant 170必刷"),
        ("CMU RISS / 深圳硬核实习", C_CMU, 3.0, 5.0, "1月申RISS / 套磁RI·LTI · 大疆/逐际实习"),
        ("多项目组合网申 & 套磁", C_KR, 4.6, 6.0, "11/18早申 · 12/9截止 · 3梯队投递"),
    ]

    for idx, (lbl, col, s, e, txt) in enumerate(tracks):
        ty = 64 + idx * 22
        parts.append(f'<text x="14" y="{ty+12}" font-family="{FONT}" font-size="8.0" font-weight="700" fill="{C_SLATE}">{lbl}</text>')
        bx = x0 + s * col_w + 2
        bw = (e - s) * col_w - 4
        parts.append(f'<rect x="{bx:.1f}" y="{ty+1}" width="{bw:.1f}" height="16" rx="3" fill="{col}"/>')
        parts.append(f'<text x="{bx+6:.1f}" y="{ty+12}" font-family="{FONT}" font-size="7.3" font-weight="700" fill="#FFFFFF">{txt}</text>')

    parts.append('</svg>')
    return "\n".join(parts)
