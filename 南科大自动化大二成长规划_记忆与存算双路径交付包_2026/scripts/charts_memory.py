# -*- coding: utf-8 -*-
"""
Pure-vector SVG charts for SUSTech AIM Sophomore Dual-Track Growth Plans:
  - Path 1: AI Memory Systems & Inference Storage Stack (Obsidian Titanium & Forge Amber)
  - Path 2: Compute-in-Memory (CIM) & AI Cognitive Memory (Deep Space Navy & Cobalt Violet)
"""
import math


def _svg_wrap(w: int, h: int, inner: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="100%" style="display:block;font-family:\'Microsoft YaHei\',\'Noto Sans CJK SC\',sans-serif;">'
        f'{inner}</svg>'
    )


def svg_gantt_path_1() -> str:
    """30-month Gantt chart for Path 1: AI Memory Systems & Inference Storage Stack."""
    w, h = 720, 212
    phases = [
        ("阶段1: 系统与内存筑基", 0.0, 6.0, "#0B132B", "大二下: CSAPP/南大OS/C++20 + Mutlu课 + L1 Ramulator2仿真"),
        ("阶段2: GPU算子与进组", 4.5, 11.5, "#1D4ED8", "大二暑–大三上: 进AIM/CSE组 + CS149 + L2 Triton算子"),
        ("阶段3: 分层KV推理引擎", 10.5, 18.0, "#D95D24", "大三下: vLLM/SGLang/LMCache + L3多级KV卸载 & PR"),
        ("阶段4: 集群存储/实习暑研", 16.5, 24.0, "#0F766E", "大三暑–大四上: 华为/腾讯/DeepSeek实习或ETH/UIUC暑研 + L4 3FS"),
        ("阶段5: 顶会/申校/SP收割", 22.0, 30.0, "#6D28D9", "大四上下: ISCA/OSDI/FAST投稿 + 作品集 + 全奖硕博/SP"),
    ]
    x0, x1 = 148, 692
    span = x1 - x0
    parts = [
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#F8FAFC" stroke="#E2E8F0"/>',
        '<text x="14" y="19" font-size="10.3" font-weight="800" fill="#0B132B">路径一 · 大二到大四 30个月“AI内存系统与推理存储栈”攻坚甘特图（2026.12 – 2029.06）</text>',
    ]
    ticks = [(0, "大二寒(M0)"), (6, "大二暑(M6)"), (12, "大三寒(M12)"), (18, "大三暑(M18)"), (24, "大四寒(M24)"), (30, "毕业(M30)")]
    for m, lbl in ticks:
        tx = x0 + span * (m / 30.0)
        parts.append(f'<line x1="{tx:.1f}" y1="30" x2="{tx:.1f}" y2="{h-18}" stroke="#CBD5E1" stroke-dasharray="3,3"/>')
        anc = "end" if m == 30 else "middle"
        lx = tx + 10 if m == 30 else tx
        parts.append(f'<text x="{lx:.1f}" y="{h-6}" text-anchor="{anc}" font-size="8.0" fill="#64748B">{lbl}</text>')

    y = 36
    row_h = 31
    for name, s, e, col, desc in phases:
        bx = x0 + span * (s / 30.0)
        bw = span * ((e - s) / 30.0)
        parts.append(f'<text x="12" y="{y+13}" font-size="8.7" font-weight="700" fill="#1E293B">{name}</text>')
        parts.append(f'<rect x="{bx:.1f}" y="{y}" width="{bw:.1f}" height="20" rx="4" fill="{col}" opacity="0.92"/>')
        if bx + bw > 500:
            parts.append(f'<text x="{bx-6:.1f}" y="{y+13}" text-anchor="end" font-size="7.5" fill="#334155" font-weight="600">{desc}</text>')
        else:
            parts.append(f'<text x="{bx+bw+6:.1f}" y="{y+13}" font-size="7.5" fill="#334155" font-weight="600">{desc}</text>')
        y += row_h

    return _svg_wrap(w, h, "".join(parts))


def svg_gantt_path_2() -> str:
    """30-month Gantt chart for Path 2: Compute-in-Memory (CIM) & AI Cognitive Memory."""
    w, h = 720, 212
    phases = [
        ("阶段1: CSAPP与RTL筑基", 0.0, 6.0, "#0B132B", "大二下: CSAPP/数字逻辑/Verilog + MIT 6.5930 + L1 脉动阵列"),
        ("阶段2: 存算仿真与进组", 4.5, 11.5, "#1D4ED8", "大二暑–大三上: 进AIM/EEE/SME组 + Ramulator2/NeuroSim + L2建模"),
        ("阶段3: 认知记忆引擎闭环", 10.5, 18.0, "#6D28D9", "大三下: Graphiti双时序/Mem0 + L3防幻觉原型与LoCoMo消融"),
        ("阶段4: Titans/流片暑研", 16.5, 24.0, "#0F766E", "大三暑–大四上: Stanford/KAIST暑研或后摩/亿铸实习 + L4 Titans/FPGA"),
        ("阶段5: 顶会与PhD/SP收割", 22.0, 30.0, "#D95D24", "大四上下: ISSCC/DAC/NeurIPS/ISCA投稿 + 全奖PhD / 芯片大厂SP"),
    ]
    x0, x1 = 148, 692
    span = x1 - x0
    parts = [
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#F8FAFC" stroke="#E2E8F0"/>',
        '<text x="14" y="19" font-size="10.3" font-weight="800" fill="#0B132B">路径二 · 大二到大四 30个月“存算一体与AI记忆架构”攻坚甘特图（2026.12 – 2029.06）</text>',
    ]
    ticks = [(0, "大二寒(M0)"), (6, "大二暑(M6)"), (12, "大三寒(M12)"), (18, "大三暑(M18)"), (24, "大四寒(M24)"), (30, "毕业(M30)")]
    for m, lbl in ticks:
        tx = x0 + span * (m / 30.0)
        parts.append(f'<line x1="{tx:.1f}" y1="30" x2="{tx:.1f}" y2="{h-18}" stroke="#CBD5E1" stroke-dasharray="3,3"/>')
        anc = "end" if m == 30 else "middle"
        lx = tx + 10 if m == 30 else tx
        parts.append(f'<text x="{lx:.1f}" y="{h-6}" text-anchor="{anc}" font-size="8.0" fill="#64748B">{lbl}</text>')

    y = 36
    row_h = 31
    for name, s, e, col, desc in phases:
        bx = x0 + span * (s / 30.0)
        bw = span * ((e - s) / 30.0)
        parts.append(f'<text x="12" y="{y+13}" font-size="8.7" font-weight="700" fill="#1E293B">{name}</text>')
        parts.append(f'<rect x="{bx:.1f}" y="{y}" width="{bw:.1f}" height="20" rx="4" fill="{col}" opacity="0.92"/>')
        if bx + bw > 500:
            parts.append(f'<text x="{bx-6:.1f}" y="{y+13}" text-anchor="end" font-size="7.5" fill="#334155" font-weight="600">{desc}</text>')
        else:
            parts.append(f'<text x="{bx+bw+6:.1f}" y="{y+13}" font-size="7.5" fill="#334155" font-weight="600">{desc}</text>')
        y += row_h

    return _svg_wrap(w, h, "".join(parts))


def svg_skill_tree_path_1() -> str:
    """4-layer engineering skill tree for Path 1: AI Memory Systems."""
    w, h = 720, 198
    layers = [
        ("L3 集群KV系统与存储旁路", "#D95D24", [
            ("Prefill/Decode分离", "Mooncake · Dynamo-NIXL"),
            ("用户态超高速I/O", "DeepSeek 3FS · io_uring · RDMA"),
            ("内存感知编译器", "MLIR · Tensor Memory调度"),
        ]),
        ("L2 GPU访存算子与分层卸载", "#1D4ED8", [
            ("GPU算子与Roofline", "Triton · CUTLASS · ncu剖析"),
            ("推理显存分页调度", "vLLM PagedAttn · RadixCache"),
            ("多级KV卸载引擎", "LMCache · GDS · Redis/NVMe"),
        ]),
        ("L1 内存物理与体系仿真", "#0F766E", [
            ("DRAM/HBM物理时序", "Mutlu课 · Bank/Refresh/TSV"),
            ("周期级内存仿真", "Ramulator 2.0 · CXLMemSim"),
            ("CXL 3.1与互联协议", "MHD一致性 · PCIe 6.0池化"),
        ]),
        ("L0 大二小白系统地基", "#0B132B", [
            ("Linux与开发工具", "Ubuntu · Git · CMake · perf"),
            ("底层硬核编程", "现代C++20 · Python · 并发锁"),
            ("CS四大件核心", "CSAPP(CacheLab) · OS虚存/TLB"),
        ]),
    ]
    parts = [
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#F8FAFC" stroke="#E2E8F0"/>',
        '<text x="14" y="18" font-size="10.1" font-weight="800" fill="#0B132B">路径一 · AI内存系统与推理存储栈四层工程技能树（自底向上打通软硬内存墙）</text>',
    ]
    y = 26
    for lname, col, boxes in layers:
        parts.append(f'<rect x="12" y="{y}" width="138" height="36" rx="4" fill="{col}"/>')
        parts.append(f'<text x="81" y="{y+21}" text-anchor="middle" font-size="8.4" font-weight="700" fill="#FFFFFF">{lname}</text>')
        bx = 158
        bw = 176
        for title, sub in boxes:
            parts.append(f'<rect x="{bx}" y="{y}" width="{bw}" height="36" rx="4" fill="#FFFFFF" stroke="{col}" stroke-width="1.2"/>')
            parts.append(f'<text x="{bx+8}" y="{y+14}" font-size="8.3" font-weight="700" fill="#0B132B">{title}</text>')
            parts.append(f'<text x="{bx+8}" y="{y+28}" font-size="7.2" fill="#475569">{sub}</text>')
            bx += bw + 8
        y += 42
    return _svg_wrap(w, h, "".join(parts))


def svg_skill_tree_path_2() -> str:
    """4-layer capability tree for Path 2: Compute-in-Memory & AI Cognitive Memory."""
    w, h = 720, 198
    layers = [
        ("L3 认知记忆与测试时学习", "#6D28D9", [
            ("双时序图谱与记忆框架", "Zep Graphiti · Mem0 · Letta"),
            ("测试时神经记忆(TTT)", "Google Titans · Mamba-2 · 惊奇度"),
            ("长程记忆基准评测", "LoCoMo · LongMemEval消融"),
        ]),
        ("L2 推理存储与高速互连中轴", "#1D4ED8", [
            ("分离式KV系统集成", "Mooncake · LMCache · vLLM V1"),
            ("内核旁路与RDMA", "io_uring · USRBIO · CXL 3.1池"),
            ("AI算子与编译映射", "CUDA/Triton · 量化权重下推"),
        ]),
        ("L1 数字CIM电路与PPA建模", "#0F766E", [
            ("RTL前端与硬件仿真", "SystemVerilog/Chisel · Verilator"),
            ("存算PPA与数据流评估", "Timeloop · Accelergy · NeuroSim"),
            ("器件与封装物理机制", "6T/8T SRAM · 3D-DRAM · MRAM"),
        ]),
        ("L0 大二小白交叉地基", "#0B132B", [
            ("控制论与系统数学", "SVD低秩 · 矩阵微积分 · PID闭环"),
            ("计组与体系结构底盘", "CSAPP · 量化方法 · OS虚存"),
            ("工程与硬件工具", "Linux · C++20/Python · Git/FPGA"),
        ]),
    ]
    parts = [
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#F8FAFC" stroke="#E2E8F0"/>',
        '<text x="14" y="18" font-size="10.1" font-weight="800" fill="#0B132B">路径二 · 存算一体与AI记忆架构四层跨界技能树（以系统为中轴、双向穿刺芯片与认知层）</text>',
    ]
    y = 26
    for lname, col, boxes in layers:
        parts.append(f'<rect x="12" y="{y}" width="138" height="36" rx="4" fill="{col}"/>')
        parts.append(f'<text x="81" y="{y+21}" text-anchor="middle" font-size="8.4" font-weight="700" fill="#FFFFFF">{lname}</text>')
        bx = 158
        bw = 176
        for title, sub in boxes:
            parts.append(f'<rect x="{bx}" y="{y}" width="{bw}" height="36" rx="4" fill="#FFFFFF" stroke="{col}" stroke-width="1.2"/>')
            parts.append(f'<text x="{bx+8}" y="{y+14}" font-size="8.3" font-weight="700" fill="#0B132B">{title}</text>')
            parts.append(f'<text x="{bx+8}" y="{y+28}" font-size="7.2" fill="#475569">{sub}</text>')
            bx += bw + 8
        y += 42
    return _svg_wrap(w, h, "".join(parts))


def svg_project_ladder(mode: str = "path_1") -> str:
    """Progressive L1 -> L4 project ramp chart."""
    w, h = 720, 152
    if mode == "path_1":
        title = "路径一 · L1→L4 从易到难项目爬坡曲线（硬件门槛 vs 系统深度 vs 简历/套磁杀伤力）"
        nodes = [
            ("L1 入门筑基", "大二下 · 零GPU", "Ramulator 2 + CXLMemSim\nHBM4/CXL分层KV仿真", "#0F766E"),
            ("L2 进阶实战", "大三上 · 单卡/Colab", "Triton FP8/INT4 Paged KV\n融合算子 + ncu 80%+带宽", "#1D4ED8"),
            ("L3 硬核攻坚", "大三下 · 单卡4090", "vLLM + LMCache 多级卸载\nTTFT压测与社区PR贡献", "#D95D24"),
            ("L4 旗舰闭环", "大三暑–大四 · Linux/集群", "io_uring 仿3FS零拷贝引擎\n或 Mooncake RDMA KV调度", "#0B132B"),
        ]
    else:
        title = "路径二 · L1→L4 从易到难项目爬坡曲线（流片/算力门槛 vs 跨层创新度 vs 顶会/申博转化力）"
        nodes = [
            ("L1 入门筑基", "大二下 · 零流片", "Verilog/Verilator 脉动阵列\n+ Timeloop 注意力CIM映射", "#0F766E"),
            ("L2 进阶实战", "大三上 · CPU/单卡", "Ramulator 2 + NeuroSim\n3D-DRAM vs SRAM-CIM建模", "#1D4ED8"),
            ("L3 认知记忆", "大三下 · 单卡/API", "Zep Graphiti双时序图谱+Mem0\n防幻觉记忆与LoCoMo消融", "#6D28D9"),
            ("L4 旗舰闭环", "大三暑–大四 · 毕设/顶会", "Google Titans TTT测试时记忆\n或 FPGA数字CIM+LMCache闭环", "#0B132B"),
        ]

    parts = [
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#F8FAFC" stroke="#E2E8F0"/>',
        f'<text x="14" y="18" font-size="9.9" font-weight="800" fill="#0B132B">{title}</text>',
    ]
    xs = [95, 270, 445, 620]
    ys = [108, 86, 64, 42]
    pts = " ".join(f"{x},{y+16}" for x, y in zip(xs, ys))
    parts.append(f'<polyline points="{pts}" fill="none" stroke="#94A3B8" stroke-width="2.2" stroke-dasharray="5,4"/>')

    for (lvl, meta, desc, col), x, y in zip(nodes, xs, ys):
        bw, bh = 156, 54
        bx = x - bw / 2
        by = y - 10
        parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw}" height="{bh}" rx="5" fill="#FFFFFF" stroke="{col}" stroke-width="1.6"/>')
        parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw}" height="16" rx="4" fill="{col}"/>')
        parts.append(f'<text x="{bx+7:.1f}" y="{by+11.5:.1f}" font-size="8" font-weight="700" fill="#FFFFFF">{lvl}</text>')
        parts.append(f'<text x="{bx+bw-6:.1f}" y="{by+11.5:.1f}" text-anchor="end" font-size="6.8" fill="#E2E8F0">{meta}</text>')
        lines = desc.split("\n")
        parts.append(f'<text x="{bx+8:.1f}" y="{by+30:.1f}" font-size="7.8" font-weight="700" fill="#0B132B">{lines[0]}</text>')
        parts.append(f'<text x="{bx+8:.1f}" y="{by+44:.1f}" font-size="7.3" fill="#475569">{lines[1]}</text>')
    return _svg_wrap(w, h, "".join(parts))


def svg_career_comp_trajectory(mode: str = "path_1") -> str:
    """2026-2035 10-year career & compensation trajectory (USD $10k equivalent, exact whitepaper baselines)."""
    w, h = 720, 188
    years = ["2026\n大二起步", "2028\n大四实习/奖学金", "2030\n初阶 (0–2Y)", "2032\n资深骨干 (3–5Y)", "2035\n架构师/Staff"]
    if mode == "path_1":
        title = "路径一 · 2026–2035 AI内存与推理存储赛道十年总包曲线（万美元 · 1 USD ≈ 7.2 RMB ≈ 1,400 KRW）"
        us = [0, 5.0, 20.5, 34.5, 56.0]
        cn = [0, 3.5, 6.8, 15.0, 30.0]
        kr = [0, 3.0, 8.5, 15.5, 26.5]
        role_note = "US: NVIDIA/Astera/Micron · CN: DeepSeek/字节/澜起 · KR: SK Hynix(含10% OP池)"
    else:
        title = "路径二 · 2026–2035 存算一体与AI记忆架构十年总包曲线（万美元 · 1 USD ≈ 7.2 RMB ≈ 1,400 KRW）"
        us = [0, 5.0, 20.0, 33.0, 52.0]
        cn = [0, 3.5, 6.8, 14.0, 28.0]
        kr = [0, 3.0, 6.5, 11.5, 22.0]
        role_note = "US: d-Matrix/NVIDIA/EnCharge · CN: 后摩/亿铸/华为/月之暗面 · KR: 三星/SK Hynix"

    x0, x1, y0, y1 = 56, 680, 52, 154
    max_v = 60.0
    parts = [
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#F8FAFC" stroke="#E2E8F0"/>',
        f'<text x="14" y="18" font-size="9.7" font-weight="800" fill="#0B132B">{title}</text>',
        '<rect x="56" y="27" width="10" height="4" fill="#1D4ED8"/><text x="70" y="32" font-size="7.3" font-weight="700" fill="#1D4ED8">美国(含RSU)</text>',
        '<rect x="138" y="27" width="10" height="4" fill="#D95D24"/><text x="152" y="32" font-size="7.3" font-weight="700" fill="#D95D24">中国(70–74% PPP)</text>',
        '<rect x="252" y="27" width="10" height="4" fill="#0F766E"/><text x="266" y="32" font-size="7.3" font-weight="700" fill="#0F766E">韩国(常规锚点)</text>',
        f'<text x="704" y="32" text-anchor="end" font-size="7.0" fill="#475569">{role_note}</text>',
    ]
    for gv in [0, 15, 30, 45, 60]:
        gy = y1 - (gv / max_v) * (y1 - y0)
        parts.append(f'<line x1="{x0}" y1="{gy:.1f}" x2="{x1}" y2="{gy:.1f}" stroke="#E2E8F0"/>')
        parts.append(f'<text x="{x0-8}" y="{gy+3:.1f}" text-anchor="end" font-size="7.8" fill="#64748B">${gv}万</text>')

    xs = [x0 + i * (x1 - x0) / (len(years) - 1) for i in range(len(years))]
    for x, yr in zip(xs, years):
        l1, l2 = yr.split("\n")
        parts.append(f'<text x="{x:.1f}" y="{y1+12}" text-anchor="middle" font-size="7.7" font-weight="700" fill="#1E293B">{l1}</text>')
        parts.append(f'<text x="{x:.1f}" y="{y1+22}" text-anchor="middle" font-size="7.1" fill="#64748B">{l2}</text>')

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
                parts.append(f'<text x="{x:.1f}" y="{py+lbl_offset_y:.1f}" text-anchor="middle" font-size="7.5" font-weight="700" fill="{col}">${v:.1f}万</text>')

    draw_series(us, "#1D4ED8", -7)
    draw_series(cn, "#D95D24", -7)
    draw_series(kr, "#0F766E", 11)
    return _svg_wrap(w, h, "".join(parts))


def svg_radar_comparison() -> str:
    """6-axis radar chart comparing Path 1 (AI Memory Systems) vs Path 2 (CIM & Cognitive Memory)."""
    w, h = 720, 214
    cx, cy, r = 210, 120, 66
    axes = [
        "系统软件/KV存储深度",
        "CIM电路与芯片设计度",
        "认知记忆与模型算法度",
        "本科零GPU低门槛启动",
        "高薪大厂/Infra岗位广度",
        "前沿颠覆与学术差异化",
    ]
    score_1 = [9.9, 6.8, 6.5, 9.6, 9.8, 8.6]
    score_2 = [8.5, 9.7, 9.6, 8.4, 8.8, 9.9]

    parts = [
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#F8FAFC" stroke="#E2E8F0"/>',
        '<text x="14" y="18" font-size="10.1" font-weight="800" fill="#0B132B">路径一（AI内存系统与推理存储栈）vs 路径二（存算一体与AI记忆架构）六维特征雷达对比</text>',
    ]

    for frac in [0.25, 0.5, 0.75, 1.0]:
        ring_pts = []
        for i in range(6):
            ang = -math.pi / 2 + i * math.pi / 3
            ring_pts.append(f"{cx + r*frac*math.cos(ang):.1f},{cy + r*frac*math.sin(ang):.1f}")
        parts.append(f'<polygon points="{" ".join(ring_pts)}" fill="none" stroke="#CBD5E1" stroke-width="0.9"/>')

    for i, name in enumerate(axes):
        ang = -math.pi / 2 + i * math.pi / 3
        ex = cx + r * math.cos(ang)
        ey = cy + r * math.sin(ang)
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="#CBD5E1" stroke-width="0.9"/>')
        lx = cx + (r + 15) * math.cos(ang)
        ly = cy + (r + 13) * math.sin(ang)
        anchor = "middle"
        if math.cos(ang) > 0.25:
            anchor = "start"
        elif math.cos(ang) < -0.25:
            anchor = "end"
        parts.append(f'<text x="{lx:.1f}" y="{ly+3:.1f}" text-anchor="{anchor}" font-size="7.8" font-weight="700" fill="#1E293B">{name}</text>')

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

    poly(score_1, "#D95D24", "#D95D24")
    poly(score_2, "#6D28D9", "#6D28D9")

    rx = 414
    parts.append(f'<rect x="{rx}" y="30" width="290" height="168" rx="5" fill="#FFFFFF" stroke="#E2E8F0"/>')
    parts.append(f'<rect x="{rx+12}" y="42" width="12" height="12" rx="2" fill="#D95D24"/>')
    parts.append(f'<text x="{rx+30}" y="52" font-size="8.9" font-weight="800" fill="#D95D24">路径一：AI内存系统与推理存储栈</text>')
    parts.append(f'<text x="{rx+14}" y="68" font-size="7.5" fill="#334155">• 焦点：HBM4/CXL 3.1 底座 × vLLM/LMCache/Mooncake/3FS</text>')
    parts.append(f'<text x="{rx+14}" y="81" font-size="7.5" fill="#334155">• 优势：0.15供需比、确定性高薪Infra岗极多、纯软即可变现</text>')
    parts.append(f'<text x="{rx+14}" y="94" font-size="7.5" fill="#334155">• 适配画像：偏爱OS/C++/GPU算子与分布式系统调优的工程派</text>')

    parts.append(f'<line x1="{rx+12}" y1="108" x2="{rx+278}" y2="108" stroke="#E2E8F0"/>')
    parts.append(f'<rect x="{rx+12}" y="118" width="12" height="12" rx="2" fill="#6D28D9"/>')
    parts.append(f'<text x="{rx+30}" y="128" font-size="8.9" font-weight="800" fill="#6D28D9">路径二：存算一体与AI记忆架构双锚</text>')
    parts.append(f'<text x="{rx+14}" y="144" font-size="7.5" fill="#334155">• 焦点：数字DIMC/3D-DRAM芯片 × Graphiti/Titans认知记忆</text>')
    parts.append(f'<text x="{rx+14}" y="157" font-size="7.5" fill="#334155">• 优势：跨“硬件流片—编译—认知算法”无人区，顶会差异化拉满</text>')
    parts.append(f'<text x="{rx+14}" y="170" font-size="7.5" fill="#334155">• 适配画像：愿深潜芯片RTL/PPA或神经记忆架构冲刺PhD的硬核派</text>')
    parts.append(f'<text x="{rx+14}" y="188" font-size="7.4" font-weight="700" fill="#0F766E">★ 黄金策略：大二共用CSAPP+Ramulator2+KV底座，大三精准分流！</text>')

    return _svg_wrap(w, h, "".join(parts))
