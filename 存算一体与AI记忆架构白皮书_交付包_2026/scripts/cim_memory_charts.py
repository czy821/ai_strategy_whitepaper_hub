# -*- coding: utf-8 -*-
"""
Vector SVG chart generators for the 2026-2035 Compute-in-Memory (CIM) & AI Memory Architecture
High-Value Industry Whitepaper.
Palette: Obsidian Titanium (#0B132B), Cobalt Steel (#1D4ED8), Forge Amber (#D95D24),
Emerald Teal (#0F766E), Slate Neutrals.
All SVG viewBoxes are geometry-locked for strict zero-overflow A4 pagination.
"""
import math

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


def svg_memory_wall_architecture() -> str:
    """Chart 1 (P.03): 4-Tier Storage Scissor & CIM/Memory Architecture Stack."""
    W, H = 740, 256
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{C_NAVY}">AI“存储墙”破壁总架构：四级存储剪刀差 × 存算一体(CIM) × 认知记忆分层映射</text>')

    # Left: 4-tier pyramid / stack
    tiers = [
        ("L0 片上SRAM / 数字CIM宏", "20–80 TB/s · ~100MB", "算子融合 / FlashAttention / 零搬运MAC", "#EFF6FF", C_US, 38),
        ("L1 HBM4 / 3D-DRAM & Base Die", "8–16 TB/s/卡 · 192–288GB", "模型权重常驻 + 热KV Cache + 定制4nm逻辑底片", "#FFF7ED", C_CN, 84),
        ("L2 CXL 3.1 内存池化交换网", "0.4–1.2 TB/s · 2–16TB/节点", "170–300ns跨机架温KV共享 + Mooncake前缀去重", "#F0FDFA", C_KR, 130),
        ("L3 分布式NVMe / 3FS USRBIO", "0.1–0.4 TB/s · PB级持久化", "冷KV卸载 + 情景/语义长程记忆底座 (Zero-FUSE)", "#F8FAFC", "#475569", 176),
    ]
    for title, spec, desc, bg, stroke, y in tiers:
        parts.append(f'<rect x="16" y="{y}" width="446" height="38" rx="4" fill="{bg}" stroke="{stroke}" stroke-width="1.3"/>')
        parts.append(f'<text x="26" y="{y+15}" font-family="{FONT}" font-size="8.8" font-weight="700" fill="{stroke}">{title}</text>')
        parts.append(f'<text x="452" y="{y+15}" text-anchor="end" font-family="{MONO}" font-size="7.8" font-weight="700" fill="{C_NAVY}">{spec}</text>')
        parts.append(f'<text x="26" y="{y+30}" font-family="{FONT}" font-size="7.7" fill="{C_SLATE}">{desc}</text>')

    # Right: Paradigm Shift Callout Box (Von Neumann vs CIM + Memory-Centric)
    parts.append(f'<rect x="478" y="38" width="246" height="176" rx="5" fill="{C_NAVY}"/>')
    parts.append(f'<text x="492" y="57" font-family="{FONT}" font-size="9.4" font-weight="700" fill="#38BDF8">第一性原理：为什么必须重构记忆架构？</text>')

    metrics = [
        (">90%", "冯·诺依曼数据搬运能耗占比", "传统GPU算力单元等待数据“饿死”", C_CN),
        (">70%", "LLM Decode阶段访存受限时间", "长上下文推理呈极致Bandwidth-Bound", "#F59E0B"),
        ("2–16×", "HBM-PIM / CIM 吞吐跃迁倍数", "权重原位计算 + 系统功耗降70%–80%", "#10B981"),
        ("2M+", "Google Titans 原生记忆上下文", "测试时记忆(Test-Time)替代静态RAG", "#60A5FA"),
    ]
    my = 76
    for val, lbl, sub, col in metrics:
        parts.append(f'<rect x="492" y="{my}" width="54" height="26" rx="3" fill="rgba(255,255,255,0.08)" stroke="{col}" stroke-width="1"/>')
        parts.append(f'<text x="519" y="{my+17}" text-anchor="middle" font-family="{MONO}" font-size="9.2" font-weight="700" fill="{col}">{val}</text>')
        parts.append(f'<text x="554" y="{my+11}" font-family="{FONT}" font-size="8" font-weight="700" fill="#F8FAFC">{lbl}</text>')
        parts.append(f'<text x="554" y="{my+23}" font-family="{FONT}" font-size="7.1" fill="#94A3B8">{sub}</text>')
        my += 34

    parts.append(f'<text x="16" y="{H-10}" font-family="{FONT}" font-size="7.6" fill="{C_MUTED}">架构洞察：单一器件无法兼顾“极速带宽、TB级容量与非易失性”；高附加值壁垒集中于跨层级软硬协同与原位计算(CIM)。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_cim_sector_matrix() -> str:
    """Chart 2 (P.04): 6 High-Value CIM & AI Memory Verticals Bubble Matrix."""
    W, H = 740, 258
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{C_NAVY}">存算一体与AI记忆六大高附加值赛道：商业拐点 × 技术护城河 × 2035年市场规模 ($B)</text>')

    gx, gy, gw, gh = 68, 36, 468, 178
    parts.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')

    # Grid lines: X = 2026 to 2031, Y = 80 to 98
    for yr in [2026, 2027, 2028, 2029, 2030, 2031]:
        px = gx + (yr - 2026) / 5.0 * gw
        parts.append(f'<line x1="{px:.1f}" y1="{gy}" x2="{px:.1f}" y2="{gy+gh}" stroke="#E2E8F0" stroke-width="1" stroke-dasharray="3,2"/>')
        parts.append(f'<text x="{px:.1f}" y="{gy+gh+14}" text-anchor="middle" font-family="{MONO}" font-size="8" fill="{C_SLATE}">{yr}</text>')

    for sc in [82, 86, 90, 94, 98]:
        py = gy + gh - (sc - 80) / 18.0 * gh
        parts.append(f'<line x1="{gx}" y1="{py:.1f}" x2="{gx+gw}" y2="{py:.1f}" stroke="#E2E8F0" stroke-width="1" stroke-dasharray="3,2"/>')
        parts.append(f'<text x="{gx-6}" y="{py+3:.1f}" text-anchor="end" font-family="{MONO}" font-size="8" fill="{C_SLATE}">{sc}</text>')

    parts.append(f'<text x="{gx+gw/2}" y="{gy+gh+28}" text-anchor="middle" font-family="{FONT}" font-size="8.2" font-weight="700" fill="{C_NAVY}">规模化商业拐点年份 (Commercial Inflection Year)</text>')
    parts.append(f'<text x="18" y="{gy+gh/2}" text-anchor="middle" transform="rotate(-90 18 {gy+gh/2})" font-family="{FONT}" font-size="8.2" font-weight="700" fill="{C_NAVY}">综合技术与生态护城河 (0-100)</text>')

    # Bubbles: (name, yr, moat, tam_b, color, lx_off, ly_off)
    sectors = [
        ("① HBM4定制Base Die", 2026.7, 96.2, 145, C_KR, 24, 4),
        ("② 云侧DIMC/3D-DRAM", 2028.0, 93.0, 58, C_US, 18, -6),
        ("③ CXL 3.1/KV池化", 2027.5, 89.5, 72, C_CYAN, 20, -10),
        ("④ 端侧SRAM/Flash CIM", 2027.0, 85.0, 42, C_CN, -80, 26),
        ("⑤ 车规MRAM/ReRAM", 2029.8, 91.5, 38, C_PURPLE, -45, 25),
        ("⑥ Agent认知记忆引擎", 2027.3, 87.5, 65, "#059669", 20, 12),
    ]
    for name, yr, moat, tam, col, dx, dy in sectors:
        px = gx + (yr - 2026) / 5.0 * gw
        py = gy + gh - (moat - 80) / 18.0 * gh
        r = math.sqrt(tam) * 1.95
        parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r:.1f}" fill="{col}" fill-opacity="0.22" stroke="{col}" stroke-width="1.8"/>')
        parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.2" fill="{col}"/>')
        parts.append(f'<text x="{px+dx:.1f}" y="{py+dy:.1f}" font-family="{FONT}" font-size="7.8" font-weight="700" fill="{C_NAVY}">{name} (${tam}B)</text>')

    # Right Legend Card
    parts.append(f'<rect x="550" y="36" width="174" height="178" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')
    parts.append(f'<text x="560" y="54" font-family="{FONT}" font-size="8.8" font-weight="700" fill="{C_NAVY}">2035 价值分布洞察</text>')
    notes = [
        ("芯片与封装底座 ($283B)", "HBM4 Base Die($145B) +", "云侧DIMC($58B) + 端侧($42B)", "+ 非易失存算($38B)", C_US),
        ("系统池化与记忆 ($137B)", "CXL 3.1/KV池化($72B) +", "Agent认知记忆($65B)", "CAGR 31%–38% 增速最高", C_CN),
    ]
    ny = 72
    for h1, l1, l2, l3, col in notes:
        parts.append(f'<rect x="560" y="{ny}" width="154" height="60" rx="4" fill="#FFFFFF" stroke="{col}" stroke-width="1"/>')
        parts.append(f'<text x="568" y="{ny+15}" font-family="{FONT}" font-size="8" font-weight="700" fill="{col}">{h1}</text>')
        parts.append(f'<text x="568" y="{ny+29}" font-family="{FONT}" font-size="7.2" fill="{C_SLATE}">{l1}</text>')
        parts.append(f'<text x="568" y="{ny+41}" font-family="{FONT}" font-size="7.2" fill="{C_SLATE}">{l2}</text>')
        parts.append(f'<text x="568" y="{ny+53}" font-family="{FONT}" font-size="7.2" font-weight="700" fill="{C_NAVY}">{l3}</text>')
        ny += 68

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.5" fill="{C_MUTED}">数据口径：结合 TrendForce、GM Insights、BIS Research 及 2026.11 头部厂商融资与量产节奏综合校准（气泡面积∝2035 TAM）。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_hbm_duopoly_and_stack() -> str:
    """Chart 3 (P.05): HBM4 Market Share (2026 Q2) + ASP Jump & Custom Base Die Anatomy."""
    W, H = 740, 240
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{C_NAVY}">HBM4 寡头格局（2026 Q2 营收份额）与定制逻辑底座 (Custom Base Die) 物理架构</text>')

    # Left: Market share horizontal bars + ASP jump
    parts.append(f'<rect x="16" y="34" width="330" height="182" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')
    parts.append(f'<text x="28" y="52" font-family="{FONT}" font-size="8.8" font-weight="700" fill="{C_NAVY}">2026 Q2 全球 HBM 营收份额 &amp; 代际溢价</text>')

    shares = [
        ("SK海力士 (TSMC协同)", 50, C_KR, "Rubin首批HBM4约70%份额"),
        ("三星电子 (4nm自研底片)", 33, C_CYAN, "年底目标冲击~38%"),
        ("美光 Micron (HBM3E主力)", 18, C_US, "HBM4验证追赶中"),
    ]
    by = 66
    for name, pct, col, note in shares:
        parts.append(f'<text x="28" y="{by+10}" font-family="{FONT}" font-size="8" font-weight="700" fill="{C_SLATE}">{name}</text>')
        parts.append(f'<rect x="28" y="{by+15}" width="220" height="13" rx="2" fill="#E2E8F0"/>')
        bw = 220 * pct / 60.0
        parts.append(f'<rect x="28" y="{by+15}" width="{bw:.1f}" height="13" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{28+bw+6:.1f}" y="{by+25}" font-family="{MONO}" font-size="8.2" font-weight="700" fill="{col}">{pct}%</text>')
        parts.append(f'<text x="28" y="{by+38}" font-family="{FONT}" font-size="7" fill="{C_MUTED}">{note}</text>')
        by += 44

    # ASP Jump pill at bottom of left card
    parts.append(f'<rect x="28" y="194" width="306" height="16" rx="3" fill="{C_NAVY}"/>')
    parts.append(f'<text x="181" y="205" text-anchor="middle" font-family="{MONO}" font-size="7.6" font-weight="700" fill="#FDBA74">代际单价跃升：HBM3E (~$15.5/GB) → HBM4 ($31–32/GB, ~2×)</text>')

    # Right: HBM4 12/16-Hi + Custom Base Die Cross-Section
    parts.append(f'<rect x="360" y="34" width="364" height="182" rx="5" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>')
    parts.append(f'<text x="374" y="52" font-family="{FONT}" font-size="8.8" font-weight="700" fill="{C_NAVY}">HBM4 2048-bit 宽总线 × 定制逻辑 Base Die 剖面</text>')

    # DRAM Core Dies stack (12-Hi / 16-Hi)
    for i in range(6):
        dy = 64 + i * 13
        parts.append(f'<rect x="382" y="{dy}" width="170" height="10" rx="1.5" fill="#DBEAFE" stroke="{C_US}" stroke-width="0.9"/>')
        parts.append(f'<line x1="415" y1="{dy}" x2="415" y2="{dy+10}" stroke="{C_US}" stroke-width="1.2" stroke-dasharray="2,1"/>')
        parts.append(f'<line x1="467" y1="{dy}" x2="467" y2="{dy+10}" stroke="{C_US}" stroke-width="1.2" stroke-dasharray="2,1"/>')
        parts.append(f'<line x1="519" y1="{dy}" x2="519" y2="{dy+10}" stroke="{C_US}" stroke-width="1.2" stroke-dasharray="2,1"/>')
    parts.append(f'<rect x="392" y="90" width="150" height="24" rx="3" fill="rgba(255,255,255,0.9)" stroke="#93C5FD" stroke-width="0.7"/>')
    parts.append(f'<text x="467" y="100" text-anchor="middle" font-family="{MONO}" font-size="6.9" font-weight="700" fill="{C_NAVY}">12-Hi / 16-Hi DRAM Core Dies</text>')
    parts.append(f'<text x="467" y="110" text-anchor="middle" font-family="{FONT}" font-size="6.6" fill="{C_SLATE}">(TSV微凸块 / 混合键合)</text>')

    # Custom Logic Base Die
    parts.append(f'<rect x="382" y="146" width="170" height="28" rx="3" fill="#FFF7ED" stroke="{C_CN}" stroke-width="1.6"/>')
    parts.append(f'<text x="467" y="159" text-anchor="middle" font-family="{FONT}" font-size="8.2" font-weight="700" fill="{C_CN}">定制逻辑 Base Die (4nm/5nm FinFET)</text>')
    parts.append(f'<text x="467" y="170" text-anchor="middle" font-family="{MONO}" font-size="7.1" fill="{C_SLATE}">内嵌PHY/ECC/BIST + 近存计算路由逻辑</text>')

    # Silicon Interposer (CoWoS-L / CoWoS-S)
    parts.append(f'<rect x="374" y="180" width="336" height="22" rx="3" fill="#F1F5F9" stroke="#64748B" stroke-width="1.2"/>')
    parts.append(f'<text x="542" y="194" text-anchor="middle" font-family="{MONO}" font-size="7.6" font-weight="700" fill="{C_NAVY}">2.5D 硅中介层 (CoWoS-L / 2048-bit UCIe &amp; HBM4超宽通道)</text>')

    # GPU / XPU Die next to HBM4
    parts.append(f'<rect x="568" y="114" width="136" height="60" rx="4" fill="#EFF6FF" stroke="{C_US}" stroke-width="1.5"/>')
    parts.append(f'<text x="636" y="136" text-anchor="middle" font-family="{FONT}" font-size="8.5" font-weight="700" fill="{C_US}">AI加速器 / XPU</text>')
    parts.append(f'<text x="636" y="150" text-anchor="middle" font-family="{MONO}" font-size="7.2" fill="{C_SLATE}">Rubin / Ascend / TPU</text>')
    parts.append(f'<text x="636" y="164" text-anchor="middle" font-family="{FONT}" font-size="7.1" fill="{C_MUTED}">逻辑与存储边界消融</text>')

    # Annotations on right
    parts.append(f'<text x="568" y="75" font-family="{FONT}" font-size="7.5" font-weight="700" fill="{C_KR}">• 韩国控制83%全球HBM营收</text>')
    parts.append(f'<text x="568" y="89" font-family="{FONT}" font-size="7.5" fill="{C_SLATE}">• Base Die从DRAM厂转向晶圆代工</text>')
    parts.append(f'<text x="568" y="103" font-family="{FONT}" font-size="7.5" fill="{C_SLATE}">• 国内以长鑫+昇腾超节点破局</text>')

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.5" fill="{C_MUTED}">来源：Counterpoint Research (2026 Q2) &amp; TrendForce HBM4 产业链调研。三星凭借4nm自有代工线加速追赶，SK海力士深度绑定台积电。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_cim_tech_radar() -> str:
    """Chart 4 (P.06): 4 CIM Hardware Paradigms Multi-Axis Comparison."""
    W, H = 740, 244
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{C_NAVY}">四大存算一体(CIM)硬件技术路线五维工程评估（0–10分）</text>')

    # Left: Pentagon Radar Chart
    cx, cy, R = 175, 134, 78
    axes = ["能效比(TOPS/W)", "存储密度", "计算精度", "生态兼容性", "量产成熟度"]
    angles = [-math.pi/2 + i * 2 * math.pi / 5 for i in range(5)]

    for ring in [0.25, 0.5, 0.75, 1.0]:
        pts = " ".join(f"{cx + R*ring*math.cos(a):.1f},{cy + R*ring*math.sin(a):.1f}" for a in angles)
        parts.append(f'<polygon points="{pts}" fill="none" stroke="#CBD5E1" stroke-width="0.9"/>')
    for i, a in enumerate(angles):
        x2, y2 = cx + R * math.cos(a), cy + R * math.sin(a)
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#CBD5E1" stroke-width="0.9"/>')
        lx, ly = cx + (R + 22) * math.cos(a), cy + (R + 16) * math.sin(a)
        anchor = "middle"
        if math.cos(a) > 0.3:
            anchor = "start"
            lx -= 6
        elif math.cos(a) < -0.3:
            anchor = "end"
            lx += 6
        parts.append(f'<text x="{lx:.1f}" y="{ly+3:.1f}" text-anchor="{anchor}" font-family="{FONT}" font-size="7.8" font-weight="700" fill="{C_NAVY}">{axes[i]}</text>')

    series = [
        ("数字 SRAM-CIM (d-Matrix/后摩/苹芯)", [8.8, 5.2, 9.6, 9.2, 9.4], C_US),
        ("3D-DRAM 全数字GP-IMC (亿铸科技)", [8.5, 9.4, 9.5, 8.8, 7.6], C_CN),
        ("模拟 ReRAM-CIM (EnCharge等)", [9.8, 9.2, 6.2, 6.4, 6.8], C_KR),
        ("STT/SOT-MRAM (车规/工业非易失)", [9.0, 8.4, 8.0, 7.6, 7.4], C_PURPLE),
    ]
    for _, vals, col in series:
        pts = " ".join(f"{cx + R*(v/10.0)*math.cos(a):.1f},{cy + R*(v/10.0)*math.sin(a):.1f}" for v, a in zip(vals, angles))
        parts.append(f'<polygon points="{pts}" fill="{col}" fill-opacity="0.12" stroke="{col}" stroke-width="1.8"/>')

    # Right: Detailed Comparison Cards
    rx = 344
    ry = 36
    card_notes = [
        ("数字 SRAM-CIM（当前商业化最快）", C_US, "8.8 | 5.2 | 9.6 | 9.2 | 9.4", "无ADC/DAC转换损耗，FP8/INT8精度无损，适配成熟CMOS；瓶颈在SRAM面积密度。"),
        ("3D-DRAM 全数字GP-IMC（大算力云侧破局）", C_CN, "8.5 | 9.4 | 9.5 | 8.8 | 7.6", "借3D堆叠突破SRAM容量天花板，兼容CUDA/PyTorch生态；门槛在3D晶圆级键合良率。"),
        ("模拟 ReRAM-CIM（极致能效边缘）", C_KR, "9.8 | 9.2 | 6.2 | 6.4 | 6.8", "利用欧姆/基尔霍夫定律实现模拟MAC；受限于器件漂移与外围ADC功耗面积占比。"),
        ("STT/SOT-MRAM（车规与高可靠非易失）", C_PURPLE, "9.0 | 8.4 | 8.0 | 7.6 | 7.4", "零待机功耗+抗辐射+高耐久，完美契合ADAS与工业控制器；先进节点微缩仍在爬坡。"),
    ]
    for title, col, sc_str, desc in card_notes:
        parts.append(f'<rect x="{rx}" y="{ry}" width="380" height="42" rx="4" fill="#F8FAFC" stroke="{col}" stroke-width="1.1"/>')
        parts.append(f'<text x="{rx+10}" y="{ry+14}" font-family="{FONT}" font-size="8.2" font-weight="700" fill="{col}">{title}</text>')
        parts.append(f'<text x="{rx+370}" y="{ry+14}" text-anchor="end" font-family="{MONO}" font-size="7.1" font-weight="700" fill="{C_NAVY}">[{sc_str}]</text>')
        parts.append(f'<text x="{rx+10}" y="{ry+31}" font-family="{FONT}" font-size="7.3" fill="{C_SLATE}">{desc}</text>')
        ry += 48

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.5" fill="{C_MUTED}">工程结论：2026–2028 云端与大模型推理由“数字SRAM-CIM + 3D-DRAM”主导；2029+ 端侧与特种场景向ReRAM/MRAM非易失演进。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_kv_cache_disaggregation() -> str:
    """Chart 5 (P.07): CXL 3.1 + Mooncake + DeepSeek 3FS Disaggregated KV Cache Pipeline."""
    W, H = 740, 244
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{C_NAVY}">系统级破壁：Prefill/Decode分离 × CXL 3.1 池化 × Mooncake × DeepSeek 3FS 全链路</text>')

    parts.append('<defs>'
                 '<marker id="kv_us" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M 0 1 L 10 5 L 0 9 z" fill="#1D4ED8"/></marker>'
                 '<marker id="kv_cn" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M 0 1 L 10 5 L 0 9 z" fill="#D95D24"/></marker>'
                 '<marker id="kv_kr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M 0 1 L 10 5 L 0 9 z" fill="#0F766E"/></marker>'
                 '</defs>')

    # Top row: Prefill Cluster -> Mooncake Transfer Engine -> Decode Cluster
    boxes = [
        (16, 40, 200, 68, "#EFF6FF", C_US, "Prefill 算力集群 (Compute-Bound)", "• 高FLOPS卡专注首字提示词并行计算", "• 生成KV Block并计算内容哈希前缀"),
        (270, 40, 200, 68, "#FFF7ED", C_CN, "Mooncake 调度与传输引擎", "• Kimi/vLLM V1/SGLang 原生集成", "• RDMA零拷贝传输 + 全局前缀去重"),
        (524, 40, 200, 68, "#F0FDFA", C_KR, "Decode 算力集群 (Memory-Bound)", "• 高带宽HBM/PIM卡专注自回归生成", "• 按需拉取KV Cache，彻底消除算力争抢"),
    ]
    for x, y, w, h, bg, col, t, l1, l2 in boxes:
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{bg}" stroke="{col}" stroke-width="1.5"/>')
        parts.append(f'<text x="{x+w/2}" y="{y+18}" text-anchor="middle" font-family="{FONT}" font-size="8.6" font-weight="700" fill="{col}">{t}</text>')
        parts.append(f'<text x="{x+10}" y="{y+37}" font-family="{FONT}" font-size="7.5" fill="{C_SLATE}">{l1}</text>')
        parts.append(f'<text x="{x+10}" y="{y+53}" font-family="{FONT}" font-size="7.5" fill="{C_SLATE}">{l2}</text>')

    parts.append(f'<line x1="216" y1="74" x2="268" y2="74" stroke="{C_US}" stroke-width="1.8" marker-end="url(#kv_us)"/>')
    parts.append(f'<line x1="470" y1="74" x2="522" y2="74" stroke="{C_CN}" stroke-width="1.8" marker-end="url(#kv_cn)"/>')

    # Bottom row: Tiered Memory Pool (CXL 3.1 + 3FS)
    parts.append(f'<rect x="16" y="132" width="346" height="82" rx="5" fill="#F8FAFC" stroke="{C_CYAN}" stroke-width="1.4"/>')
    parts.append(f'<text x="28" y="150" font-family="{FONT}" font-size="8.8" font-weight="700" fill="{C_CYAN}">温层：CXL 3.0 / 3.1 跨主机内存池化交换网</text>')
    parts.append(f'<text x="28" y="166" font-family="{FONT}" font-size="7.6" fill="{C_SLATE}">• 多头设备(MHD) + 机架级Switch Fabric，170–300ns极低延迟</text>')
    parts.append(f'<text x="28" y="181" font-family="{FONT}" font-size="7.6" fill="{C_SLATE}">• 承接溢出HBM的活跃多轮对话KV Cache，替代昂贵GPU显存扩容</text>')
    parts.append(f'<text x="28" y="196" font-family="{MONO}" font-size="7.3" font-weight="700" fill="{C_NAVY}">代表生态：Astera Labs Scorpio / Samsung CMM-D / 澜起科技</text>')

    parts.append(f'<rect x="378" y="132" width="346" height="82" rx="5" fill="{C_NAVY}"/>')
    parts.append(f'<text x="390" y="150" font-family="{FONT}" font-size="8.8" font-weight="700" fill="#38BDF8">冷层：DeepSeek 3FS (Fire-Flyer File System)</text>')
    parts.append(f'<text x="390" y="166" font-family="{FONT}" font-size="7.6" fill="#E2E8F0">• USRBIO 用户态环形I/O旁路内核FUSE，榨干NVMe SSD集群极限带宽</text>')
    parts.append(f'<text x="390" y="181" font-family="{FONT}" font-size="7.6" fill="#E2E8F0">• 持久化PB级历史KV前缀与长程Agent状态，结合LMCache大幅压低TTFT</text>')
    parts.append(f'<text x="390" y="196" font-family="{MONO}" font-size="7.3" font-weight="700" fill="#FDBA74">实证效果：代码/多轮Agent场景 KV缓存命中率飙升 + 首字延迟锐减</text>')

    # Vertical connectors
    parts.append(f'<line x1="340" y1="108" x2="260" y2="130" stroke="{C_CN}" stroke-width="1.5" marker-end="url(#kv_cn)"/>')
    parts.append(f'<line x1="400" y1="108" x2="480" y2="130" stroke="{C_KR}" stroke-width="1.5" marker-end="url(#kv_kr)"/>')

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.5" fill="{C_MUTED}">系统工程本质：用“廉价DRAM池(CXL) + 极致并发NVMe(3FS) + 分离调度(Mooncake)”破解单卡HBM容量与成本锁死。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_agent_memory_cognitive() -> str:
    """Chart 6 (P.08): Cognitive AI Agent Memory Architecture (Working/Episodic/Semantic/Procedural + Titans)."""
    W, H = 740, 240
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{C_NAVY}">AI认知记忆架构四象限：从“朴素RAG”向“操作系统级虚拟分页 + 测试时记忆”跃迁</text>')

    cols = [
        ("工作记忆 (Working Memory)", "即时上下文窗口 / 物理RAM", "短时Attention + 核心Memory Block", "Letta (MemGPT) 上下文换页", "#EFF6FF", C_US, 16),
        ("情景记忆 (Episodic M_e)", "带时间戳的交互与工具日志", "回答“何时发生了什么错误/轨迹”", "LangGraph Checkpoints / 3FS", "#FFF7ED", C_CN, 195),
        ("语义记忆 (Semantic M_s)", "去重实体关系与双时序图谱", "动态追踪事实有效期，防幻觉覆盖", "Mem0 / Zep (Graphiti时序图谱)", "#F0FDFA", C_KR, 374),
        ("神经长程记忆 (Neural LTM)", "测试时参数动态更新 (TTT)", "Surprise惊奇度指标过滤与巩固", "Google Titans (2M+上下文)", "#F5F3FF", C_PURPLE, 553),
    ]
    for title, role, mech, anchor, bg, col, x in cols:
        parts.append(f'<rect x="{x}" y="38" width="170" height="122" rx="5" fill="{bg}" stroke="{col}" stroke-width="1.4"/>')
        parts.append(f'<text x="{x+85}" y="57" text-anchor="middle" font-family="{FONT}" font-size="8.4" font-weight="700" fill="{col}">{title}</text>')
        parts.append(f'<line x1="{x+10}" y1="65" x2="{x+160}" y2="65" stroke="{col}" stroke-width="0.6" stroke-opacity="0.4"/>')
        parts.append(f'<text x="{x+10}" y="82" font-family="{FONT}" font-size="7.4" font-weight="700" fill="{C_NAVY}">定位：{role}</text>')
        parts.append(f'<text x="{x+10}" y="99" font-family="{FONT}" font-size="7.3" fill="{C_SLATE}">机制：{mech}</text>')
        parts.append(f'<rect x="{x+8}" y="114" width="154" height="36" rx="3" fill="#FFFFFF" stroke="{col}" stroke-width="0.8"/>')
        parts.append(f'<text x="{x+85}" y="129" text-anchor="middle" font-family="{FONT}" font-size="7.1" font-weight="700" fill="{C_MUTED}">代表架构/框架</text>')
        parts.append(f'<text x="{x+85}" y="143" text-anchor="middle" font-family="{MONO}" font-size="7.2" font-weight="700" fill="{col}">{anchor}</text>')

    # Bottom synthesis strip
    parts.append(f'<rect x="16" y="174" width="708" height="40" rx="5" fill="{C_NAVY}"/>')
    parts.append(f'<text x="28" y="191" font-family="{FONT}" font-size="8.6" font-weight="700" fill="#38BDF8">工程演进闭环：海马体式巩固 (Hippocampal Consolidation)</text>')
    parts.append(f'<text x="28" y="206" font-family="{FONT}" font-size="7.7" fill="#E2E8F0">原始情景流 (Episodic) → 异步提炼实体冲突消解 (Mem0/Graphiti) → 高惊奇度样本微调神经记忆权重 (Titans) → 零延迟语义召回</text>')

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.5" fill="{C_MUTED}">商业化价值：无状态Chatbot已成红海；具备跨月级“程序记忆+时序语义图谱”的企业级Agent系统客单价提升3–5倍。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_cim_salary_comparison() -> str:
    """Chart 7 (P.09): US / CN / KR Compensation Comparison across 3 CIM/Memory Tracks ($10K USD)."""
    W, H = 740, 248
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{C_NAVY}">2026 中美韩存算一体与AI记忆架构三大赛道总包薪资中位数（万美元/年，Nominal USD）</text>')

    # Legend
    lx = 470
    for lbl, col in [("美国 (含RSU)", C_US), ("中国 (含稀缺溢价)", C_CN), ("韩国 (含OP分红池)", C_KR)]:
        parts.append(f'<rect x="{lx}" y="12" width="10" height="10" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{lx+14}" y="20" font-family="{FONT}" font-size="7.4" font-weight="700" fill="{C_SLATE}">{lbl}</text>')
        lx += 90

    tracks = [
        ("赛道1: CIM/HBM芯片与工艺架构", [("应届", [20.0, 6.8, 6.5]), ("3-5年", [33.0, 14.0, 11.5]), ("资深/Lead", [52.0, 28.0, 22.0])]),
        ("赛道2: CXL/KV缓存与分布式系统", [("应届", [19.0, 6.5, 6.0]), ("3-5年", [31.0, 13.5, 10.2]), ("资深/Lead", [50.0, 27.0, 18.5])]),
        ("赛道3: Agent记忆引擎与长上下文", [("应届", [18.5, 6.2, 5.8]), ("3-5年", [30.0, 12.8, 9.5]), ("资深/Lead", [48.0, 25.5, 17.0])]),
    ]

    pw, ph = 224, 174
    max_v = 56.0
    for idx, (tname, tiers) in enumerate(tracks):
        px = 16 + idx * 242
        py = 36
        parts.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')
        parts.append(f'<text x="{px+pw/2}" y="{py+16}" text-anchor="middle" font-family="{FONT}" font-size="8.2" font-weight="700" fill="{C_NAVY}">{tname}</text>')

        chart_y0 = py + 150
        chart_h = 116
        for gv in [15, 30, 45]:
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
                parts.append(f'<text x="{bx+6}" y="{by-3:.1f}" text-anchor="middle" font-family="{MONO}" font-size="6.4" font-weight="700" fill="{col}">{val:.0f}</text>')
            parts.append(f'<text x="{gx+20}" y="{chart_y0+13}" text-anchor="middle" font-family="{FONT}" font-size="7.4" font-weight="700" fill="{C_SLATE}">{tlbl}</text>')

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.5" fill="{C_MUTED}">注：中国资深HBM/存算架构师（华为/长鑫/独角兽）受国产替代“2–3×挖角乘数”拉动；韩国SK海力士10%营业利润分红池使核心岗峰值可达$40–50万。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_cim_lab_heatmap() -> str:
    """Chart 8 (P.10): Global Top 10 CIM & AI Memory Labs 5-Dimension Heatmap."""
    W, H = 740, 268
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{C_NAVY}">全球十大存算一体与AI记忆架构顶尖实验室五维评估热力图（0–10分）</text>')

    cols = ["数字/模拟CIM电路", "HBM/3D器件封装", "CXL/分布式KV", "认知记忆/长文本", "流片/产业转化"]
    labs = [
        ("US", "Stanford (Horowitz/Rain/SAIL)", [9.7, 9.2, 9.6, 9.8, 9.7]),
        ("US", "MIT CSAIL (Sze/Han/Eyeriss)", [9.8, 9.0, 9.4, 9.5, 9.5]),
        ("US", "UC Berkeley (SkyLab/vLLM/BAIR)", [8.8, 8.6, 10.0, 9.7, 9.8]),
        ("US", "Princeton (Verma/EnCharge系)", [9.9, 8.8, 8.7, 8.6, 9.6]),
        ("US", "Georgia Tech (Yu Shimeng CIM)", [9.7, 9.6, 8.5, 8.2, 9.2]),
        ("US", "CMU (Mutlu PIM/Ramulator)", [9.4, 9.5, 9.8, 8.8, 9.3]),
        ("CH", "ETH Zürich (Benini PULP/D-IMC)", [9.6, 8.9, 9.2, 8.5, 9.4]),
        ("KR", "KAIST (Joungho Kim HBM-PIM)", [9.2, 10.0, 8.9, 8.3, 9.9]),
        ("KR", "SNU 首尔大 (HBM/CXL架构)", [9.0, 9.7, 9.1, 8.4, 9.6]),
        ("CN", "清华/南科大 (AIM+EEE+SME协同)", [9.3, 9.1, 9.2, 9.0, 9.5]),
    ]

    x0, y0 = 248, 48
    cw, rh = 94, 20

    for j, c in enumerate(cols):
        parts.append(f'<text x="{x0 + j*cw + cw/2}" y="{y0-8}" text-anchor="middle" font-family="{FONT}" font-size="7.8" font-weight="700" fill="{C_NAVY}">{c}</text>')

    def cell_color(v: float) -> tuple[str, str]:
        if v >= 9.6:
            return "#0B132B", "#FFFFFF"
        if v >= 9.2:
            return "#1D4ED8", "#FFFFFF"
        if v >= 8.7:
            return "#DBEAFE", "#1E3A8A"
        return "#F1F5F9", "#334155"

    reg_col = {"US": C_US, "KR": C_KR, "CN": C_CN, "CH": C_PURPLE}
    for i, (reg, name, scores) in enumerate(labs):
        ry = y0 + i * rh
        parts.append(f'<rect x="16" y="{ry+3}" width="22" height="14" rx="2" fill="{reg_col[reg]}"/>')
        parts.append(f'<text x="27" y="{ry+13}" text-anchor="middle" font-family="{MONO}" font-size="7" font-weight="700" fill="#FFFFFF">{reg}</text>')
        parts.append(f'<text x="44" y="{ry+13}" font-family="{FONT}" font-size="7.8" font-weight="700" fill="{C_SLATE}">{name}</text>')
        for j, sc in enumerate(scores):
            bg, fg = cell_color(sc)
            cx = x0 + j * cw + 3
            parts.append(f'<rect x="{cx}" y="{ry+2}" width="{cw-6}" height="{rh-4}" rx="3" fill="{bg}"/>')
            parts.append(f'<text x="{cx + (cw-6)/2}" y="{ry+13}" text-anchor="middle" font-family="{MONO}" font-size="7.8" font-weight="700" fill="{fg}">{sc:.1f}</text>')

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.5" fill="{C_MUTED}">选校提示：美系偏重“编译器/vLLM/模拟混合CIM流片”，韩系KAIST/SNU拥有全球独一无二的HBM4/CXL晶圆厂联合流片与全额奖学金通道。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_cim_roadmap_gantt() -> str:
    """Chart 9 (P.13): 30-Month SUSTech AIM CIM & AI Memory Execution Gantt."""
    W, H = 740, 236
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.8" font-weight="700" fill="{C_NAVY}">南科大自动化(AIM) 30个月（大二下→大四下）存算一体与AI记忆作战甘特图</text>')

    sems = ["大二下", "大二暑", "大三上", "大三下", "大三暑", "大四上", "大四下"]
    gx, gy, gw = 176, 46, 546
    sw = gw / len(sems)

    for i, s in enumerate(sems):
        sx = gx + i * sw
        parts.append(f'<rect x="{sx:.1f}" y="{gy}" width="{sw:.1f}" height="18" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="0.8"/>')
        parts.append(f'<text x="{sx+sw/2:.1f}" y="{gy+12}" text-anchor="middle" font-family="{FONT}" font-size="7.8" font-weight="700" fill="{C_NAVY}">{s}</text>')

    lanes = [
        ("硬件与CIM电路线", C_US, [
            (0, 1.5, "跨修数字IC/Verilog与计组"),
            (1.5, 3.5, "Ramulator2建模 + 28nm SRAM-CIM仿真"),
            (3.5, 5.5, "参与EEE/SME流片或FPGA原型验证"),
            (5.5, 7.0, "ISSCC/ISCA论文冲刺"),
        ]),
        ("系统与KV池化线", C_CN, [
            (0.2, 2.0, "C++20/CUDA编程 + FlashAttention复现"),
            (2.0, 4.2, "vLLM/SGLang + Mooncake源码魔改"),
            (4.2, 6.0, "CXL/3FS 异构KV卸载基准测试"),
            (6.0, 7.0, "MLSys/OSDI开源贡献"),
        ]),
        ("认知记忆算法线", C_KR, [
            (0.5, 2.2, "Agent Memory综述 + Mem0复现"),
            (2.2, 4.4, "Graphiti时序图谱 + Titans测试时记忆"),
            (4.4, 6.5, "多智能体长程记忆系统落地"),
        ]),
        ("实习与深造跃迁", C_PURPLE, [
            (1.0, 2.0, "进AIM/EEE课题组"),
            (2.8, 4.0, "深圳后摩/亿铸/华为实习"),
            (4.0, 5.2, "US/KAIST暑研套磁"),
            (5.2, 7.0, "PhD/MS Offer收割"),
        ]),
    ]

    ry = gy + 24
    for lname, col, bars in lanes:
        parts.append(f'<rect x="16" y="{ry}" width="708" height="34" fill="#FAFAFA" stroke="#E2E8F0" stroke-width="0.8"/>')
        parts.append(f'<text x="24" y="{ry+20}" font-family="{FONT}" font-size="8" font-weight="700" fill="{col}">{lname}</text>')
        for s_idx, e_idx, btxt in bars:
            bx = gx + s_idx * sw + 2
            bw = (e_idx - s_idx) * sw - 4
            parts.append(f'<rect x="{bx:.1f}" y="{ry+6}" width="{bw:.1f}" height="22" rx="3" fill="{col}" fill-opacity="0.16" stroke="{col}" stroke-width="1.1"/>')
            parts.append(f'<text x="{bx+bw/2:.1f}" y="{ry+20}" text-anchor="middle" font-family="{FONT}" font-size="6.9" font-weight="700" fill="{C_NAVY}">{btxt}</text>')
        ry += 37

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.5" fill="{C_MUTED}">执行原则：每周五提交可运行Artifact（Verilog仿真波形 / CUDA算子Kernel / KV吞吐Benchmark），拒绝无产出的纯理论阅读。</text>')
    parts.append('</svg>')
    return "\n".join(parts)
