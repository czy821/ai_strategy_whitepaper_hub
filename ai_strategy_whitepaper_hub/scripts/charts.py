# -*- coding: utf-8 -*-
"""
Vector SVG chart generators for the 2026-2035 AI Strategy Whitepaper (v2 - Visual QA Polished).
Palette: Obsidian Titanium (#0B132B), Cobalt Steel (#1D4ED8), Forge Amber (#D95D24),
Emerald Teal (#0F766E), Slate Neutrals.
"""
import math

FONT = "'Noto Sans CJK SC', 'Noto Sans', sans-serif"
MONO = "'Noto Sans Mono CJK SC', monospace"

C_NAVY = "#0B132B"
C_SLATE = "#1E293B"
C_MUTED = "#64748B"
C_GRID = "#CBD5E1"
C_LIGHT = "#F1F5F9"
C_US = "#1D4ED8"      # Cobalt Steel Blue
C_CN = "#D95D24"      # Forge Burnt Amber
C_KR = "#0F766E"      # Deep Emerald Teal
C_CYAN = "#0284C7"
C_PURPLE = "#6D28D9"


def svg_radar_capabilities() -> str:
    """Chart 1: US vs China vs South Korea 6-Dimension Strategic Capability Radar."""
    W, H = 740, 276
    cx, cy, R = 236, 142, 95
    axes = [
        ("AI内存与芯片硬件", 0, -14),
        ("系统软件与开源生态", 14, -4),
        ("物理AI与世界模型", 14, 10),
        ("机器人量产供应链", 0, 18),
        ("前沿大模型与Agent", -14, 10),
        ("顶级资本与算力集群", -14, -4),
    ]
    n = len(axes)
    us = [85, 96, 95, 74, 98, 99]
    cn = [68, 92, 86, 97, 91, 84]
    kr = [96, 62, 76, 82, 70, 72]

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
        parts.append(f'<text x="{lx+4:.1f}" y="{ly+3:.1f}" font-family="{MONO}" font-size="7.8" fill="#94A3B8">{lvl}</text>')

    for i, (label, dx, dy) in enumerate(axes):
        x2, y2 = pt(i, 100)
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#CBD5E1" stroke-width="0.9"/>')
        lx, ly = pt(i, 114)
        anchor = "middle" if abs(lx - cx) < 15 else ("start" if lx > cx else "end")
        parts.append(f'<text x="{lx + dx*0.38:.1f}" y="{ly + dy*0.32:.1f}" text-anchor="{anchor}" font-family="{FONT}" font-size="10" font-weight="700" fill="{C_SLATE}">{label}</text>')

    series = [
        ("美国 US", us, C_US, "0.16"),
        ("中国 CN", cn, C_CN, "0.16"),
        ("韩国 KR", kr, C_KR, "0.18"),
    ]
    for name, vals, col, op in series:
        pts = " ".join(f"{pt(i, vals[i])[0]:.1f},{pt(i, vals[i])[1]:.1f}" for i in range(n))
        parts.append(f'<polygon points="{pts}" fill="{col}" fill-opacity="{op}" stroke="{col}" stroke-width="2.2"/>')
        for i, v in enumerate(vals):
            x, y = pt(i, v)
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{col}" stroke="#FFFFFF" stroke-width="1"/>')

    rx = 468
    parts.append(f'<rect x="{rx}" y="14" width="256" height="248" rx="5" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="{rx+14}" y="35" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{C_NAVY}">三国战略维度量化评分 (满分100)</text>')
    parts.append(f'<line x1="{rx+14}" y1="43" x2="{rx+242}" y2="43" stroke="#CBD5E1" stroke-width="1"/>')

    leg = [("美国 US", C_US, rx+14), ("中国 CN", C_CN, rx+94), ("韩国 KR", C_KR, rx+174)]
    for lbl, col, lx in leg:
        parts.append(f'<rect x="{lx}" y="50" width="9" height="9" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{lx+13}" y="58.5" font-family="{FONT}" font-size="9.2" font-weight="700" fill="{C_SLATE}">{lbl}</text>')

    short_names = ["AI内存与芯片", "系统与开源", "物理AI模型", "机器人量产", "大模型/Agent", "资本与算力"]
    y0 = 81
    for i, sn in enumerate(short_names):
        y = y0 + i * 26.5
        parts.append(f'<text x="{rx+14}" y="{y}" font-family="{FONT}" font-size="9.2" font-weight="600" fill="{C_SLATE}">{sn}</text>')
        bx = rx + 96
        for idx, (val, col) in enumerate([(us[i], C_US), (cn[i], C_CN), (kr[i], C_KR)]):
            by = y - 10 + idx * 6.2
            bw = val * 1.12
            parts.append(f'<rect x="{bx}" y="{by:.1f}" width="{bw:.1f}" height="4.4" rx="1.5" fill="{col}"/>')
            parts.append(f'<text x="{bx + bw + 4:.1f}" y="{by+4.2:.1f}" font-family="{MONO}" font-size="7.4" fill="{col}" font-weight="700">{val}</text>')

    parts.append(f'<text x="{rx+14}" y="252" font-family="{FONT}" font-size="7.6" fill="{C_MUTED}">注：基于2026产业份额、顶会产出、供应链与资本密度综合评估</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_memory_dual() -> str:
    """Chart 2: 2026 HBM Revenue Market Share Donut + AI Memory Hierarchy Bandwidth-Capacity Gap."""
    W, H = 740, 236
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')

    parts.append(f'<text x="16" y="22" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{C_NAVY}">A. 2026 Q2 全球HBM营收份额 (韩国垄断83%)</text>')
    cx, cy, r_out, r_in = 96, 126, 64, 37
    slices = [
        ("SK海力士 (韩)", 50, C_KR),
        ("三星电子 (韩)", 33, "#14B8A6"),
        ("美光科技 (美)", 17, C_US),
    ]
    start = -90.0
    for lbl, pct, col in slices:
        sweep = pct * 3.6
        end = start + sweep
        rad1, rad2 = math.radians(start), math.radians(end)
        x1o, y1o = cx + r_out * math.cos(rad1), cy + r_out * math.sin(rad1)
        x2o, y2o = cx + r_out * math.cos(rad2), cy + r_out * math.sin(rad2)
        x1i, y1i = cx + r_in * math.cos(rad2), cy + r_in * math.sin(rad2)
        x2i, y2i = cx + r_in * math.cos(rad1), cy + r_in * math.sin(rad1)
        large = 1 if sweep > 180 else 0
        d = f"M {x1o:.1f} {y1o:.1f} A {r_out} {r_out} 0 {large} 1 {x2o:.1f} {y2o:.1f} L {x1i:.1f} {y1i:.1f} A {r_in} {r_in} 0 {large} 0 {x2i:.1f} {y2i:.1f} Z"
        parts.append(f'<path d="{d}" fill="{col}" stroke="#FFFFFF" stroke-width="1.5"/>')
        start = end

    parts.append(f'<text x="{cx}" y="{cy-3}" text-anchor="middle" font-family="{MONO}" font-size="14.5" font-weight="700" fill="{C_NAVY}">83%</text>')
    parts.append(f'<text x="{cx}" y="{cy+12}" text-anchor="middle" font-family="{FONT}" font-size="8.2" fill="{C_MUTED}">韩国双雄合计</text>')

    ly = 68
    for lbl, pct, col in slices:
        parts.append(f'<rect x="176" y="{ly}" width="9" height="9" rx="2" fill="{col}"/>')
        parts.append(f'<text x="190" y="{ly+8.5}" font-family="{FONT}" font-size="9.2" font-weight="600" fill="{C_SLATE}">{lbl}</text>')
        parts.append(f'<text x="308" y="{ly+8.5}" text-anchor="end" font-family="{MONO}" font-size="9.6" font-weight="700" fill="{col}">{pct}%</text>')
        ly += 24

    # China note box - widened cleanly so text never touches border
    parts.append(f'<rect x="174" y="144" width="142" height="66" rx="4" fill="#FFF7ED" stroke="#FDBA74" stroke-width="1"/>')
    parts.append(f'<text x="181" y="160" font-family="{FONT}" font-size="8.4" font-weight="700" fill="{C_CN}">中国突围线 (CXMT/华为)</text>')
    parts.append(f'<text x="181" y="175" font-family="{FONT}" font-size="7.6" fill="{C_SLATE}">• 长鑫联手华为攻克HBM3</text>')
    parts.append(f'<text x="181" y="189" font-family="{FONT}" font-size="7.6" fill="{C_SLATE}">• DeepSeek MLA+3FS/Mooncake</text>')
    parts.append(f'<text x="181" y="203" font-family="{FONT}" font-size="7.6" fill="{C_SLATE}">  以软件架构对冲硬件内存墙</text>')

    parts.append(f'<line x1="328" y1="14" x2="328" y2="{H-22}" stroke="#E2E8F0" stroke-width="1"/>')

    parts.append(f'<text x="342" y="22" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{C_NAVY}">B. AI大模型存储层级：带宽(TB/s)与容量剪刀差</text>')
    tiers = [
        ("L0 片上 SRAM", "20~80 TB/s", "~100 MB", 96, 12, C_NAVY, "算子融合 / FlashAttention"),
        ("L1 HBM3E / HBM4", "8~16 TB/s/卡", "192~288 GB", 78, 30, C_KR, "模型权重 + 热KV Cache"),
        ("L2 DDR5 / CXL池", "0.4~1.2 TB/s", "2~16 TB/节点", 42, 62, C_US, "温KV Cache共享与池化"),
        ("L3 分布式NVMe/3FS", "0.1~0.4 TB/s", "PB级集群", 22, 96, C_CN, "冷KV Cache / Agent长记忆"),
    ]
    parts.append(f'<text x="342" y="42" font-family="{FONT}" font-size="8.2" font-weight="700" fill="{C_MUTED}">存储层级</text>')
    parts.append(f'<text x="466" y="42" font-family="{FONT}" font-size="8.2" font-weight="700" fill="{C_US}">有效带宽相对值</text>')
    parts.append(f'<text x="602" y="42" font-family="{FONT}" font-size="8.2" font-weight="700" fill="{C_CN}">容量扩展度</text>')

    y = 60
    for name, bw, cap, bw_p, cap_p, col, role in tiers:
        parts.append(f'<rect x="340" y="{y-11}" width="384" height="36" rx="4" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="0.8"/>')
        parts.append(f'<rect x="340" y="{y-11}" width="4" height="36" rx="1" fill="{col}"/>')
        parts.append(f'<text x="350" y="{y+2}" font-family="{FONT}" font-size="9.2" font-weight="700" fill="{C_SLATE}">{name}</text>')
        parts.append(f'<text x="350" y="{y+16}" font-family="{FONT}" font-size="7.5" fill="{C_MUTED}">{role}</text>')
        parts.append(f'<rect x="466" y="{y-4}" width="110" height="7.5" rx="2" fill="#E2E8F0"/>')
        parts.append(f'<rect x="466" y="{y-4}" width="{bw_p*1.1:.1f}" height="7.5" rx="2" fill="{col}"/>')
        parts.append(f'<text x="466" y="{y+15}" font-family="{MONO}" font-size="7.8" font-weight="700" fill="{col}">{bw}</text>')
        parts.append(f'<rect x="602" y="{y-4}" width="110" height="7.5" rx="2" fill="#E2E8F0"/>')
        parts.append(f'<rect x="602" y="{y-4}" width="{cap_p*1.1:.1f}" height="7.5" rx="2" fill="#64748B"/>')
        parts.append(f'<text x="602" y="{y+15}" font-family="{MONO}" font-size="7.8" font-weight="600" fill="{C_SLATE}">{cap}</text>')
        y += 40

    parts.append(f'<text x="16" y="{H-7}" font-family="{FONT}" font-size="7.5" fill="{C_MUTED}">来源：Counterpoint Research (2026 Q2)、SK海力士财报、NVIDIA Rubin/Dynamo架构白皮书、Mooncake(FAST\'25)及DeepSeek 3FS技术报告。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_salary_comparison() -> str:
    """Chart 3: 2026 US vs China vs South Korea Total Comp across 3 Domains x 3 Seniority Tiers (USD $K)."""
    W, H = 740, 256
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')

    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{C_NAVY}">2026 中美韩三大前沿方向核心研发岗位年总包中位数对比（单位：万美元 USD）</text>')
    leg = [("美国 US", C_US, 515), ("中国 CN", C_CN, 588), ("韩国 KR", C_KR, 661)]
    for lbl, col, lx in leg:
        parts.append(f'<rect x="{lx}" y="11" width="9" height="9" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{lx+13}" y="19.5" font-family="{FONT}" font-size="9.2" font-weight="700" fill="{C_SLATE}">{lbl}</text>')

    panels = [
        ("方向A：AI系统与内存架构", [
            ("应届硕博", 20.0, 6.5, 9.5),
            ("3-5年骨干", 33.0, 12.5, 15.5),
            ("资深Staff", 58.0, 26.0, 26.0),
        ]),
        ("方向B：物理AI与世界模型", [
            ("应届硕博", 17.0, 6.0, 5.8),
            ("3-5年骨干", 28.0, 11.5, 9.2),
            ("资深Staff", 48.0, 24.0, 16.5),
        ]),
        ("方向C：前沿大模型与Agent", [
            ("应届硕博", 26.0, 7.8, 6.0),
            ("3-5年骨干", 52.0, 16.0, 9.8),
            ("资深Staff", 88.0, 35.0, 18.0),
        ]),
    ]

    max_val = 96.0
    base_y = 212
    plot_h = 152
    panel_w = 226
    start_x = 34

    for gv in [0, 20, 40, 60, 80]:
        gy = base_y - (gv / max_val) * plot_h
        parts.append(f'<line x1="34" y1="{gy:.1f}" x2="{W-14}" y2="{gy:.1f}" stroke="#E2E8F0" stroke-width="0.8" stroke-dasharray="3,2"/>')
        parts.append(f'<text x="29" y="{gy+3:.1f}" text-anchor="end" font-family="{MONO}" font-size="7.8" fill="{C_MUTED}">${gv}万</text>')

    for p_idx, (ptitle, groups) in enumerate(panels):
        px = start_x + p_idx * (panel_w + 10)
        parts.append(f'<rect x="{px}" y="33" width="{panel_w}" height="21" rx="3" fill="#0B132B"/>')
        parts.append(f'<text x="{px + panel_w/2:.1f}" y="47" text-anchor="middle" font-family="{FONT}" font-size="9.5" font-weight="700" fill="#FFFFFF">{ptitle}</text>')
        parts.append(f'<rect x="{px}" y="54" width="{panel_w}" height="{base_y-54}" fill="#F8FAFC" fill-opacity="0.35" stroke="#E2E8F0" stroke-width="0.7"/>')

        gw = panel_w / 3.0
        for g_idx, (gname, v_us, v_cn, v_kr) in enumerate(groups):
            gx = px + g_idx * gw + 10
            bw = 16
            gap = 3
            for b_idx, (val, col) in enumerate([(v_us, C_US), (v_cn, C_CN), (v_kr, C_KR)]):
                bx = gx + b_idx * (bw + gap)
                bh = (val / max_val) * plot_h
                by = base_y - bh
                parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw}" height="{bh:.1f}" rx="2" fill="{col}"/>')
                parts.append(f'<text x="{bx + bw/2:.1f}" y="{by - 3:.1f}" text-anchor="middle" font-family="{MONO}" font-size="7.3" font-weight="700" fill="{col}">{val:.0f}</text>')
            parts.append(f'<text x="{gx + 27:.1f}" y="{base_y + 13}" text-anchor="middle" font-family="{FONT}" font-size="8.5" font-weight="600" fill="{C_SLATE}">{gname}</text>')

    parts.append(f'<line x1="34" y1="{base_y}" x2="{W-14}" y2="{base_y}" stroke="#64748B" stroke-width="1.2"/>')
    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.2" fill="{C_MUTED}">注：总包含Base+奖金/分红+年化RSU；按1 USD≈7.2 CNY≈1,400 KRW折算。韩方向A含SK海力士10% OP超级周期分红；美方向C塔尖参考OpenAI/Anthropic(Levels.fyi 2026.11)。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_comp_structure_ppp() -> str:
    """Chart 4: Compensation Structure Stacked Bars + PPP-Adjusted Real Purchasing Power Index."""
    W, H = 740, 224
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')

    parts.append(f'<text x="16" y="22" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">A. 核心大厂资深岗位总包结构拆解 (%)</text>')
    s_leg = [("基本年薪 Base", "#1E293B", 16), ("现金绩效/利润分红", C_CN, 118), ("股票/期权 RSU", C_US, 232)]
    for lbl, col, lx in s_leg:
        parts.append(f'<rect x="{lx}" y="31" width="9" height="9" rx="1.5" fill="{col}"/>')
        parts.append(f'<text x="{lx+13}" y="39" font-family="{FONT}" font-size="8.3" fill="{C_SLATE}">{lbl}</text>')

    rows = [
        ("美国前沿Lab (OpenAI/Anthropic)", 30, 8, 62),
        ("美国AI系统巨头 (NVIDIA)", 44, 10, 46),
        ("中国头部大厂/具身 (字节/智元)", 58, 17, 25),
        ("韩国存储双雄 (SK海力士周期)", 42, 48, 10),
        ("韩国AI软研 (LG AI / Naver)", 72, 18, 10),
    ]
    bx0, bw_tot = 178, 224
    y = 58
    for label, b, bon, eq in rows:
        parts.append(f'<text x="16" y="{y+11}" font-family="{FONT}" font-size="8.6" font-weight="600" fill="{C_SLATE}">{label}</text>')
        w1 = bw_tot * b / 100.0
        w2 = bw_tot * bon / 100.0
        w3 = bw_tot * eq / 100.0
        parts.append(f'<rect x="{bx0}" y="{y}" width="{w1:.1f}" height="15.5" fill="#1E293B"/>')
        parts.append(f'<rect x="{bx0+w1:.1f}" y="{y}" width="{w2:.1f}" height="15.5" fill="{C_CN}"/>')
        parts.append(f'<rect x="{bx0+w1+w2:.1f}" y="{y}" width="{w3:.1f}" height="15.5" fill="{C_US}"/>')
        if b >= 15:
            parts.append(f'<text x="{bx0+w1/2:.1f}" y="{y+11}" text-anchor="middle" font-family="{MONO}" font-size="7.8" fill="#FFFFFF" font-weight="700">{b}%</text>')
        if bon >= 12:
            parts.append(f'<text x="{bx0+w1+w2/2:.1f}" y="{y+11}" text-anchor="middle" font-family="{MONO}" font-size="7.8" fill="#FFFFFF" font-weight="700">{bon}%</text>')
        if eq >= 12:
            parts.append(f'<text x="{bx0+w1+w2+w3/2:.1f}" y="{y+11}" text-anchor="middle" font-family="{MONO}" font-size="7.8" fill="#FFFFFF" font-weight="700">{eq}%</text>')
        y += 28.5

    parts.append(f'<line x1="418" y1="14" x2="418" y2="{H-22}" stroke="#E2E8F0" stroke-width="1"/>')

    parts.append(f'<text x="432" y="22" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">B. 骨干AI岗名义美元 vs PPP真实购买力指数</text>')
    parts.append(f'<rect x="432" y="31" width="9" height="9" rx="1.5" fill="#94A3B8"/>')
    parts.append(f'<text x="445" y="39" font-family="{FONT}" font-size="8.3" fill="{C_SLATE}">名义美元指数</text>')
    parts.append(f'<rect x="525" y="31" width="9" height="9" rx="1.5" fill="{C_KR}"/>')
    parts.append(f'<text x="538" y="39" font-family="{FONT}" font-size="8.3" fill="{C_SLATE}">税后PPP生活购买力指数 (硅谷=100)</text>')

    ppp_rows = [
        ("硅谷/西雅图 (AI Infra)", 100, 100, C_US),
        ("深圳/北京 (头部AI/具身)", 42, 74, C_CN),
        ("首尔/板桥 (SK海力士HBM)", 47, 68, C_KR),
        ("首尔/板桥 (纯软件AI岗)", 28, 41, "#64748B"),
    ]
    ry = 61
    for lbl, nom, ppp, col in ppp_rows:
        parts.append(f'<text x="432" y="{ry+9}" font-family="{FONT}" font-size="8.6" font-weight="600" fill="{C_SLATE}">{lbl}</text>')
        parts.append(f'<rect x="562" y="{ry-2}" width="{nom*1.32:.1f}" height="8" rx="1.5" fill="#94A3B8"/>')
        parts.append(f'<text x="{562+nom*1.32+4:.1f}" y="{ry+5.5}" font-family="{MONO}" font-size="7.8" fill="#64748B">{nom}</text>')
        parts.append(f'<rect x="562" y="{ry+9}" width="{ppp*1.32:.1f}" height="9" rx="1.5" fill="{col}"/>')
        parts.append(f'<text x="{562+ppp*1.32+4:.1f}" y="{ry+17}" font-family="{MONO}" font-size="8" font-weight="700" fill="{col}">{ppp}</text>')
        ry += 34

    parts.append(f'<text x="16" y="{H-7}" font-family="{FONT}" font-size="7.6" fill="{C_MUTED}">说明：PPP指数综合OECD购买力平价、个人所得税边际税率及一线科技城居住成本估算；反映实际可支配生活品质与储蓄效率。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_skill_tree() -> str:
    """Chart 5: SUSTech Automation Sophomore 3D Skill Tree Roadmap."""
    W, H = 740, 218
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="20" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{C_NAVY}">南科大自动化大二起点 → 三大前沿方向核心技能跃迁架构图</text>')

    parts.append(f'<rect x="14" y="34" width="142" height="170" rx="5" fill="#0B132B"/>')
    parts.append(f'<text x="85" y="54" text-anchor="middle" font-family="{FONT}" font-size="9.5" font-weight="700" fill="#FFFFFF">南科大自动化大二底座</text>')
    parts.append(f'<line x1="24" y1="62" x2="146" y2="62" stroke="#334155" stroke-width="1"/>')
    base_items = ["• 线代 / 概率 / 凸优化", "• 自动控制与现代控制", "• 信号与系统 / 电路基础", "• C++ / Python 工程入门", "• 英语学术读写 (全英优势)"]
    for idx, it in enumerate(base_items):
        parts.append(f'<text x="23" y="{81 + idx*23}" font-family="{FONT}" font-size="8.4" fill="#E2E8F0">{it}</text>')

    parts.append(f'<path d="M 156 119 L 184 119" stroke="#64748B" stroke-width="1.8" marker-end="url(#arr)"/>')

    parts.append(f'<rect x="186" y="44" width="146" height="150" rx="5" fill="#F1F5F9" stroke="#1D4ED8" stroke-width="1.4"/>')
    parts.append(f'<text x="259" y="64" text-anchor="middle" font-family="{FONT}" font-size="9.4" font-weight="700" fill="{C_US}">通用AI工程核心引擎</text>')
    eng_items = ["1. Linux / Git / Docker", "2. PyTorch 源码级实践", "3. Transformer 底层手撕", "4. 数据结构与并发编程", "5. ArXiv精读与复现能力"]
    for idx, it in enumerate(eng_items):
        parts.append(f'<text x="195" y="{85 + idx*21}" font-family="{FONT}" font-size="8.3" font-weight="600" fill="{C_SLATE}">{it}</text>')

    tracks = [
        ("方向A：AI系统与内存架构", C_US, 31, "CUDA/Triton算子 · KV Cache/PagedAttn · HBM/CXL硬件感知 · vLLM/SGLang", "Capstone: 手写FP8/FlashAttn或迷你KV引擎"),
        ("方向B：物理AI与世界模型", C_CN, 92, "ROS2/Isaac Lab/MuJoCo · 强化学习PPO/Sim2Real · Diffusion Policy/VLA · 灵巧手", "Capstone: Isaac Lab训练人形步态/抓握VLA"),
        ("方向C：大模型与多智能体", C_KR, 153, "Post-Training(SFT/GRPO) · MCP/A2A协议 · LangGraph编排 · 沙盒与评测闭环", "Capstone: 可自验证的科研/代码多Agent系统"),
    ]
    for title, col, ty, skills, cap in tracks:
        mid_y = ty + 26
        parts.append(f'<path d="M 332 119 C 354 119, 354 {mid_y}, 376 {mid_y}" fill="none" stroke="{col}" stroke-width="1.7"/>')
        parts.append(f'<circle cx="376" cy="{mid_y}" r="3" fill="{col}"/>')
        parts.append(f'<rect x="380" y="{ty}" width="346" height="52" rx="5" fill="#F8FAFC" stroke="{col}" stroke-width="1.2"/>')
        parts.append(f'<rect x="380" y="{ty}" width="5" height="52" rx="2" fill="{col}"/>')
        parts.append(f'<text x="392" y="{ty+15}" font-family="{FONT}" font-size="9.4" font-weight="700" fill="{col}">{title}</text>')
        parts.append(f'<text x="392" y="{ty+30}" font-family="{FONT}" font-size="7.7" fill="{C_SLATE}">{skills}</text>')
        parts.append(f'<text x="392" y="{ty+44}" font-family="{FONT}" font-size="7.7" font-weight="700" fill="{C_NAVY}">★ {cap}</text>')

    parts.append('<defs><marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#64748B"/></marker></defs>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_uni_heatmap() -> str:
    """Chart 6: US & South Korea Top Universities Frontier Heatmap Matrix."""
    W, H = 740, 274
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="20" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{C_NAVY}">美韩顶尖高校三大前沿方向实力、产学研联动与资助友好度评分矩阵 (1-10分)</text>')

    cols = ["AI系统/内存", "物理AI/机器人", "大模型/Agent", "产业直通度", "硕博资助友好"]
    unis = [
        ("US", "Stanford 斯坦福大学",      [9.8, 9.8, 10.0, 10.0, 6.8]),
        ("US", "MIT 麻省理工学院",         [9.7, 9.9, 9.5,  9.6,  8.5]),
        ("US", "CMU 卡内基梅隆大学",       [9.4, 10.0, 9.7, 9.5,  7.0]),
        ("US", "UC Berkeley 加州伯克利",   [9.9, 9.7, 9.8,  9.8,  7.5]),
        ("US", "UIUC 伊利诺伊香槟",        [9.5, 8.8, 8.6,  8.8,  8.2]),
        ("US", "Georgia Tech 佐治亚理工",  [8.7, 9.4, 8.5,  8.9,  8.4]),
        ("US", "UCSD 加州圣地亚哥",        [8.9, 9.1, 8.4,  8.7,  7.8]),
        ("KR", "KAIST 韩国科学技术院",     [9.8, 9.3, 8.6,  9.6,  9.8]),
        ("KR", "SNU 首尔国立大学",         [9.3, 8.9, 8.8,  9.3,  9.2]),
        ("KR", "POSTECH 浦项工科大学",     [9.0, 8.5, 8.2,  8.9,  9.6]),
        ("KR", "SKKU 成均馆大学(三星系)",  [9.4, 8.1, 7.9,  9.7,  9.4]),
        ("KR", "Yonsei / KU 延世·高丽",    [8.4, 8.0, 8.3,  8.7,  8.8]),
    ]

    def cell_color(v):
        if v >= 9.5: return "#0B132B", "#FFFFFF"
        if v >= 9.0: return "#1D4ED8", "#FFFFFF"
        if v >= 8.5: return "#3B82F6", "#FFFFFF"
        if v >= 8.0: return "#93C5FD", "#0F172A"
        return "#E2E8F0", "#334155"

    x0 = 205
    cw = 103
    y0 = 40
    rh = 17.6

    for j, c in enumerate(cols):
        cx = x0 + j * cw + cw / 2
        parts.append(f'<text x="{cx:.1f}" y="34" text-anchor="middle" font-family="{FONT}" font-size="8.8" font-weight="700" fill="{C_SLATE}">{c}</text>')

    for i, (ctry, name, scores) in enumerate(unis):
        y = y0 + i * rh + (5 if ctry == "KR" else 0)
        if i == 7:
            parts.append(f'<line x1="16" y1="{y-3}" x2="{W-16}" y2="{y-3}" stroke="#94A3B8" stroke-width="1" stroke-dasharray="4,2"/>')
        badge_col = C_US if ctry == "US" else C_KR
        parts.append(f'<rect x="16" y="{y+1.5}" width="24" height="13.5" rx="2.5" fill="{badge_col}"/>')
        parts.append(f'<text x="28" y="{y+11}" text-anchor="middle" font-family="{MONO}" font-size="7.6" font-weight="700" fill="#FFFFFF">{ctry}</text>')
        parts.append(f'<text x="46" y="{y+11.5}" font-family="{FONT}" font-size="8.8" font-weight="600" fill="{C_SLATE}">{name}</text>')
        for j, sc in enumerate(scores):
            bg, fg = cell_color(sc)
            rx = x0 + j * cw + 3
            parts.append(f'<rect x="{rx}" y="{y+0.8}" width="{cw-6}" height="{rh-3.2}" rx="2.5" fill="{bg}"/>')
            parts.append(f'<text x="{rx+(cw-6)/2:.1f}" y="{y+11.5}" text-anchor="middle" font-family="{MONO}" font-size="8.6" font-weight="700" fill="{fg}">{sc:.1f}</text>')

    parts.append(f'<text x="16" y="{H-6}" font-family="{FONT}" font-size="7.5" fill="{C_MUTED}">注：资助友好度衡量国际硕士/直博全奖概率(韩国KAIST/POSTECH/BK21/GKS对硕博均极友好；美国PhD全奖率高但自费MS学费昂贵)。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_roadmap_gantt() -> str:
    """Chart 7: 30-Month Strategic Gantt Roadmap for SUSTech Automation Sophomore."""
    W, H = 740, 232
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{C_NAVY}">南科大自动化“小白”30个月跃迁作战甘特图 (2027春 — 2029夏)</text>')

    phases = ["大二下 (2027春)", "大二暑期 (2027夏)", "大三上 (2027秋)", "大三下/暑 (2028春夏)", "大四冲刺 (2028秋-29夏)"]
    x0 = 128
    pw = (W - x0 - 16) / len(phases)

    for i, ph in enumerate(phases):
        px = x0 + i * pw
        bg = "#0B132B" if i % 2 == 0 else "#1E293B"
        parts.append(f'<rect x="{px:.1f}" y="31" width="{pw-2:.1f}" height="21" rx="2" fill="{bg}"/>')
        parts.append(f'<text x="{px+pw/2:.1f}" y="45" text-anchor="middle" font-family="{FONT}" font-size="8.4" font-weight="700" fill="#FFFFFF">{ph}</text>')
        parts.append(f'<line x1="{px:.1f}" y1="52" x2="{px:.1f}" y2="{H-22}" stroke="#E2E8F0" stroke-width="1"/>')

    tracks = [
        ("数理GPA与英语", C_NAVY, [
            (0.0, 1.0, "稳住GPA>3.7 跨选CS/EE"),
            (1.0, 2.2, "托福105+ / 学术英语写作"),
            (2.2, 3.8, "高阶选修: 体系结构/RL/CV"),
            (3.8, 5.0, "保持成绩单无短板"),
        ]),
        ("工程与开源作品", C_US, [
            (0.0, 1.3, "C++/Linux/PyTorch手撕项目"),
            (1.3, 2.7, "方向选定+复现2篇顶会代码"),
            (2.7, 4.1, "贡献vLLM/Isaac/Agent开源PR"),
            (4.1, 5.0, "高星个人技术Portfolio"),
        ]),
        ("南科大科研进组", C_CN, [
            (0.2, 1.2, "套磁AIM/CSE/MEE进组"),
            (1.2, 2.6, "跑通基线实验+帮师兄打下手"),
            (2.6, 3.9, "主导核心模块 冲刺一作投稿"),
            (3.9, 5.0, "顶会中稿(ICRA/NeurIPS)"),
        ]),
        ("湾区实习与申请", C_KR, [
            (0.8, 1.9, "深圳本土硬科技/AI探路"),
            (2.0, 3.0, "大疆/华为/逐际/腾讯实习"),
            (3.0, 4.0, "美韩顶校暑研(KAIST/CMU)"),
            (4.0, 5.0, "美韩全奖申请 / 保研 / SP"),
        ]),
    ]

    y = 62
    row_h = 36
    for tname, col, bars in tracks:
        parts.append(f'<rect x="14" y="{y}" width="110" height="28" rx="3" fill="#F8FAFC" stroke="{col}" stroke-width="1"/>')
        parts.append(f'<rect x="14" y="{y}" width="4" height="28" rx="1" fill="{col}"/>')
        parts.append(f'<text x="24" y="{y+17.5}" font-family="{FONT}" font-size="8.8" font-weight="700" fill="{C_SLATE}">{tname}</text>')
        for s, e, txt in bars:
            bx = x0 + s * pw + 2
            bw = (e - s) * pw - 5
            parts.append(f'<rect x="{bx:.1f}" y="{y+2.5}" width="{bw:.1f}" height="23" rx="3.5" fill="{col}" fill-opacity="0.92"/>')
            parts.append(f'<text x="{bx+bw/2:.1f}" y="{y+17}" text-anchor="middle" font-family="{FONT}" font-size="7.3" font-weight="600" fill="#FFFFFF">{txt}</text>')
        y += row_h

    parts.append(f'<text x="16" y="{H-7}" font-family="{FONT}" font-size="7.5" fill="{C_MUTED}">核心原则：大二下重在“破冰试错+锁死GPA”，大三全年是“科研产出+顶企实习”的黄金窗口，决定美韩直博与大厂SP上限。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_control_loop() -> str:
    """Chart 8: Control-Theoretic Self-Motivation & Anti-FOMO Feedback System (QA polished)."""
    W, H = 740, 224
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="22" font-family="{FONT}" font-size="11" font-weight="700" fill="{C_NAVY}">面向自动化工程师的“控制论式”个人内驱力与抗焦虑闭环系统框图</text>')

    parts.append('<defs><marker id="arr2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M 0 1 L 10 5 L 0 9 z" fill="#1E293B"/></marker>'
                 '<marker id="arr_r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M 0 1 L 10 5 L 0 9 z" fill="#D95D24"/></marker></defs>')

    # Input r(t)
    parts.append(f'<rect x="14" y="68" width="98" height="46" rx="5" fill="#0B132B"/>')
    parts.append(f'<text x="63" y="87" text-anchor="middle" font-family="{MONO}" font-size="8.4" font-weight="700" fill="#38BDF8">r(t) 设定参考</text>')
    parts.append(f'<text x="63" y="103" text-anchor="middle" font-family="{FONT}" font-size="8.6" fill="#FFFFFF">北极星能力坐标</text>')

    # Summing junction shifted left to give generous space for e(t) label
    sx, sy = 144, 91
    parts.append(f'<line x1="112" y1="91" x2="{sx-14}" y2="91" stroke="#1E293B" stroke-width="1.8" marker-end="url(#arr2)"/>')
    parts.append(f'<circle cx="{sx}" cy="{sy}" r="13" fill="#F8FAFC" stroke="#0B132B" stroke-width="1.8"/>')
    parts.append(f'<text x="{sx-7}" y="{sy+3}" font-family="{MONO}" font-size="10" font-weight="700" fill="{C_US}">+</text>')
    parts.append(f'<text x="{sx+1}" y="{sy+10}" font-family="{MONO}" font-size="11" font-weight="700" fill="{C_CN}">-</text>')

    # Error e(t) — wide clear span 157..230
    parts.append(f'<line x1="{sx+13}" y1="91" x2="226" y2="91" stroke="#1E293B" stroke-width="1.8" marker-end="url(#arr2)"/>')
    parts.append(f'<text x="191" y="80" text-anchor="middle" font-family="{MONO}" font-size="7.8" font-weight="700" fill="{C_CN}">e(t) 差距=梯度</text>')

    # Controller Block
    parts.append(f'<rect x="228" y="62" width="152" height="58" rx="5" fill="#EFF6FF" stroke="{C_US}" stroke-width="1.6"/>')
    parts.append(f'<text x="304" y="80" text-anchor="middle" font-family="{FONT}" font-size="9.4" font-weight="700" fill="{C_US}">PID 执行控制器 (战术层)</text>')
    parts.append(f'<text x="304" y="96" text-anchor="middle" font-family="{FONT}" font-size="8.1" fill="{C_SLATE}">• 微交付协议 (每周必出Demo/PR)</text>')
    parts.append(f'<text x="304" y="110" text-anchor="middle" font-family="{FONT}" font-size="8.1" fill="{C_SLATE}">• 精力预算 (睡眠/运动=算力电源)</text>')

    # Disturbance d(t) above Plant
    parts.append(f'<rect x="442" y="28" width="146" height="24" rx="4" fill="#FFF7ED" stroke="{C_CN}" stroke-width="1" stroke-dasharray="3,2"/>')
    parts.append(f'<text x="515" y="43.5" text-anchor="middle" font-family="{FONT}" font-size="8" font-weight="700" fill="{C_CN}">扰动 d(t): 焦虑/攀比/信息过载</text>')
    parts.append(f'<line x1="515" y1="52" x2="515" y2="62" stroke="{C_CN}" stroke-width="1.5" marker-end="url(#arr_r)"/>')

    # Arrow Controller -> Plant
    parts.append(f'<line x1="380" y1="91" x2="418" y2="91" stroke="#1E293B" stroke-width="1.8" marker-end="url(#arr2)"/>')
    parts.append(f'<text x="399" y="83" text-anchor="middle" font-family="{MONO}" font-size="8" fill="{C_SLATE}">u(t)</text>')

    # Plant Block
    parts.append(f'<rect x="420" y="62" width="168" height="58" rx="5" fill="#F0FDFA" stroke="{C_KR}" stroke-width="1.6"/>')
    parts.append(f'<text x="504" y="80" text-anchor="middle" font-family="{FONT}" font-size="9.4" font-weight="700" fill="{C_KR}">被控对象 Plant (能力复利体)</text>')
    parts.append(f'<text x="504" y="96" text-anchor="middle" font-family="{FONT}" font-size="8.1" fill="{C_SLATE}">• 深度编码 / 论文复现 / 硬件调试</text>')
    parts.append(f'<text x="504" y="110" text-anchor="middle" font-family="{FONT}" font-size="8.1" fill="{C_SLATE}">• 高能量同频圈层与导师杠杆</text>')

    # Output y(t)
    parts.append(f'<line x1="588" y1="91" x2="628" y2="91" stroke="#1E293B" stroke-width="1.8" marker-end="url(#arr2)"/>')
    parts.append(f'<rect x="630" y="68" width="96" height="46" rx="5" fill="#0B132B"/>')
    parts.append(f'<text x="678" y="87" text-anchor="middle" font-family="{MONO}" font-size="8.4" font-weight="700" fill="#FDBA74">y(t) 真实产出</text>')
    parts.append(f'<text x="678" y="103" text-anchor="middle" font-family="{FONT}" font-size="8.4" fill="#FFFFFF">代码/论文/Offer</text>')

    # Feedback Loop with widened Kalman Filter box (248..524 = width 276)
    parts.append(f'<path d="M 608 91 L 608 168 L 526 168" fill="none" stroke="#1E293B" stroke-width="1.6" marker-end="url(#arr2)"/>')
    parts.append(f'<rect x="248" y="144" width="276" height="48" rx="5" fill="#F8FAFC" stroke="#0B132B" stroke-width="1.4"/>')
    parts.append(f'<text x="386" y="162" text-anchor="middle" font-family="{FONT}" font-size="9.2" font-weight="700" fill="{C_NAVY}">卡尔曼状态估计器 (双周复盘与去噪)</text>')
    parts.append(f'<text x="386" y="178" text-anchor="middle" font-family="{FONT}" font-size="7.9" fill="{C_SLATE}">滤除社交媒体FOMO噪声，只以真实GitHub提交与实验曲线校准</text>')
    parts.append(f'<path d="M 248 168 L 144 168 L 144 106" fill="none" stroke="#1E293B" stroke-width="1.6" marker-end="url(#arr2)"/>')
    parts.append(f'<text x="196" y="162" text-anchor="middle" font-family="{MONO}" font-size="7.9" fill="{C_SLATE}">ŷ(t) 客观状态反馈</text>')

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.7" fill="{C_MUTED}">设计哲学：意志力是开环控制，极易受外界扰动发散；真正的长期主义是把“自我成长”设计为抗干扰、低超调的闭环负反馈系统。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_blue_ocean_bubble() -> str:
    """Chart 9: 2026-2035 Five High-Moat AI Blue-Ocean Industries Opportunity Matrix (zero overlap)."""
    W, H = 740, 266
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{C_NAVY}">2026–2035 未来十年五大高壁垒AI产业蓝海机会矩阵（气泡面积=2035预计TAM）</text>')

    x0, y0, pw, ph = 64, 38, 646, 180
    parts.append(f'<rect x="{x0}" y="{y0}" width="{pw}" height="{ph}" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')

    for yr in [2026, 2028, 2030, 2032, 2034]:
        gx = x0 + (yr - 2026) / 9.0 * pw
        parts.append(f'<line x1="{gx:.1f}" y1="{y0}" x2="{gx:.1f}" y2="{y0+ph}" stroke="#E2E8F0" stroke-width="0.9" stroke-dasharray="3,2"/>')
        parts.append(f'<text x="{gx:.1f}" y="{y0+ph+14}" text-anchor="middle" font-family="{MONO}" font-size="8.4" fill="{C_MUTED}">{yr}年</text>')

    for mv in [75, 80, 85, 90, 95, 100]:
        gy = y0 + ph - (mv - 75) / 25.0 * ph
        parts.append(f'<line x1="{x0}" y1="{gy:.1f}" x2="{x0+pw}" y2="{gy:.1f}" stroke="#E2E8F0" stroke-width="0.9" stroke-dasharray="3,2"/>')
        parts.append(f'<text x="{x0-8}" y="{gy+3:.1f}" text-anchor="end" font-family="{MONO}" font-size="8.1" fill="{C_MUTED}">{mv}</text>')

    parts.append(f'<text x="{x0+pw/2:.1f}" y="{H-9}" text-anchor="middle" font-family="{FONT}" font-size="8.8" font-weight="700" fill="{C_SLATE}">规模化商业拐点时间窗口 (Inflection Window, 2026 → 2035)</text>')
    parts.append(f'<text x="19" y="{y0+ph/2:.1f}" text-anchor="middle" transform="rotate(-90 19 {y0+ph/2:.1f})" font-family="{FONT}" font-size="8.8" font-weight="700" fill="{C_SLATE}">技术壁垒与护城河</text>')

    # Explicitly positioned callouts so ZERO labels collide
    bubbles = [
        # (year, moat, radius, color, title, sub, pos_mode)
        (2027.2, 82.0, 31, C_US,     "③ 企业级Agentic OS", "与可验证推理 ($480B)", "above_left"),
        (2028.4, 94.2, 27, C_KR,     "① 存算一体与AI记忆", "HBM4+/CXL/长记忆 ($350B)", "right"),
        (2029.6, 84.5, 29, "#475569","④ AI能源与热管理", "液冷/HVDC/SMR ($420B)", "below"),
        (2031.4, 90.8, 37, C_CN,     "② 工业与特种物理AI", "灵巧手/世界模型数据 ($600B)", "below"),
        (2033.3, 95.6, 26, C_PURPLE, "⑤ AI4S自主湿实验室", "新材料/芯片工艺 ($320B)", "below"),
    ]
    for yr, mv, rad, col, title, sub, pos in bubbles:
        bx = x0 + (yr - 2026) / 9.0 * pw
        by = y0 + ph - (mv - 75) / 25.0 * ph
        parts.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{rad}" fill="{col}" fill-opacity="0.18" stroke="{col}" stroke-width="2"/>')
        parts.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="3.8" fill="{col}"/>')
        if pos == "above_left":
            lx, ly, anc = bx - 8, by - rad - 17, "middle"
        elif pos == "right":
            lx, ly, anc = bx + rad + 8, by - 2, "start"
        else:  # below
            lx, ly, anc = bx, by + rad + 13, "middle"
        parts.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anc}" font-family="{FONT}" font-size="9" font-weight="700" fill="{col}">{title}</text>')
        parts.append(f'<text x="{lx:.1f}" y="{ly+11.5:.1f}" text-anchor="{anc}" font-family="{FONT}" font-size="7.7" fill="{C_SLATE}">{sub}</text>')

    parts.append('</svg>')
    return "\n".join(parts)
