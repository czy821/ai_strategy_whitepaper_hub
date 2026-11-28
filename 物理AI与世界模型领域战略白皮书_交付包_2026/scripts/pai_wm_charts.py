# -*- coding: utf-8 -*-
"""
Vector SVG chart generators for the 2026-2035 Physical AI & World Models Whitepaper:
Industry Landscape, Compensation, Global Universities/Labs, and Self-Study Roadmap.
Palette: Obsidian Titanium (#0B132B), US Cobalt (#1D4ED8), CN Amber (#D95D24),
KR Teal (#0F766E), EU Violet (#6D28D9).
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
C_EU = "#6D28D9"


def svg_world_model_taxonomy() -> str:
    """Chart 1 (P.03): 4-Layer Physical AI & World Model Architecture + First Principles Panel."""
    W, H = 740, 248
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">物理AI与世界模型四层技术堆栈与“具身智能第一性原理”（2026–2035基线）</text>')

    tiers = [
        ("L3 端侧算力与实时运控", "100–1000Hz · Thor/Orin", "全身MPC/WBC控制、力位混合闭环、行星滚柱丝杠与触觉灵巧手执行", "#F8FAFC", "#475569", 36),
        ("L2 通用具身大脑 (VLA / WAM)", "10–50Hz · 动作块/流匹配", "Pi-0 / Helix / OpenVLA / GR00T，融合多模态感知与灵巧动作Token输出", "#FFF7ED", C_CN, 81),
        ("L1 世界模型引擎 (Latent & Gen)", "想象推演 · 因果物理预测", "隐空间预测(JEPA/TD-MPC2/Dreamer) + 交互式3D/视频世界(Cosmos/Genie/Marble)", "#EFF6FF", C_US, 126),
        ("L0 GPU多物理仿真与合成数据", "10万+ FPS · 虚实迁移底座", "NVIDIA Isaac Lab / Genesis / MuJoCo MJX / Drake 支撑低成本大规模试错", "#F0FDFA", C_KR, 171),
    ]
    for title, spec, desc, bg, stroke, y in tiers:
        parts.append(f'<rect x="16" y="{y}" width="450" height="38" rx="4" fill="{bg}" stroke="{stroke}" stroke-width="1.3"/>')
        parts.append(f'<text x="25" y="{y+15}" font-family="{FONT}" font-size="8.6" font-weight="700" fill="{stroke}">{title}</text>')
        parts.append(f'<text x="456" y="{y+15}" text-anchor="end" font-family="{MONO}" font-size="7.5" font-weight="700" fill="{C_NAVY}">{spec}</text>')
        parts.append(f'<text x="25" y="{y+30}" font-family="{FONT}" font-size="7.3" fill="{C_SLATE}">{desc}</text>')

    parts.append(f'<rect x="480" y="36" width="244" height="173" rx="5" fill="{C_NAVY}"/>')
    parts.append(f'<text x="493" y="54" font-family="{FONT}" font-size="9.0" font-weight="700" fill="#38BDF8">为什么世界模型改写物理AI胜负手？</text>')

    metrics = [
        ("1000×", "真机遥操数据采集成本壁垒", "世界模型“脑内推演”大幅压缩试错", C_CN),
        ("3D+因果", "纯LLM盲区：重力/碰撞/持久性", "从文本Token概率跃迁至物理动力学", "#F59E0B"),
        ("0-Shot", "V-JEPA/WAM未知场景泛化力", "未见过的厨房/产线直接规划轨迹", "#34D399"),
        ("20–30%", "智能软件栈主导跨本体估值溢价", "通用“大脑”可复用到万种硬件形态", "#60A5FA"),
    ]
    my = 68
    for val, lbl, sub, col in metrics:
        parts.append(f'<rect x="493" y="{my}" width="58" height="26" rx="3" fill="rgba(255,255,255,0.08)" stroke="{col}" stroke-width="1"/>')
        parts.append(f'<text x="522" y="{my+17}" text-anchor="middle" font-family="{MONO}" font-size="8.0" font-weight="700" fill="{col}">{val}</text>')
        parts.append(f'<text x="559" y="{my+11}" font-family="{FONT}" font-size="7.7" font-weight="700" fill="#F8FAFC">{lbl}</text>')
        parts.append(f'<text x="559" y="{my+23}" font-family="{FONT}" font-size="6.8" fill="#94A3B8">{sub}</text>')
        my += 34

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.3" fill="{C_MUTED}">范式迁移：大模型解决“语言与符号推理”，世界模型解决“物理因果与空间推演”，二者耦合形成可落地的具身动作闭环。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_pai_wm_capital_and_tam() -> str:
    """Chart 2 (P.04): 2026 Unicorn Valuations ($B) + 5 Sub-segments 2035 TAM ($B)."""
    W, H = 740, 244
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">2026全球物理AI与世界模型标杆估值（$B）与五大细分赛道 2035 市场规模 ($B)</text>')

    # Left: 2026 Valuations
    parts.append(f'<rect x="16" y="34" width="328" height="184" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')
    parts.append(f'<text x="28" y="51" font-family="{FONT}" font-size="8.4" font-weight="700" fill="{C_NAVY}">2026年代表性企业估值/并购锚点（十亿美元）</text>')

    vals = [
        ("Figure AI (人形全栈)", 39.0, C_US),
        ("Physical Intelligence (VLA大脑)", 20.0, C_US),
        ("Skild AI (跨本体通用大脑)", 14.0, C_US),
        ("Wayve (自动驾驶世界模型)", 8.6, C_EU),
        ("World Labs (AMD $8.2B收购)", 8.2, C_CYAN),
        ("智元机器人 (国内~500亿RMB)", 6.9, C_CN),
        ("AMI Labs (LeCun JEPA种子)", 4.5, C_EU),
    ]
    vy = 62
    for name, v, col in vals:
        parts.append(f'<text x="26" y="{vy+10}" font-family="{FONT}" font-size="7.2" font-weight="700" fill="{C_SLATE}">{name}</text>')
        bx0 = 180
        bmax = 122.0
        bw = bmax * (v / 42.0)
        parts.append(f'<rect x="{bx0}" y="{vy+2}" width="{bmax:.0f}" height="10" rx="2" fill="#E2E8F0"/>')
        parts.append(f'<rect x="{bx0}" y="{vy+2}" width="{bw:.1f}" height="10" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{bx0+bw+5:.1f}" y="{vy+10}" font-family="{MONO}" font-size="7.2" font-weight="700" fill="{col}">${v:.1f}B</text>')
        vy += 22

    # Right: 5 Segments 2035 TAM ($B)
    parts.append(f'<rect x="358" y="34" width="366" height="184" rx="5" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>')
    parts.append(f'<text x="370" y="51" font-family="{FONT}" font-size="8.4" font-weight="700" fill="{C_NAVY}">物理AI与世界模型五大赛道 2035 TAM ($B) 与增速</text>')

    segs = [
        ("人形与具身整机及供应链", 195, "CAGR 36%", C_CN),
        ("物理AI端侧算力(Thor等)", 135, "CAGR 21%", C_KR),
        ("世界模型与空间智能平台", 88, "CAGR 38%", C_US),
        ("通用具身大模型(VLA/WAM)", 68, "CAGR 40%", C_EU),
        ("GPU多物理仿真与合成工具", 36, "CAGR 37%", C_CYAN),
    ]
    sy = 68
    for sname, tam, cagr, col in segs:
        parts.append(f'<text x="370" y="{sy+11}" font-family="{FONT}" font-size="7.4" font-weight="700" fill="{C_SLATE}">{sname}</text>')
        bar_max = 104.0
        bx0 = 516
        bw = bar_max * (tam / 205.0)
        parts.append(f'<rect x="{bx0}" y="{sy+2}" width="{bar_max:.0f}" height="12" rx="2" fill="#F1F5F9"/>')
        parts.append(f'<rect x="{bx0}" y="{sy+2}" width="{bw:.1f}" height="12" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{bx0+bar_max+6:.1f}" y="{sy+11}" font-family="{MONO}" font-size="7.4" font-weight="700" fill="{col}">${tam}B</text>')
        parts.append(f'<text x="714" y="{sy+11}" text-anchor="end" font-family="{MONO}" font-size="6.8" font-weight="700" fill="{C_MUTED}">{cagr}</text>')
        sy += 29

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.3" fill="{C_MUTED}">来源：2026公开融资及并购披露（Physical Intelligence拟融资估值$20B、Skild $14B、AMD拟$8.2B收购World Labs等）及产业研究汇总。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_sim2real_world_model_loop() -> str:
    """Chart 3 (P.05): World Model + GPU Simulation + VLA Policy + Real-World Closed Loop."""
    W, H = 740, 240
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">世界模型 × 物理仿真 × VLA 策略闭环：现代物理AI数据飞轮工程架构</text>')

    parts.append('<defs>'
                 '<marker id="pw_us" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M 0 1 L 10 5 L 0 9 z" fill="#1D4ED8"/></marker>'
                 '<marker id="pw_cn" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M 0 1 L 10 5 L 0 9 z" fill="#D95D24"/></marker>'
                 '<marker id="pw_kr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M 0 1 L 10 5 L 0 9 z" fill="#0F766E"/></marker>'
                 '</defs>')

    top_boxes = [
        (16, 38, 204, 68, "#EFF6FF", C_US, "1. 世界模型与合成生成", "• Cosmos / Genie 3 / Marble 3D", "• 生成反事实长尾边缘物理场景"),
        (268, 38, 204, 68, "#F0FDFA", C_KR, "2. GPU并行物理仿真", "• Isaac Lab / Genesis / MuJoCo MJX", "• 域随机化(摩擦/质量/光照)百万并发"),
        (520, 38, 204, 68, "#FFF7ED", C_CN, "3. VLA / 隐空间策略训练", "• Pi-0 / OpenVLA / TD-MPC2 / V-JEPA", "• 流匹配动作块(Action Chunking)优化"),
    ]
    for x, y, w, h, bg, col, t, l1, l2 in top_boxes:
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{bg}" stroke="{col}" stroke-width="1.5"/>')
        parts.append(f'<text x="{x+w/2}" y="{y+18}" text-anchor="middle" font-family="{FONT}" font-size="8.4" font-weight="700" fill="{col}">{t}</text>')
        parts.append(f'<text x="{x+10}" y="{y+37}" font-family="{FONT}" font-size="7.2" fill="{C_SLATE}">{l1}</text>')
        parts.append(f'<text x="{x+10}" y="{y+53}" font-family="{FONT}" font-size="7.2" fill="{C_SLATE}">{l2}</text>')

    parts.append(f'<line x1="220" y1="72" x2="266" y2="72" stroke="{C_US}" stroke-width="1.8" marker-end="url(#pw_us)"/>')
    parts.append(f'<line x1="472" y1="72" x2="518" y2="72" stroke="{C_KR}" stroke-width="1.8" marker-end="url(#pw_kr)"/>')

    parts.append(f'<rect x="16" y="128" width="346" height="82" rx="5" fill="{C_NAVY}"/>')
    parts.append(f'<text x="28" y="146" font-family="{FONT}" font-size="8.5" font-weight="700" fill="#38BDF8">5. 失败边界回流与在线微调 (Sim2Real Gap Closure)</text>')
    parts.append(f'<text x="28" y="162" font-family="{FONT}" font-size="7.3" fill="#E2E8F0">• 真实产线/家庭长尾失败切片自动回传世界模型重放</text>')
    parts.append(f'<text x="28" y="177" font-family="{FONT}" font-size="7.3" fill="#E2E8F0">• 校正摩擦系数/软体形变参数，形成“越用越准”闭环</text>')
    parts.append(f'<text x="28" y="193" font-family="{MONO}" font-size="7.0" font-weight="700" fill="#FDBA74">核心价值：把昂贵真机试错转移至算力与仿真沙盒内部</text>')

    parts.append(f'<rect x="378" y="128" width="346" height="82" rx="5" fill="#F8FAFC" stroke="{C_CN}" stroke-width="1.4"/>')
    parts.append(f'<text x="390" y="146" font-family="{FONT}" font-size="8.5" font-weight="700" fill="{C_CN}">4. 端侧量化部署与高频硬件执行</text>')
    parts.append(f'<text x="390" y="162" font-family="{FONT}" font-size="7.3" fill="{C_SLATE}">• Jetson Thor / 地平线芯片 TensorRT 量化低延迟推理</text>')
    parts.append(f'<text x="390" y="177" font-family="{FONT}" font-size="7.3" fill="{C_SLATE}">• 下层1000Hz全身WBC/力控接管安全碰撞与触觉反馈</text>')
    parts.append(f'<text x="390" y="193" font-family="{MONO}" font-size="7.0" font-weight="700" fill="{C_NAVY}">硬件载体：人形(Optimus/G1/Figure) + 双臂轮式(Galbot)</text>')

    parts.append(f'<line x1="622" y1="106" x2="580" y2="126" stroke="{C_CN}" stroke-width="1.6" marker-end="url(#pw_cn)"/>')
    parts.append(f'<line x1="378" y1="169" x2="364" y2="169" stroke="{C_CN}" stroke-width="1.6" marker-end="url(#pw_cn)"/>')
    parts.append(f'<line x1="118" y1="128" x2="118" y2="108" stroke="{C_US}" stroke-width="1.6" marker-end="url(#pw_us)"/>')

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.3" fill="{C_MUTED}">工程启示：现代具身岗位要求同时理解“世界模型生成 + GPU并行仿真 + 底层实时控制”，单一模块工程师正在被全栈闭环人才替代。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_pai_wm_evolution_timeline() -> str:
    """Chart 4 (P.06): 2026-2035 Physical AI & World Models Tech Roadmap."""
    W, H = 740, 224
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">2026–2035 物理AI与世界模型四大核心技术主线演进路线图</text>')

    years = ["2026", "2027–2028", "2029–2031", "2032–2035"]
    gx, gy, gw = 148, 40, 574
    cw = gw / len(years)
    for i, yr in enumerate(years):
        x = gx + i * cw
        parts.append(f'<rect x="{x:.1f}" y="{gy}" width="{cw:.1f}" height="18" fill="{C_NAVY}" stroke="#334155" stroke-width="0.6"/>')
        parts.append(f'<text x="{x+cw/2:.1f}" y="{gy+12}" text-anchor="middle" font-family="{MONO}" font-size="7.8" font-weight="700" fill="#F8FAFC">{yr}</text>')

    tracks = [
        ("世界模型引擎", C_US, [
            "Cosmos/Genie 3/V-JEPA 2起步",
            "物理守恒3D时空一致生成突破",
            "实时隐空间长程因果规划常态化",
            "通用物理直觉世界基础模型",
        ]),
        ("VLA与具身大脑", C_CN, [
            "Pi-0/Helix/OpenVLA灵巧操作",
            "WAM(世界动作模型)统一表征",
            "跨百种本体Zero-Shot迁移",
            "多机协同自主通用物理Agent",
        ]),
        ("多物理仿真底座", C_KR, [
            "Isaac Lab/Genesis刚柔耦合",
            "可微物理引擎自动反推参数",
            "光-力-热-触觉全模态仿真",
            "数字孪生零样本直出产线策略",
        ]),
        ("商业量产与国产链", C_EU, [
            "汽车/3C工厂千至万台试点",
            "特种高危+商业物流规模盈利",
            "BOM下探10万RMB级普及拐点",
            "家庭康养与泛工业百万台级生态",
        ]),
    ]
    ry = gy + 22
    for tname, col, cells in tracks:
        parts.append(f'<rect x="16" y="{ry}" width="128" height="34" rx="3" fill="#F8FAFC" stroke="{col}" stroke-width="1.2"/>')
        parts.append(f'<text x="80" y="{ry+20}" text-anchor="middle" font-family="{FONT}" font-size="7.9" font-weight="700" fill="{col}">{tname}</text>')
        for i, txt in enumerate(cells):
            cx = gx + i * cw + 3
            parts.append(f'<rect x="{cx:.1f}" y="{ry+2}" width="{cw-6:.1f}" height="30" rx="3" fill="{col}" fill-opacity="0.10" stroke="{col}" stroke-width="0.9"/>')
            parts.append(f'<text x="{cx+(cw-6)/2:.1f}" y="{ry+20}" text-anchor="middle" font-family="{FONT}" font-size="6.8" font-weight="700" fill="{C_NAVY}">{txt}</text>')
        ry += 38

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.3" fill="{C_MUTED}">周期规律：2026是“万台试点与资本向头部集中元年”，2027–2029将是世界模型与WAM软件栈从实验室走向规模ROI的黄金窗口。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_pai_salary_benchmarks() -> str:
    """Chart 5 (P.07): US / CN / KR Physical AI & World Models Compensation ($10K USD)."""
    W, H = 740, 246
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">2026 中美韩 物理AI与世界模型三大核心岗位族总包中位数（万美元/年，Nominal USD）</text>')

    lx = 466
    for lbl, col in [("美国 (含RSU/股权)", C_US), ("中国 (含校社溢价)", C_CN), ("韩国 (本土+BD均值)", C_KR)]:
        parts.append(f'<rect x="{lx}" y="12" width="10" height="10" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{lx+14}" y="20" font-family="{FONT}" font-size="7.2" font-weight="700" fill="{C_SLATE}">{lbl}</text>')
        lx += 92

    tracks = [
        ("岗位族1: 世界模型与WAM/VLA算法", [("应届", [19.5, 6.5, 6.0]), ("3-5年", [34.0, 13.5, 10.5]), ("资深/Lead", [56.0, 27.0, 18.5])]),
        ("岗位族2: 物理仿真与Sim2Real工程", [("应届", [17.5, 5.8, 5.6]), ("3-5年", [29.5, 12.0, 9.5]), ("资深/Lead", [48.0, 24.0, 17.0])]),
        ("岗位族3: 全身运控/触觉与端侧部署", [("应届", [16.5, 5.2, 6.2]), ("3-5年", [27.0, 10.5, 10.0]), ("资深/Lead", [44.0, 21.0, 17.5])]),
    ]

    pw, ph = 224, 172
    max_v = 66.0
    for idx, (tname, tiers) in enumerate(tracks):
        px = 16 + idx * 242
        py = 36
        parts.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')
        parts.append(f'<text x="{px+pw/2}" y="{py+16}" text-anchor="middle" font-family="{FONT}" font-size="8.0" font-weight="700" fill="{C_NAVY}">{tname}</text>')

        chart_y0 = py + 150
        chart_h = 110
        for gv in [15, 30, 45, 60]:
            gy = chart_y0 - (gv / max_v) * chart_h
            parts.append(f'<line x1="{px+16}" y1="{gy:.1f}" x2="{px+pw-10}" y2="{gy:.1f}" stroke="#E2E8F0" stroke-width="0.8" stroke-dasharray="2,2"/>')
            parts.append(f'<text x="{px+13}" y="{gy+3:.1f}" text-anchor="end" font-family="{MONO}" font-size="6.8" fill="{C_MUTED}">{gv}</text>')

        for tidx, (tlbl, vals) in enumerate(tiers):
            gx = px + 26 + tidx * 64
            for cidx, (val, col) in enumerate(zip(vals, [C_US, C_CN, C_KR])):
                bh = (val / max_v) * chart_h
                bx = gx + cidx * 15
                by = chart_y0 - bh
                parts.append(f'<rect x="{bx}" y="{by:.1f}" width="12" height="{bh:.1f}" rx="1.5" fill="{col}"/>')
                parts.append(f'<text x="{bx+6}" y="{by-3:.1f}" text-anchor="middle" font-family="{MONO}" font-size="6.2" font-weight="700" fill="{col}">{val:.0f}</text>')
            parts.append(f'<text x="{gx+20}" y="{chart_y0+13}" text-anchor="middle" font-family="{FONT}" font-size="7.3" font-weight="700" fill="{C_SLATE}">{tlbl}</text>')

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.3" fill="{C_MUTED}">数据锚点：Levels.fyi (2026) Figure AI/Tesla/Boston Dynamics/NVIDIA + 国内宇树/智元/银河通用校社招口径（汇率1 USD=7.2 CNY=1,400 KRW）。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_pai_comp_structure_ppp() -> str:
    """Chart 6 (P.08): Pay Structure Decomposition & Nominal USD vs After-Tax PPP Index."""
    W, H = 740, 226
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">物理AI工程师薪酬结构拆解（Base/奖金/股权）与税后购买力平价(PPP)校正</text>')

    parts.append(f'<rect x="16" y="34" width="366" height="162" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')
    parts.append(f'<text x="28" y="52" font-family="{FONT}" font-size="8.5" font-weight="700" fill="{C_NAVY}">典型3–5年骨干岗总包构成比例（%）</text>')

    legs = [("固定Base", "#334155"), ("绩效/签约奖金", "#0F766E"), ("RSU/独角兽股权", "#1D4ED8")]
    lx = 190
    for lbl, col in legs:
        parts.append(f'<rect x="{lx}" y="44" width="9" height="9" rx="1.5" fill="{col}"/>')
        parts.append(f'<text x="{lx+12}" y="52" font-family="{FONT}" font-size="6.9" fill="{C_SLATE}">{lbl}</text>')
        lx += 63

    rows = [
        ("美系独角兽 (PI/Figure)", 42, 8, 50),
        ("美系大厂 (NVIDIA/Tesla)", 38, 12, 50),
        ("中国具身龙头 (智元/银河)", 56, 22, 22),
        ("韩系财阀 (现代/三星本土)", 68, 28, 4),
    ]
    ry = 68
    bw_tot = 220
    for lbl, p_base, p_bon, p_eq in rows:
        parts.append(f'<text x="26" y="{ry+14}" font-family="{FONT}" font-size="7.4" font-weight="700" fill="{C_SLATE}">{lbl}</text>')
        x0 = 148
        w1 = bw_tot * p_base / 100.0
        w2 = bw_tot * p_bon / 100.0
        w3 = bw_tot * p_eq / 100.0
        parts.append(f'<rect x="{x0}" y="{ry+4}" width="{w1:.1f}" height="15" fill="#334155"/>')
        parts.append(f'<text x="{x0+w1/2:.1f}" y="{ry+14}" text-anchor="middle" font-family="{MONO}" font-size="6.8" fill="#FFFFFF">{p_base}%</text>')
        parts.append(f'<rect x="{x0+w1:.1f}" y="{ry+4}" width="{w2:.1f}" height="15" fill="#0F766E"/>')
        if p_bon >= 10:
            parts.append(f'<text x="{x0+w1+w2/2:.1f}" y="{ry+14}" text-anchor="middle" font-family="{MONO}" font-size="6.8" fill="#FFFFFF">{p_bon}%</text>')
        parts.append(f'<rect x="{x0+w1+w2:.1f}" y="{ry+4}" width="{w3:.1f}" height="15" fill="#1D4ED8"/>')
        if p_eq >= 10:
            parts.append(f'<text x="{x0+w1+w2+w3/2:.1f}" y="{ry+14}" text-anchor="middle" font-family="{MONO}" font-size="6.8" fill="#FFFFFF">{p_eq}%</text>')
        ry += 30

    parts.append(f'<rect x="396" y="34" width="328" height="162" rx="5" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>')
    parts.append(f'<text x="410" y="52" font-family="{FONT}" font-size="8.5" font-weight="700" fill="{C_NAVY}">3–5年骨干名义美元 vs 税后PPP真实购买力</text>')

    cities = [
        ("硅谷/波士顿 (美系核心)", 100, 100, C_US),
        ("深圳/上海 (国内具身龙头)", 40, 71, C_CN),
        ("首尔/板桥 (韩系机器人)", 32, 46, C_KR),
    ]
    cy = 72
    for cname, nom, ppp, col in cities:
        parts.append(f'<text x="408" y="{cy+10}" font-family="{FONT}" font-size="7.4" font-weight="700" fill="{C_SLATE}">{cname}</text>')
        nw = 136 * nom / 100.0
        pw = 136 * ppp / 100.0
        parts.append(f'<rect x="526" y="{cy}" width="{nw:.1f}" height="9" rx="1.5" fill="#94A3B8"/>')
        parts.append(f'<text x="{526+nw+5:.1f}" y="{cy+8}" font-family="{MONO}" font-size="6.8" fill="#475569">名义 {nom}</text>')
        parts.append(f'<rect x="526" y="{cy+12}" width="{pw:.1f}" height="10" rx="1.5" fill="{col}"/>')
        parts.append(f'<text x="{526+pw+5:.1f}" y="{cy+20}" font-family="{MONO}" font-size="7.2" font-weight="700" fill="{col}">PPP {ppp}</text>')
        cy += 40

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.3" fill="{C_MUTED}">PPP说明：硅谷扣除约38%税负与高昂住房后作为基准100；深圳/上海具身核心骨干叠加低税负与生活成本，实际购买力可达硅谷约71%。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_global_pai_labs_heatmap() -> str:
    """Chart 7 (P.10): Global Top 12 Physical AI & World Models Labs 5-Dimension Heatmap."""
    W, H = 740, 286
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">全球十二大 物理AI与世界模型顶尖名校实验室五维评估热力图（0–10分）</text>')

    cols = ["世界模型/空间", "VLA与灵巧操作", "RL与Sim2Real", "动力学与运控", "产业转化与ROI"]
    labs = [
        ("US", "Stanford (SAIL / SVLL / Finn)", [9.9, 10.0, 9.6, 9.2, 9.8]),
      ("US", "UC Berkeley (BAIR / Levine)", [9.4, 9.9, 10.0, 9.3, 9.7]),
      ("US", "CMU RI (Pathak / Gupta / Shi)", [9.5, 9.7, 9.8, 9.9, 9.6]),
      ("US", "MIT CSAIL (Tedrake / Agrawal)", [9.2, 9.4, 9.7, 10.0, 9.5]),
      ("US", "NYU CDS (LeCun / Pinto / Xie)", [10.0, 9.3, 9.4, 8.6, 9.5]),
      ("US", "UCSD / Gatech / UT Austin", [9.1, 9.5, 9.6, 9.3, 9.3]),
      ("EU", "ETH Zürich (RSL / ASL / CVG)", [9.4, 9.0, 9.8, 10.0, 9.8]),
      ("EU", "MPI-IS Tübingen / 剑桥Wayve", [9.6, 9.1, 9.5, 9.4, 9.3]),
      ("KR", "KAIST (RIT / HUBO / Shin)", [9.0, 9.1, 9.3, 9.8, 9.8]),
      ("KR", "SNU 首尔大 (机器人与触觉)", [8.8, 9.0, 9.1, 9.4, 9.4]),
      ("CN", "清华 / 北大 (陈建宇/王鹤等)", [9.5, 9.7, 9.6, 9.5, 9.7]),
      ("CN", "上交 / 南科大 AIM 协同", [9.0, 9.3, 9.4, 9.4, 9.6]),
    ]

    x0, y0 = 248, 46
    cw, rh = 94, 18.5

    for j, c in enumerate(cols):
        parts.append(f'<text x="{x0 + j*cw + cw/2}" y="{y0-8}" text-anchor="middle" font-family="{FONT}" font-size="7.6" font-weight="700" fill="{C_NAVY}">{c}</text>')

    def cell_color(v: float) -> tuple[str, str]:
        if v >= 9.7:
            return "#0B132B", "#FFFFFF"
        if v >= 9.3:
            return "#1D4ED8", "#FFFFFF"
        if v >= 8.9:
            return "#DBEAFE", "#1E3A8A"
        return "#F1F5F9", "#334155"

    reg_col = {"US": C_US, "KR": C_KR, "CN": C_CN, "EU": C_EU}
    for i, (reg, name, scores) in enumerate(labs):
        ry = y0 + i * rh
        parts.append(f'<rect x="16" y="{ry+2}" width="22" height="13.5" rx="2" fill="{reg_col[reg]}"/>')
        parts.append(f'<text x="27" y="{ry+11.5}" text-anchor="middle" font-family="{MONO}" font-size="6.8" font-weight="700" fill="#FFFFFF">{reg}</text>')
        parts.append(f'<text x="44" y="{ry+12}" font-family="{FONT}" font-size="7.5" font-weight="700" fill="{C_SLATE}">{name}</text>')
        for j, sc in enumerate(scores):
            bg, fg = cell_color(sc)
            cx = x0 + j * cw + 3
            parts.append(f'<rect x="{cx}" y="{ry+1.5}" width="{cw-6}" height="{rh-3.5}" rx="3" fill="{bg}"/>')
            parts.append(f'<text x="{cx + (cw-6)/2}" y="{ry+11.5}" text-anchor="middle" font-family="{MONO}" font-size="7.5" font-weight="700" fill="{fg}">{sc:.1f}</text>')

    parts.append(f'<text x="16" y="{H-7}" font-family="{FONT}" font-size="7.3" fill="{C_MUTED}">选校坐标：Stanford/Berkeley/NYU统领VLA与JEPA世界模型；CMU/MIT/ETH统领运控与Sim2Real；清华/北大具身产学孵化极强。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_pai_self_study_tree() -> str:
    """Chart 8 (P.13): Four-Layer Physical AI & World Models Open-Source Self-Study Tree."""
    W, H = 740, 236
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">物理AI与世界模型四层硬核自学与开源工具树（从GPU仿真到低成本真机闭环）</text>')

    cols = [
        ("L1 GPU物理仿真引擎", "零真机启动 · 并行试错", "MuJoCo / MuJoCo MJX\nGenesis-Embodied-AI\nNVIDIA Isaac Lab / Drake", "百万步PPO/SAC策略训练", "#F0FDFA", C_KR, 16),
        ("L2 世界模型与MBRL", "核心算法壁垒 · 脑内推演", "danijar/dreamerv3\nnicklashansen/tdmpc2\nMeta V-JEPA 2 / DINO-WM", "隐空间滚转规划Benchmark", "#EFF6FF", C_US, 195),
        ("L3 模仿学习与VLA大脑", "具身大厂高频考察点", "huggingface/lerobot\nopenpi (Pi-0) / OpenVLA\nDiffusion Policy / ACT", "真机/仿真微调策略PR", "#FFF7ED", C_CN, 374),
        ("L4 端侧部署与低成本真机", "闭环验证 · 简历降维打击", "SO-ARM100 (~$200)\nUnitree Go2/G1 SDK\nTensorRT / ONNX / ROS2", "完整Sim2Real视频与代码", "#F5F3FF", C_EU, 553),
    ]
    for title, sub, repos, out, bg, col, x in cols:
        parts.append(f'<rect x="{x}" y="36" width="171" height="132" rx="5" fill="{bg}" stroke="{col}" stroke-width="1.4"/>')
        parts.append(f'<text x="{x+85.5}" y="54" text-anchor="middle" font-family="{FONT}" font-size="8.1" font-weight="700" fill="{col}">{title}</text>')
        parts.append(f'<text x="{x+85.5}" y="67" text-anchor="middle" font-family="{FONT}" font-size="6.8" font-weight="700" fill="{C_MUTED}">{sub}</text>')
        parts.append(f'<line x1="{x+10}" y1="73" x2="{x+161}" y2="73" stroke="{col}" stroke-width="0.6" stroke-opacity="0.4"/>')
        ry = 87
        for line in repos.split("\n"):
            parts.append(f'<text x="{x+10}" y="{ry}" font-family="{MONO}" font-size="6.8" font-weight="700" fill="{C_NAVY}">• {line}</text>')
            ry += 14
        parts.append(f'<rect x="{x+8}" y="134" width="155" height="27" rx="3" fill="#FFFFFF" stroke="{col}" stroke-width="0.9"/>')
        parts.append(f'<text x="{x+85.5}" y="151" text-anchor="middle" font-family="{FONT}" font-size="7.0" font-weight="700" fill="{col}">产出: {out}</text>')

    parts.append(f'<rect x="16" y="180" width="708" height="32" rx="4" fill="{C_NAVY}"/>')
    parts.append(f'<text x="370" y="200" text-anchor="middle" font-family="{FONT}" font-size="7.8" font-weight="700" fill="#F8FAFC">黄金组合策略：以“L1(Isaac Lab/Genesis) + L2(TD-MPC2/V-JEPA)”构建世界模型内核，再用“L3+L4(LeRobot+SO-ARM100)”打通真机闭环</text>')
    parts.append(f'<text x="16" y="{H-7}" font-family="{FONT}" font-size="7.3" fill="{C_MUTED}">避坑提示：不要一上来就盲买昂贵人形整机——先在MuJoCo MJX/Genesis跑通控制律，再用千元级SO-ARM100机械臂完成真机验证。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_sustech_pai_gantt() -> str:
    """Chart 9 (P.14): 30-Month SUSTech AIM Physical AI & World Models Tactical Gantt."""
    W, H = 740, 236
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">南科大自动化(AIM) 30个月（大二下→大四下）物理AI与世界模型作战甘特图</text>')

    sems = ["大二下", "大二暑", "大三上", "大三下", "大三暑", "大四上", "大四下"]
    gx, gy, gw = 174, 42, 548
    sw = gw / len(sems)

    for i, s in enumerate(sems):
        sx = gx + i * sw
        parts.append(f'<rect x="{sx:.1f}" y="{gy}" width="{sw:.1f}" height="18" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="0.8"/>')
        parts.append(f'<text x="{sx+sw/2:.1f}" y="{gy+12}" text-anchor="middle" font-family="{FONT}" font-size="7.8" font-weight="700" fill="{C_NAVY}">{s}</text>')

    lanes = [
        ("跨修硬核课基石", C_US, [
            (0, 1.8, "最优化+现代控制+CS285"),
            (1.8, 3.6, "MIT 6.8200 + CS224R + DL"),
            (3.6, 5.5, "CSE并行系统 + 三维视觉"),
            (5.5, 7.0, "毕业设计(WAM/Sim2Real)"),
        ]),
        ("仿真与世界模型线", C_KR, [
            (0.2, 2.0, "MuJoCo/MJX + Genesis RL"),
            (2.0, 4.2, "TD-MPC2 / Dreamer / V-JEPA"),
            (4.2, 6.2, "Isaac Lab + Cosmos闭环"),
        ]),
        ("VLA与真机部署线", C_CN, [
            (1.0, 2.8, "SO-ARM100 + LeRobot遥操"),
            (2.8, 4.8, "Pi-0/OpenVLA + TensorRT"),
            (4.8, 7.0, "G1/双臂 Sim2Real 实机投稿"),
        ]),
        ("科研实习与升学跃迁", C_EU, [
            (0.8, 2.2, "进AIM/CSE具身实验室"),
            (2.6, 4.0, "南山具身企业核心实习"),
            (4.0, 5.3, "美欧/KAIST暑研"),
            (5.3, 7.0, "PhD/MS/独角兽收割"),
        ]),
    ]

    ry = gy + 22
    for lname, col, bars in lanes:
        parts.append(f'<rect x="16" y="{ry}" width="708" height="34" fill="#FAFAFA" stroke="#E2E8F0" stroke-width="0.8"/>')
        parts.append(f'<text x="24" y="{ry+20}" font-family="{FONT}" font-size="7.9" font-weight="700" fill="{col}">{lname}</text>')
        for s_idx, e_idx, btxt in bars:
            bx = gx + s_idx * sw + 2
            bw = (e_idx - s_idx) * sw - 4
            parts.append(f'<rect x="{bx:.1f}" y="{ry+6}" width="{bw:.1f}" height="22" rx="3" fill="{col}" fill-opacity="0.15" stroke="{col}" stroke-width="1.1"/>')
            parts.append(f'<text x="{bx+bw/2:.1f}" y="{ry+20}" text-anchor="middle" font-family="{FONT}" font-size="6.8" font-weight="700" fill="{C_NAVY}">{btxt}</text>')
        ry += 38

    parts.append(f'<text x="16" y="{H-7}" font-family="{FONT}" font-size="7.3" fill="{C_MUTED}">执行铁律：坚持“周五微交付协议”（每周五产出可运行仿真视频、真机Rollout或GitHub代码），用硬核实证Artifact打动海外PI与独角兽CTO。</text>')
    parts.append('</svg>')
    return "\n".join(parts)
