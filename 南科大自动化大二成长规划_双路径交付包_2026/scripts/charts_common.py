# -*- coding: utf-8 -*-
"""
Pure-vector SVG charts for SUSTech AIM Sophomore Dual-Track Growth Plans (Path A & Path B).
"""
import math


def _svg_wrap(w: int, h: int, inner: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="100%" style="display:block;font-family:\'Noto Sans CJK SC\',\'Noto Sans\',sans-serif;">'
        f'{inner}</svg>'
    )


def svg_gantt_path_a() -> str:
    """30-month Gantt chart for Path A: Industrial & Special Physical AI Closed-Loop."""
    w, h = 720, 212
    phases = [
        ("阶段1: 控制与C++筑基", 0.0, 6.0, "#0B132B", "大二下: Linux/C++/Eigen/DR_CAN/ROS2/Pinocchio + L1阻抗小车"),
        ("阶段2: 进组与GPU仿真", 4.5, 11.5, "#1D4ED8", "大二暑–大三上: 进AIM/ACT组 + Isaac Lab/legged_gym + L2轮足Sim2Real"),
        ("阶段3: 视触觉与VLA闭环", 10.5, 18.0, "#D95D24", "大三下: LeRobot/openpi + 六维力阻抗融合 + L3柔性装配闭环"),
        ("阶段4: 南山实战/特种旗舰", 16.5, 24.0, "#0F766E", "大三暑–大四上: 逐际/众擎/大疆实习 或 ETH/CMU暑研 + L4巡检/数据工厂"),
        ("阶段5: 顶会/申校/秋招收割", 22.0, 30.0, "#6D28D9", "大四上下: ICRA/IROS/CoRL投稿 + 视频Portfolio + 全奖硕博/龙头SP Offer"),
    ]
    x0, x1 = 148, 704
    span = x1 - x0
    parts = [
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#F8FAFC" stroke="#E2E8F0"/>',
        '<text x="14" y="19" font-size="10.5" font-weight="800" fill="#0B132B">路径A · 大二到大四 30个月“工业与特种物理AI闭环”攻坚甘特图（2026.12 – 2029.06）</text>',
    ]
    ticks = [(0, "大二寒(M0)"), (6, "大二暑(M6)"), (12, "大三寒(M12)"), (18, "大三暑(M18)"), (24, "大四寒(M24)"), (30, "毕业(M30)")]
    for m, lbl in ticks:
        tx = x0 + span * (m / 30.0)
        parts.append(f'<line x1="{tx:.1f}" y1="30" x2="{tx:.1f}" y2="{h-18}" stroke="#CBD5E1" stroke-dasharray="3,3"/>')
        parts.append(f'<text x="{tx:.1f}" y="{h-6}" text-anchor="middle" font-size="8.2" fill="#64748B">{lbl}</text>')

    y = 36
    row_h = 31
    for name, s, e, col, desc in phases:
        bx = x0 + span * (s / 30.0)
        bw = span * ((e - s) / 30.0)
        parts.append(f'<text x="12" y="{y+13}" font-size="8.8" font-weight="700" fill="#1E293B">{name}</text>')
        parts.append(f'<rect x="{bx:.1f}" y="{y}" width="{bw:.1f}" height="20" rx="4" fill="{col}" opacity="0.92"/>')
        if bx + bw > 520:
            parts.append(f'<text x="{bx-6:.1f}" y="{y+13}" text-anchor="end" font-size="7.7" fill="#334155" font-weight="600">{desc}</text>')
        else:
            parts.append(f'<text x="{bx+bw+6:.1f}" y="{y+13}" font-size="7.7" fill="#334155" font-weight="600">{desc}</text>')
        y += row_h

    return _svg_wrap(w, h, "".join(parts))


def svg_gantt_path_b() -> str:
    """30-month Gantt chart for Path B: Physical AI & World Models Frontier Research."""
    w, h = 720, 212
    phases = [
        ("阶段1: 控制×PyTorch×MJX", 0.0, 6.0, "#0B132B", "大二下: MIT 6.8200 + NYU DL + MuJoCo/Genesis + L1 Sim2Sim基准"),
        ("阶段2: RL双壁与世界模型", 4.5, 11.5, "#1D4ED8", "大二暑–大三上: CS285/CS224R + 进校内具身组 + L2 TD-MPC2规划"),
        ("阶段3: VLA微调与真机闭环", 10.5, 18.0, "#6D28D9", "大三下: SO-ARM100 + LeRobot/OpenVLA/π₀ + L3泛化微调与消融"),
        ("阶段4: 暑研/WAM数据引擎", 16.5, 24.0, "#0F766E", "大三暑–大四上: 美欧韩名校暑研/银河通用实习 + L4 Cosmos合成数据"),
        ("阶段5: 顶会一作与全奖PhD", 22.0, 30.0, "#D95D24", "大四上下: CoRL/RSS/NeurIPS/ICLR一作 + 12大名校全奖PhD/清北直博"),
    ]
    x0, x1 = 148, 704
    span = x1 - x0
    parts = [
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#F8FAFC" stroke="#E2E8F0"/>',
        '<text x="14" y="19" font-size="10.5" font-weight="800" fill="#0B132B">路径B · 大二到大四 30个月“物理AI与世界模型”科研算法甘特图（2026.12 – 2029.06）</text>',
    ]
    ticks = [(0, "大二寒(M0)"), (6, "大二暑(M6)"), (12, "大三寒(M12)"), (18, "大三暑(M18)"), (24, "大四寒(M24)"), (30, "毕业(M30)")]
    for m, lbl in ticks:
        tx = x0 + span * (m / 30.0)
        parts.append(f'<line x1="{tx:.1f}" y1="30" x2="{tx:.1f}" y2="{h-18}" stroke="#CBD5E1" stroke-dasharray="3,3"/>')
        parts.append(f'<text x="{tx:.1f}" y="{h-6}" text-anchor="middle" font-size="8.2" fill="#64748B">{lbl}</text>')

    y = 36
    row_h = 31
    for name, s, e, col, desc in phases:
        bx = x0 + span * (s / 30.0)
        bw = span * ((e - s) / 30.0)
        parts.append(f'<text x="12" y="{y+13}" font-size="8.8" font-weight="700" fill="#1E293B">{name}</text>')
        parts.append(f'<rect x="{bx:.1f}" y="{y}" width="{bw:.1f}" height="20" rx="4" fill="{col}" opacity="0.92"/>')
        if bx + bw > 520:
            parts.append(f'<text x="{bx-6:.1f}" y="{y+13}" text-anchor="end" font-size="7.7" fill="#334155" font-weight="600">{desc}</text>')
        else:
            parts.append(f'<text x="{bx+bw+6:.1f}" y="{y+13}" font-size="7.7" fill="#334155" font-weight="600">{desc}</text>')
        y += row_h

    return _svg_wrap(w, h, "".join(parts))


def svg_skill_tree_path_a() -> str:
    """4-layer engineering skill tree for Path A."""
    w, h = 720, 198
    layers = [
        ("L3 端侧闭环与工业落地", "#D95D24", [
            ("WAM/VLA微调", "GR00T 2 · openpi · LeRobot"),
            ("端侧实时加速", "Jetson Thor · TensorRT FP8"),
            ("特种感知与合规", "FAST-LIO2 · ATEX · ISO洁净"),
        ]),
        ("L2 仿真与手眼力触融合", "#1D4ED8", [
            ("GPU并行Sim2Real", "Isaac Lab · legged_gym · MJX"),
            ("视触觉与六维力", "GelSight · 滑移检测 · 阻抗环"),
            ("失败回流飞轮", "Shadow Buffer · 域随机化DR"),
        ]),
        ("L1 机器人动力学与实时控制", "#0F766E", [
            ("刚体动力学求解", "Pinocchio · MIT 6.8210"),
            ("高频力控与安全", "1kHz导纳/MPC · CBF障碍函数"),
            ("工业总线与中间件", "ROS2 Control · EtherCAT/CAN-FD"),
        ]),
        ("L0 大二小白地基 (前3个月)", "#0B132B", [
            ("系统与工程工具", "Ubuntu · Git · CMake · Docker"),
            ("双语硬核编程", "现代C++17/Eigen · Python/PyTorch"),
            ("自动化数学底座", "线代/微积分 · 自控/现控(DR_CAN)"),
        ]),
    ]
    parts = [
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#F8FAFC" stroke="#E2E8F0"/>',
        '<text x="14" y="18" font-size="10.2" font-weight="800" fill="#0B132B">路径A · 工业与特种物理AI闭环四层工程技能树（自底向上逐层打通）</text>',
    ]
    y = 26
    for lname, col, boxes in layers:
        parts.append(f'<rect x="12" y="{y}" width="136" height="36" rx="4" fill="{col}"/>')
        parts.append(f'<text x="80" y="{y+21}" text-anchor="middle" font-size="8.6" font-weight="700" fill="#FFFFFF">{lname}</text>')
        bx = 158
        bw = 176
        for title, sub in boxes:
            parts.append(f'<rect x="{bx}" y="{y}" width="{bw}" height="36" rx="4" fill="#FFFFFF" stroke="{col}" stroke-width="1.2"/>')
            parts.append(f'<text x="{bx+8}" y="{y+14}" font-size="8.4" font-weight="700" fill="#0B132B">{title}</text>')
            parts.append(f'<text x="{bx+8}" y="{y+28}" font-size="7.3" fill="#475569">{sub}</text>')
            bx += bw + 8
        y += 42
    return _svg_wrap(w, h, "".join(parts))


def svg_skill_tree_path_b() -> str:
    """4-layer world model & algorithm skill tree for Path B."""
    w, h = 720, 198
    layers = [
        ("L3 前沿世界模型与WAM", "#6D28D9", [
            ("隐空间世界模型", "JEPA · V-JEPA 2 · DreamerV3"),
            ("交互视频/3D生成", "NVIDIA Cosmos · Genie · 3DGS"),
            ("通用具身大脑VLA", "π₀ / OpenPi · OpenVLA · Helix"),
        ]),
        ("L2 深度RL与GPU多物理仿真", "#1D4ED8", [
            ("深度强化学习双壁", "CS285 · CS224R · PPO/SAC/MBRL"),
            ("可微与万倍仿真", "MuJoCo MJX · Genesis · Isaac Lab"),
            ("低成本真机评测", "LeRobot · SO-ARM100 · HF Hub"),
        ]),
        ("L1 深度学习表征与控制接口", "#0F766E", [
            ("视觉与生成模型", "CS231n · Diffusion · Flow Matching"),
            ("经典动力学与优化", "MIT 6.8200 · Drake · LQR/MPC"),
            ("科研实验工程化", "WandB消融 · 顶会LaTeX · 复现"),
        ]),
        ("L0 大二小白地基 (前3个月)", "#0B132B", [
            ("AI编程与算力环境", "Linux/WSL2 · PyTorch/JAX · Git"),
            ("核心数学直觉", "矩阵微积分 · 概率论 · 最优化"),
            ("机器人学入门", "Modern Robotics · SE(3) · Python"),
        ]),
    ]
    parts = [
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#F8FAFC" stroke="#E2E8F0"/>',
        '<text x="14" y="18" font-size="10.2" font-weight="800" fill="#0B132B">路径B · 物理AI与世界模型四层科研算法技能树（自底向上逐层通关）</text>',
    ]
    y = 26
    for lname, col, boxes in layers:
        parts.append(f'<rect x="12" y="{y}" width="136" height="36" rx="4" fill="{col}"/>')
        parts.append(f'<text x="80" y="{y+21}" text-anchor="middle" font-size="8.6" font-weight="700" fill="#FFFFFF">{lname}</text>')
        bx = 158
        bw = 176
        for title, sub in boxes:
            parts.append(f'<rect x="{bx}" y="{y}" width="{bw}" height="36" rx="4" fill="#FFFFFF" stroke="{col}" stroke-width="1.2"/>')
            parts.append(f'<text x="{bx+8}" y="{y+14}" font-size="8.4" font-weight="700" fill="#0B132B">{title}</text>')
            parts.append(f'<text x="{bx+8}" y="{y+28}" font-size="7.3" fill="#475569">{sub}</text>')
            bx += bw + 8
        y += 42
    return _svg_wrap(w, h, "".join(parts))


def svg_project_ladder(mode: str = "path_a") -> str:
    """Progressive L1 -> L4 project ramp chart."""
    w, h = 720, 152
    if mode == "path_a":
        title = "路径A · L1→L4 从易到难项目爬坡曲线（硬件门槛 vs 工程闭环深度 vs 简历杀伤力）"
        nodes = [
            ("L1 入门筑基", "大二下 · ¥0–500", "C++ 1kHz 机械臂\n阻抗柔顺控制闭环", "#0F766E", 104),
            ("L2 进阶实战", "大三上 · 单卡4090", "Isaac Lab 轮足/四足\n抗扰动零样本Sim2Real", "#1D4ED8", 80),
            ("L3 硬核攻坚", "大三下 · 千元臂/实验室", "视触觉+六维力混合\nVLA柔性装配闭环", "#D95D24", 56),
            ("L4 旗舰闭环", "大三暑–大四 · 真机/集群", "无GPS FAST-LIO2巡检\n或 失败回流数据工厂", "#0B132B", 34),
        ]
    else:
        title = "路径B · L1→L4 从易到难算法科研爬坡曲线（算力门槛 vs 模型创新度 vs 顶会/套磁转化力）"
        nodes = [
            ("L1 入门筑基", "大二下 · 零真机/Colab", "Genesis×MJX 接触动力学\nSim2Sim 基准与DR消融", "#0F766E", 104),
            ("L2 世界模型核", "大三上 · 单卡4090", "TD-MPC2 隐空间规划\n样本效率与不确定性评估", "#1D4ED8", 80),
            ("L3 真机泛化", "大三下 · SO-ARM100", "LeRobot+OpenVLA/π₀\n千元真机LoRA泛化微调", "#6D28D9", 56),
            ("L4 旗舰杀手锏", "大三暑–大四 · 科研级", "Cosmos视频世界模型\n合成数据引擎闭环", "#0B132B", 34),
        ]

    parts = [
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#F8FAFC" stroke="#E2E8F0"/>',
        f'<text x="14" y="18" font-size="10" font-weight="800" fill="#0B132B">{title}</text>',
    ]
    xs = [95, 270, 445, 620]
    ys = [108, 86, 64, 42]
    # connecting ramp line
    pts = " ".join(f"{x},{y+16}" for x, y in zip(xs, ys))
    parts.append(f'<polyline points="{pts}" fill="none" stroke="#94A3B8" stroke-width="2.2" stroke-dasharray="5,4"/>')

    for i, ((lvl, meta, desc, col, _), x, y) in enumerate(zip(nodes, xs, ys)):
        bw, bh = 154, 54
        bx = x - bw / 2
        by = y - 10
        parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw}" height="{bh}" rx="5" fill="#FFFFFF" stroke="{col}" stroke-width="1.6"/>')
        parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw}" height="16" rx="4" fill="{col}"/>')
        parts.append(f'<text x="{bx+7:.1f}" y="{by+11.5:.1f}" font-size="8" font-weight="700" fill="#FFFFFF">{lvl}</text>')
        parts.append(f'<text x="{bx+bw-6:.1f}" y="{by+11.5:.1f}" text-anchor="end" font-size="6.9" fill="#E2E8F0">{meta}</text>')
        lines = desc.split("\n")
        parts.append(f'<text x="{bx+8:.1f}" y="{by+30:.1f}" font-size="8" font-weight="700" fill="#0B132B">{lines[0]}</text>')
        parts.append(f'<text x="{bx+8:.1f}" y="{by+44:.1f}" font-size="7.6" fill="#475569">{lines[1]}</text>')
    return _svg_wrap(w, h, "".join(parts))


def svg_career_comp_trajectory(mode: str = "path_a") -> str:
    """2026-2035 10-year career & compensation trajectory (USD $10k equivalent)."""
    w, h = 720, 178
    years = ["2026\n大二", "2028\n大四/申研", "2030\n硕博/初阶", "2032\n资深骨干", "2035\n架构师/Lead"]
    if mode == "path_a":
        title = "路径A · 2026–2035 十年职业与年化总包跃迁曲线（万美元口径 · 1 USD ≈ 7.2 RMB）"
        us = [0, 5, 17.5, 29.0, 48.0]
        cn = [0, 3.5, 6.2, 12.0, 24.5]
        kr = [0, 3.0, 6.0, 9.5, 16.8]
        role_note = "US: Figure/BD/ANYbotics · CN: 逐际/众擎/大疆/华为 · KR: 现代/三星"
    else:
        title = "路径B · 2026–2035 十年职业与年化总包跃迁曲线（万美元口径 · 1 USD ≈ 7.2 RMB）"
        us = [0, 5.2, 19.5, 34.0, 56.0]
        cn = [0, 3.8, 6.5, 13.5, 27.0]
        kr = [0, 3.2, 6.0, 10.5, 18.5]
        role_note = "US: PI/Skild/NVIDIA/World Labs · CN: 银河通用/智元/宇树/字节 · KR: KAIST→BD"

    x0, x1, y0, y1 = 56, 684, 34, 144
    max_v = 60.0
    parts = [
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#F8FAFC" stroke="#E2E8F0"/>',
        f'<text x="14" y="18" font-size="10" font-weight="800" fill="#0B132B">{title}</text>',
    ]
    for gv in [0, 15, 30, 45, 60]:
        gy = y1 - (gv / max_v) * (y1 - y0)
        parts.append(f'<line x1="{x0}" y1="{gy:.1f}" x2="{x1}" y2="{gy:.1f}" stroke="#E2E8F0"/>')
        parts.append(f'<text x="{x0-8}" y="{gy+3:.1f}" text-anchor="end" font-size="7.8" fill="#64748B">${gv}万</text>')

    xs = [x0 + i * (x1 - x0) / (len(years) - 1) for i in range(len(years))]
    for x, yr in zip(xs, years):
        l1, l2 = yr.split("\n")
        parts.append(f'<text x="{x:.1f}" y="{y1+12}" text-anchor="middle" font-size="7.8" font-weight="700" fill="#1E293B">{l1}</text>')
        parts.append(f'<text x="{x:.1f}" y="{y1+22}" text-anchor="middle" font-size="7.2" fill="#64748B">{l2}</text>')

    def draw_series(vals, col, lbl_offset_y=-7):
        pts = []
        for x, v in zip(xs, vals):
            py = y1 - (v / max_v) * (y1 - y0)
            pts.append((x, py, v))
        pstr = " ".join(f"{x:.1f},{py:.1f}" for x, py, _ in pts)
        parts.append(f'<polyline points="{pstr}" fill="none" stroke="{col}" stroke-width="2.4"/>')
        for idx, (x, py, v) in enumerate(pts):
            parts.append(f'<circle cx="{x:.1f}" cy="{py:.1f}" r="3.6" fill="{col}" stroke="#FFFFFF" stroke-width="1.2"/>')
            if idx >= 2:
                parts.append(f'<text x="{x:.1f}" y="{py+lbl_offset_y:.1f}" text-anchor="middle" font-size="7.6" font-weight="700" fill="{col}">${v:.1f}万</text>')

    draw_series(us, "#1D4ED8", -7)
    draw_series(cn, "#D95D24", -7)
    draw_series(kr, "#0F766E", 11)

    # Legend
    parts.append('<rect x="66" y="34" width="10" height="4" fill="#1D4ED8"/><text x="80" y="39" font-size="7.6" font-weight="700" fill="#1D4ED8">美国(US 含RSU/股权)</text>')
    parts.append('<rect x="196" y="34" width="10" height="4" fill="#D95D24"/><text x="210" y="39" font-size="7.6" font-weight="700" fill="#D95D24">中国(CN 高PPP含期权)</text>')
    parts.append('<rect x="328" y="34" width="10" height="4" fill="#0F766E"/><text x="342" y="39" font-size="7.6" font-weight="700" fill="#0F766E">韩国(KR 含绩效)</text>')
    parts.append(f'<text x="684" y="39" text-anchor="end" font-size="7.2" fill="#475569">{role_note}</text>')
    return _svg_wrap(w, h, "".join(parts))


def svg_radar_comparison() -> str:
    """6-axis radar chart comparing Path A vs Path B."""
    w, h = 720, 214
    cx, cy, r = 215, 120, 66
    axes = [
        "1kHz力控与机电深度",
        "世界模型与算法创新",
        "顶会科研与申博权重",
        "全球薪酬与股权上限",
        "深圳湾区产业直通度",
        "工业合规与特种壁垒",
    ]
    # Scores out of 10
    score_a = [9.8, 7.2, 7.8, 8.6, 9.8, 9.7]
    score_b = [7.4, 9.9, 9.8, 9.7, 8.6, 6.8]

    parts = [
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#F8FAFC" stroke="#E2E8F0"/>',
        '<text x="14" y="18" font-size="10.2" font-weight="800" fill="#0B132B">路径A（工业特种闭环）vs 路径B（世界模型前沿算法）六维特征雷达对比</text>',
    ]

    # Grid rings
    for frac in [0.25, 0.5, 0.75, 1.0]:
        ring_pts = []
        for i in range(6):
            ang = -math.pi / 2 + i * math.pi / 3
            ring_pts.append(f"{cx + r*frac*math.cos(ang):.1f},{cy + r*frac*math.sin(ang):.1f}")
        parts.append(f'<polygon points="{" ".join(ring_pts)}" fill="none" stroke="#CBD5E1" stroke-width="0.9"/>')

    # Axes lines & labels
    for i, name in enumerate(axes):
        ang = -math.pi / 2 + i * math.pi / 3
        ex = cx + r * math.cos(ang)
        ey = cy + r * math.sin(ang)
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="#CBD5E1" stroke-width="0.9"/>')
        lx = cx + (r + 16) * math.cos(ang)
        ly = cy + (r + 14) * math.sin(ang)
        anchor = "middle"
        if math.cos(ang) > 0.25:
            anchor = "start"
        elif math.cos(ang) < -0.25:
            anchor = "end"
        parts.append(f'<text x="{lx:.1f}" y="{ly+3:.1f}" text-anchor="{anchor}" font-size="7.9" font-weight="700" fill="#1E293B">{name}</text>')

    def poly(scores, stroke, fill):
        pts = []
        for i, s in enumerate(scores):
            ang = -math.pi / 2 + i * math.pi / 3
            rr = r * (s / 10.0)
            pts.append(f"{cx + rr*math.cos(ang):.1f},{cy + rr*math.sin(ang):.1f}")
        parts.append(f'<polygon points="{" ".join(pts)}" fill="{fill}" fill-opacity="0.22" stroke="{stroke}" stroke-width="2.2"/>')
        for p in pts:
            px, py = p.split(",")
            parts.append(f'<circle cx="{px}" cy="{py}" r="3" fill="{stroke}"/>')

    poly(score_a, "#D95D24", "#D95D24")
    poly(score_b, "#6D28D9", "#6D28D9")

    # Right-side summary legend box
    rx = 418
    parts.append(f'<rect x="{rx}" y="30" width="286" height="166" rx="5" fill="#FFFFFF" stroke="#E2E8F0"/>')
    parts.append(f'<rect x="{rx+12}" y="42" width="12" height="12" rx="2" fill="#D95D24"/>')
    parts.append(f'<text x="{rx+30}" y="52" font-size="9" font-weight="800" fill="#D95D24">路径A：工业与特种物理AI闭环全栈</text>')
    parts.append(f'<text x="{rx+14}" y="68" font-size="7.6" fill="#334155">• 优势：机电/1kHz力控/特种SLAM/工业合规壁垒极深</text>')
    parts.append(f'<text x="{rx+14}" y="81" font-size="7.6" fill="#334155">• 护城河：物理约束+防爆/洁净认证+深圳15km量产红利</text>')
    parts.append(f'<text x="{rx+14}" y="94" font-size="7.6" fill="#334155">• 适配画像：热爱调硬件、抠实时控制与真机交付的建造者</text>')

    parts.append(f'<line x1="{rx+12}" y1="108" x2="{rx+274}" y2="108" stroke="#E2E8F0"/>')
    parts.append(f'<rect x="{rx+12}" y="118" width="12" height="12" rx="2" fill="#6D28D9"/>')
    parts.append(f'<text x="{rx+30}" y="128" font-size="9" font-weight="800" fill="#6D28D9">路径B：物理AI与世界模型前沿算法</text>')
    parts.append(f'<text x="{rx+14}" y="144" font-size="7.6" fill="#334155">• 优势：JEPA/Cosmos/VLA前沿算法+高估值软件大脑溢价</text>')
    parts.append(f'<text x="{rx+14}" y="157" font-size="7.6" fill="#334155">• 护城河：顶会一作(CoRL/RSS/NeurIPS)+跨本体泛化能力</text>')
    parts.append(f'<text x="{rx+14}" y="170" font-size="7.6" fill="#334155">• 适配画像：偏爱数学表征、GPU仿真与冲刺顶校PhD的学者</text>')
    parts.append(f'<text x="{rx+14}" y="187" font-size="7.5" font-weight="700" fill="#0F766E">★ 黄金策略：大二共用控制+仿真底座，大三再精准分流！</text>')

    return _svg_wrap(w, h, "".join(parts))
