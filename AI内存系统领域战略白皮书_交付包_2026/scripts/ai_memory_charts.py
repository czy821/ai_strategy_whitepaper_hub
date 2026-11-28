# -*- coding: utf-8 -*-
"""
Vector SVG chart generators for the 2026-2035 AI Memory Systems Whitepaper:
Industry, Compensation, Global Universities/Labs, and Self-Study Roadmap.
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


def svg_memory_hierarchy_wall() -> str:
    """Chart 1 (P.03): 4-Tier AI Memory System Hierarchy & Roofline Arithmetic Intensity."""
    W, H = 740, 250
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">AI内存系统四级存储剪刀差与“存储墙”第一性原理（2026–2035基线）</text>')

    tiers = [
        ("L0 片上SRAM / Tensor Memory", "20–80 TB/s · ~100MB", "算子融合 / FlashAttention-3 / TMEM片上驻留，避免HBM往返", "#EFF6FF", C_US, 36),
        ("L1 HBM4 / GDDR7 / 定制Base Die", "8–16 TB/s/卡 · 192–288GB", "模型权重 + 活跃热KV Cache；2048-bit超宽总线与4nm逻辑底片", "#FFF7ED", C_CN, 81),
        ("L2 CXL 3.1 / SOCAMM2 内存池", "0.4–1.2 TB/s · 2–16TB/节点", "170–300ns跨机架温KV共享 + CPU扩展内存(SOCAMM2高密度低功耗)", "#F0FDFA", C_KR, 126),
        ("L3 分布式NVMe / DeepSeek 3FS", "0.1–0.4 TB/s · PB级持久化", "USRBIO用户态环形I/O旁路FUSE + GDS零拷贝，承接冷KV前缀池", "#F8FAFC", "#475569", 171),
    ]
    for title, spec, desc, bg, stroke, y in tiers:
        parts.append(f'<rect x="16" y="{y}" width="450" height="38" rx="4" fill="{bg}" stroke="{stroke}" stroke-width="1.3"/>')
        parts.append(f'<text x="25" y="{y+15}" font-family="{FONT}" font-size="8.6" font-weight="700" fill="{stroke}">{title}</text>')
        parts.append(f'<text x="456" y="{y+15}" text-anchor="end" font-family="{MONO}" font-size="7.6" font-weight="700" fill="{C_NAVY}">{spec}</text>')
        parts.append(f'<text x="25" y="{y+30}" font-family="{FONT}" font-size="7.4" fill="{C_SLATE}">{desc}</text>')

    # Right: Memory Wall Physics Panel
    parts.append(f'<rect x="480" y="36" width="244" height="173" rx="5" fill="{C_NAVY}"/>')
    parts.append(f'<text x="493" y="54" font-family="{FONT}" font-size="9.2" font-weight="700" fill="#38BDF8">为什么AI内存系统成为核心卡点？</text>')

    metrics = [
        (">70%", "Decode阶段访存受限耗时", "算存比极低，GPU算力核大面积空转", C_CN),
        (">90%", "系统总能耗中的数据搬运占比", "数据移动能耗比FP16乘加高百倍", "#F59E0B"),
        ("20× vs 2×", "每两年算力增长 vs 内存带宽", "硬件剪刀差迫使软件+互连协同破壁", "#34D399"),
        ("10×+", "百万Token推理KV容量膨胀", "长上下文与Agent并发撑爆单卡HBM", "#60A5FA"),
    ]
    my = 68
    for val, lbl, sub, col in metrics:
        parts.append(f'<rect x="493" y="{my}" width="58" height="26" rx="3" fill="rgba(255,255,255,0.08)" stroke="{col}" stroke-width="1"/>')
        parts.append(f'<text x="522" y="{my+17}" text-anchor="middle" font-family="{MONO}" font-size="8.2" font-weight="700" fill="{col}">{val}</text>')
        parts.append(f'<text x="559" y="{my+11}" font-family="{FONT}" font-size="7.8" font-weight="700" fill="#F8FAFC">{lbl}</text>')
        parts.append(f'<text x="559" y="{my+23}" font-family="{FONT}" font-size="6.9" fill="#94A3B8">{sub}</text>')
        my += 34

    parts.append(f'<text x="16" y="{H-9}" font-family="{FONT}" font-size="7.4" fill="{C_MUTED}">Roofline第一性原理：当Arithmetic Intensity (FLOPs/Byte) 低于硬件拐点时，提升GPU峰值算力毫无收益，唯有“增带宽、扩池化、减搬运”。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_memory_industry_shares_and_market() -> str:
    """Chart 2 (P.04): HBM4 Oligopoly Market Share (2026 Q2) + 5 AI Memory Segments 2035 TAM ($B)."""
    W, H = 740, 246
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">AI内存系统硬件寡头格局（2026 Q2 HBM份额）与五大细分赛道 2035 市场规模 ($B)</text>')

    # Left Box: HBM Oligopoly & ASP Jump
    parts.append(f'<rect x="16" y="34" width="320" height="184" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')
    parts.append(f'<text x="28" y="52" font-family="{FONT}" font-size="8.6" font-weight="700" fill="{C_NAVY}">2026 Q2 全球 HBM 营收份额（韩国合计 83%）</text>')

    shares = [
        ("SK海力士 (TSMC Base Die协同)", 50, C_KR, "Rubin首批HBM4主力供应商，稳居全球第一"),
        ("三星电子 (4nm自有代工追赶)", 33, C_CYAN, "HBM4良率突破后年底目标冲击~38%"),
        ("美光 Micron (高能效HBM3E/4)", 18, C_US, "深度绑定美系云厂商与英伟达高能效SKU"),
    ]
    by = 66
    for name, pct, col, note in shares:
        parts.append(f'<text x="28" y="{by+10}" font-family="{FONT}" font-size="7.8" font-weight="700" fill="{C_SLATE}">{name}</text>')
        parts.append(f'<rect x="28" y="{by+15}" width="215" height="12" rx="2" fill="#E2E8F0"/>')
        bw = 215 * pct / 60.0
        parts.append(f'<rect x="28" y="{by+15}" width="{bw:.1f}" height="12" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{28+bw+6:.1f}" y="{by+24}" font-family="{MONO}" font-size="8" font-weight="700" fill="{col}">{pct}%</text>')
        parts.append(f'<text x="28" y="{by+37}" font-family="{FONT}" font-size="6.9" fill="{C_MUTED}">{note}</text>')
        by += 43

    parts.append(f'<rect x="28" y="194" width="296" height="16" rx="3" fill="{C_NAVY}"/>')
    parts.append(f'<text x="176" y="205" text-anchor="middle" font-family="{MONO}" font-size="7.4" font-weight="700" fill="#FDBA74">ASP单价跳升：HBM3E (~$15.5/GB) → HBM4 (~$31.5/GB, ~2×)</text>')

    # Right Box: 5 Segments 2035 TAM ($B) & CAGR
    parts.append(f'<rect x="350" y="34" width="374" height="184" rx="5" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>')
    parts.append(f'<text x="364" y="52" font-family="{FONT}" font-size="8.6" font-weight="700" fill="{C_NAVY}">AI内存系统五大赛道 2035年预估规模 ($B) 与复合增速</text>')

    segs = [
        ("HBM4/4E/5与定制Base Die", 145, "CAGR 16%", C_KR),
        ("CXL 3.1/3.2 互联与内存池化", 72, "CAGR 37%", C_US),
        ("AI服务器 LPDDR5X / SOCAMM2", 64, "CAGR 17%", C_CYAN),
        ("分布式KV缓存与推理存储栈", 54, "CAGR 35%", C_CN),
        ("HBM-PIM / CXL-PNM 近存计算", 42, "CAGR 42%", C_EU),
    ]
    sy = 68
    for sname, tam, cagr, col in segs:
        parts.append(f'<text x="362" y="{sy+11}" font-family="{FONT}" font-size="7.5" font-weight="700" fill="{C_SLATE}">{sname}</text>')
        bar_max = 108.0
        bx0 = 514
        bw = bar_max * (tam / 150.0)
        parts.append(f'<rect x="{bx0}" y="{sy+2}" width="{bar_max:.0f}" height="12" rx="2" fill="#F1F5F9"/>')
        parts.append(f'<rect x="{bx0}" y="{sy+2}" width="{bw:.1f}" height="12" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{bx0+bar_max+6:.1f}" y="{sy+11}" font-family="{MONO}" font-size="7.4" font-weight="700" fill="{col}">${tam}B</text>')
        parts.append(f'<text x="716" y="{sy+11}" text-anchor="end" font-family="{MONO}" font-size="6.9" font-weight="700" fill="{C_MUTED}">{cagr}</text>')
        sy += 29

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.4" fill="{C_MUTED}">来源：Counterpoint Research (2026 Q2)、TrendForce、Astera Labs 2026路线图及各赛道公开预测汇总。CXL与KV软件系统增速最高(35%+)。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_kv_inference_memory_stack() -> str:
    """Chart 3 (P.05): Disaggregated AI Inference Memory Stack (Dynamo/NIXL + LMCache + Mooncake + 3FS)."""
    W, H = 740, 244
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">软件定义AI内存全链路：Dynamo/NIXL × LMCache × Mooncake × DeepSeek 3FS 分离式KV架构</text>')

    parts.append('<defs>'
                 '<marker id="ms_us" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M 0 1 L 10 5 L 0 9 z" fill="#1D4ED8"/></marker>'
                 '<marker id="ms_cn" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M 0 1 L 10 5 L 0 9 z" fill="#D95D24"/></marker>'
                 '<marker id="ms_kr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M 0 1 L 10 5 L 0 9 z" fill="#0F766E"/></marker>'
                 '</defs>')

    top_boxes = [
        (16, 38, 204, 68, "#EFF6FF", C_US, "Prefill 集群 (Compute-Bound)", "• 高FLOPS卡专注长Prompt并行计算", "• 计算Radix/前缀哈希索引并生成KV块"),
        (268, 38, 204, 68, "#FFF7ED", C_CN, "NIXL + Dynamo KVBM 传输编排", "• NVIDIA开源NIXL统一RDMA/NVLink/NVMe", "• 点对点零拷贝直传，屏蔽异构网卡差异"),
        (520, 38, 204, 68, "#F0FDFA", C_KR, "Decode 集群 (Memory-Bound)", "• 高带宽HBM4/SOCAMM2节点专注生成", "• 按需拉取KV，消除Prefill抢占卡顿"),
    ]
    for x, y, w, h, bg, col, t, l1, l2 in top_boxes:
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{bg}" stroke="{col}" stroke-width="1.5"/>')
        parts.append(f'<text x="{x+w/2}" y="{y+18}" text-anchor="middle" font-family="{FONT}" font-size="8.4" font-weight="700" fill="{col}">{t}</text>')
        parts.append(f'<text x="{x+10}" y="{y+37}" font-family="{FONT}" font-size="7.3" fill="{C_SLATE}">{l1}</text>')
        parts.append(f'<text x="{x+10}" y="{y+53}" font-family="{FONT}" font-size="7.3" fill="{C_SLATE}">{l2}</text>')

    parts.append(f'<line x1="220" y1="72" x2="266" y2="72" stroke="{C_US}" stroke-width="1.8" marker-end="url(#ms_us)"/>')
    parts.append(f'<line x1="472" y1="72" x2="518" y2="72" stroke="{C_CN}" stroke-width="1.8" marker-end="url(#ms_cn)"/>')

    # Bottom tier boxes
    parts.append(f'<rect x="16" y="130" width="346" height="84" rx="5" fill="#F8FAFC" stroke="{C_CYAN}" stroke-width="1.4"/>')
    parts.append(f'<text x="28" y="148" font-family="{FONT}" font-size="8.6" font-weight="700" fill="{C_CYAN}">温层池化：LMCache + Mooncake Store + CXL 3.1</text>')
    parts.append(f'<text x="28" y="164" font-family="{FONT}" font-size="7.4" fill="{C_SLATE}">• LMCache(“预计算一次，全局复用”)接入vLLM/Dynamo作为分层路由</text>')
    parts.append(f'<text x="28" y="179" font-family="{FONT}" font-size="7.4" fill="{C_SLATE}">• Mooncake汇聚闲置CPU DRAM与CXL 3.1 Switch池，避免重复Prefill</text>')
    parts.append(f'<text x="28" y="195" font-family="{MONO}" font-size="7.1" font-weight="700" fill="{C_NAVY}">开源协同：vLLM V1 / SGLang RadixCache / Astera Leo X-Series</text>')

    parts.append(f'<rect x="378" y="130" width="346" height="84" rx="5" fill="{C_NAVY}"/>')
    parts.append(f'<text x="390" y="148" font-family="{FONT}" font-size="8.6" font-weight="700" fill="#38BDF8">冷层持久化：DeepSeek 3FS (USRBIO) + GPUDirect Storage</text>')
    parts.append(f'<text x="390" y="164" font-family="{FONT}" font-size="7.4" fill="#E2E8F0">• LMCache原生3FS Connector通过USRBIO用户态环形队列旁路FUSE</text>')
    parts.append(f'<text x="390" y="179" font-family="{FONT}" font-size="7.4" fill="#E2E8F0">• 榨干全闪NVMe阵列带宽，支撑PB级跨天/跨会话历史KV前缀秒级命中</text>')
    parts.append(f'<text x="390" y="195" font-family="{MONO}" font-size="7.1" font-weight="700" fill="#FDBA74">实证收益：多轮Agent与超长代码库场景 TTFT降低50–80% + 显存降本</text>')

    parts.append(f'<line x1="340" y1="106" x2="260" y2="128" stroke="{C_CN}" stroke-width="1.5" marker-end="url(#ms_cn)"/>')
    parts.append(f'<line x1="400" y1="106" x2="480" y2="128" stroke="{C_KR}" stroke-width="1.5" marker-end="url(#ms_kr)"/>')

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.4" fill="{C_MUTED}">工程启示：AI内存系统不再只是硬件芯片，而是“RDMA/CXL传输层 + KV调度器 + 用户态分布式文件系统”的软硬一体协同栈。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_memory_tech_evolution_timeline() -> str:
    """Chart 4 (P.06): 2026-2035 AI Memory Hardware & Software Roadmap."""
    W, H = 740, 224
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">2026–2035 AI内存系统硬件互连与软件架构演进路线图</text>')

    years = ["2026", "2027–2028", "2029–2031", "2032–2035"]
    gx, gy, gw = 148, 40, 574
    cw = gw / len(years)
    for i, yr in enumerate(years):
        x = gx + i * cw
        parts.append(f'<rect x="{x:.1f}" y="{gy}" width="{cw:.1f}" height="18" fill="{C_NAVY}" stroke="#334155" stroke-width="0.6"/>')
        parts.append(f'<text x="{x+cw/2:.1f}" y="{gy+12}" text-anchor="middle" font-family="{MONO}" font-size="7.8" font-weight="700" fill="#F8FAFC">{yr}</text>')

    tracks = [
        ("高带宽堆叠 HBM", C_KR, [
            "HBM4 2048-bit量产 (Base Die定制)",
            "HBM4E 16-Hi 混合键合 + 近存逻辑",
            "HBM5 / 3D堆叠计算直接内嵌",
            "Logic-on-Memory 晶圆级融合",
        ]),
        ("池化互连 CXL/DIMM", C_US, [
            "CXL 3.1 Switch & SOCAMM2导入",
            "CXL 3.2 机架共享池(Astera Leo2)",
            "CXL 4.0 + 光互连CPO内存总线",
            "数据中心全解耦内存操作系统",
        ]),
        ("系统软件 KV Stack", C_CN, [
            "Dynamo-NIXL + LMCache + 3FS",
            "跨集群统一KV语义路由(KVOS)",
            "硬件感知KV压缩与稀疏分页",
            "参数内化记忆(Titans)与池化融合",
        ]),
        ("国内生态与国产化", C_EU, [
            "长鑫DDR5/LPDDR5X + 澜起CXL芯片",
            "昇腾UnifiedBus超节点 + 存算突破",
            "国产3D-DRAM/混合键合自主产能",
            "全栈自主AI内存标准与编译体系",
        ]),
    ]
    ry = gy + 22
    for tname, col, cells in tracks:
        parts.append(f'<rect x="16" y="{ry}" width="128" height="34" rx="3" fill="#F8FAFC" stroke="{col}" stroke-width="1.2"/>')
        parts.append(f'<text x="80" y="{ry+20}" text-anchor="middle" font-family="{FONT}" font-size="7.9" font-weight="700" fill="{col}">{tname}</text>')
        for i, txt in enumerate(cells):
            cx = gx + i * cw + 3
            parts.append(f'<rect x="{cx:.1f}" y="{ry+2}" width="{cw-6:.1f}" height="30" rx="3" fill="{col}" fill-opacity="0.10" stroke="{col}" stroke-width="0.9"/>')
            parts.append(f'<text x="{cx+(cw-6)/2:.1f}" y="{ry+20}" text-anchor="middle" font-family="{FONT}" font-size="6.9" font-weight="700" fill="{C_NAVY}">{txt}</text>')
        ry += 38

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.4" fill="{C_MUTED}">长期趋势：单节点GPU显存不再是绝对边界，2027–2030年“CXL机架内存池 + 定制HBM Base Die + 推理KV操作系统”将迎来最大工程红利。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_memory_salary_benchmarks() -> str:
    """Chart 5 (P.07): US / CN / KR AI Memory Systems Compensation across 3 Job Families ($10K USD)."""
    W, H = 740, 248
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">2026 中美韩 AI内存系统三大核心岗位族总包中位数（万美元/年，Nominal USD）</text>')

    lx = 466
    for lbl, col in [("美国 (含RSU)", C_US), ("中国 (含稀缺溢价)", C_CN), ("韩国 (含OP分红池)", C_KR)]:
        parts.append(f'<rect x="{lx}" y="12" width="10" height="10" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{lx+14}" y="20" font-family="{FONT}" font-size="7.3" font-weight="700" fill="{C_SLATE}">{lbl}</text>')
        lx += 91

    tracks = [
        ("岗位族1: 内存芯片与CXL硬件架构", [("应届", [18.5, 6.0, 8.5]), ("3-5年", [31.0, 13.5, 15.5]), ("资深/Lead", [52.0, 27.5, 26.5])]),
        ("岗位族2: AI推理KV与存储Infra", [("应届", [20.5, 6.8, 6.2]), ("3-5年", [34.5, 15.0, 10.5]), ("资深/Lead", [56.0, 30.0, 19.0])]),
        ("岗位族3: PIM/内存编译器与内核", [("应届", [19.5, 6.2, 7.5]), ("3-5年", [32.0, 13.0, 13.0]), ("资深/Lead", [50.0, 25.0, 22.0])]),
    ]

    pw, ph = 224, 174
    max_v = 66.0
    for idx, (tname, tiers) in enumerate(tracks):
        px = 16 + idx * 242
        py = 36
        parts.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')
        parts.append(f'<text x="{px+pw/2}" y="{py+16}" text-anchor="middle" font-family="{FONT}" font-size="8.1" font-weight="700" fill="{C_NAVY}">{tname}</text>')

        chart_y0 = py + 152
        chart_h = 112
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

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.4" fill="{C_MUTED}">数据锚点：Levels.fyi (2026.11) NVIDIA/Micron/Astera Labs/SK Hynix + 国内澜起/长鑫/大厂Infra校社招口径（汇率1 USD=7.2 CNY=1,400 KRW）。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_memory_comp_structure_ppp() -> str:
    """Chart 6 (P.08): Pay Structure Decomposition & Nominal USD vs After-Tax PPP Index."""
    W, H = 740, 226
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">三国AI内存工程师薪酬结构拆解（Base/奖金/股权）与税后购买力平价(PPP)校正</text>')

    # Left: Stacked horizontal bar chart of comp structure
    parts.append(f'<rect x="16" y="34" width="366" height="162" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>')
    parts.append(f'<text x="28" y="52" font-family="{FONT}" font-size="8.5" font-weight="700" fill="{C_NAVY}">典型骨干岗总包构成比例（%）</text>')

    # Legend
    legs = [("固定Base", "#334155"), ("现金/OP分红", "#0F766E"), ("RSU/股权", "#1D4ED8")]
    lx = 196
    for lbl, col in legs:
        parts.append(f'<rect x="{lx}" y="44" width="9" height="9" rx="1.5" fill="{col}"/>')
        parts.append(f'<text x="{lx+12}" y="52" font-family="{FONT}" font-size="7" fill="{C_SLATE}">{lbl}</text>')
        lx += 62

    rows = [
        ("美国NVIDIA/Astera", 34, 10, 56),
        ("中国Infra(字节/华为)", 58, 22, 20),
        ("中国IC(澜起/长鑫)", 62, 26, 12),
        ("韩国SK海力士(含OP)", 44, 52, 4),
    ]
    ry = 68
    bw_tot = 220
    for lbl, p_base, p_bon, p_eq in rows:
        parts.append(f'<text x="28" y="{ry+14}" font-family="{FONT}" font-size="7.6" font-weight="700" fill="{C_SLATE}">{lbl}</text>')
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

    # Right: Nominal vs After-Tax PPP Bar Comparison (Index Silicon Valley = 100)
    parts.append(f'<rect x="396" y="34" width="328" height="162" rx="5" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>')
    parts.append(f'<text x="410" y="52" font-family="{FONT}" font-size="8.5" font-weight="700" fill="{C_NAVY}">骨干岗名义美元 vs 税后PPP真实购买力指数</text>')

    cities = [
        ("硅谷 (NVIDIA/Micron)", 100, 100, C_US),
        ("深圳/上海 (核心Infra)", 42, 74, C_CN),
        ("首尔/板桥 (SK Hynix)", 46, 62, C_KR),
    ]
    cy = 72
    for cname, nom, ppp, col in cities:
        parts.append(f'<text x="408" y="{cy+10}" font-family="{FONT}" font-size="7.6" font-weight="700" fill="{C_SLATE}">{cname}</text>')
        # Nominal bar
        nw = 136 * nom / 100.0
        pw = 136 * ppp / 100.0
        parts.append(f'<rect x="524" y="{cy}" width="{nw:.1f}" height="9" rx="1.5" fill="#94A3B8"/>')
        parts.append(f'<text x="{524+nw+5:.1f}" y="{cy+8}" font-family="{MONO}" font-size="6.8" fill="#475569">名义 {nom}</text>')
        parts.append(f'<rect x="524" y="{cy+12}" width="{pw:.1f}" height="10" rx="1.5" fill="{col}"/>')
        parts.append(f'<text x="{524+pw+5:.1f}" y="{cy+20}" font-family="{MONO}" font-size="7.2" font-weight="700" fill="{col}">PPP {ppp}</text>')
        cy += 40

    parts.append(f'<text x="16" y="{H-8}" font-family="{FONT}" font-size="7.4" fill="{C_MUTED}">PPP校准说明：计入加州约38%综合边际税+高房租生活成本、深圳/上海15%大湾区/个税优惠与生活成本、韩国SK海力士无上限OP分红池周期特征。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_global_memory_labs_heatmap() -> str:
    """Chart 7 (P.10): Global Top 12 AI Memory Systems Labs 5-Dimension Heatmap."""
    W, H = 740, 286
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">全球十二大 AI 内存系统顶尖名校实验室五维评估热力图（0–10分）</text>')

    cols = ["DRAM/HBM与PIM", "CXL/内存池化", "KV与推理存储", "电路/流片支撑", "产业直通与ROI"]
    labs = [
        ("EU", "ETH Zürich (SAFARI / SPCL)", [10.0, 9.5, 9.0, 9.2, 9.7]),
        ("US", "UIUC (S.Ghose / N.S.Kim)", [9.8, 9.7, 9.1, 9.5, 9.4]),
        ("US", "UC Berkeley (SkyLab / SLICE)", [8.6, 9.4, 10.0, 9.2, 9.8]),
        ("US", "Stanford (Kozyrakis / Horowitz)", [9.2, 9.9, 9.5, 9.8, 9.7]),
        ("US", "MIT CSAIL (Sze / Han / Sanchez)", [9.4, 9.1, 9.4, 9.6, 9.5]),
        ("US", "CMU (PDL / Beckmann / ECE)", [9.5, 9.6, 9.7, 9.0, 9.4]),
        ("US", "Georgia Tech (Qureshi / Yu)", [9.7, 9.3, 8.6, 9.5, 9.2]),
        ("KR", "KAIST (CAMELab / TERA Lab)", [9.9, 9.8, 8.9, 9.8, 10.0]),
        ("KR", "SNU 首尔大 (J.Kim / J.W.Lee)", [9.6, 9.5, 8.8, 9.6, 9.6]),
        ("CN", "清华 MADSys (Mooncake发源地)", [8.7, 9.5, 10.0, 8.8, 9.6]),
        ("CN", "上交 IPADS (陈海波系统团队)", [8.8, 9.3, 9.6, 8.6, 9.5]),
        ("CN", "华科 WNLO / 南科大协同", [9.4, 9.0, 9.1, 9.2, 9.4]),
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
        parts.append(f'<text x="44" y="{ry+12}" font-family="{FONT}" font-size="7.6" font-weight="700" fill="{C_SLATE}">{name}</text>')
        for j, sc in enumerate(scores):
            bg, fg = cell_color(sc)
            cx = x0 + j * cw + 3
            parts.append(f'<rect x="{cx}" y="{ry+1.5}" width="{cw-6}" height="{rh-3.5}" rx="3" fill="{bg}"/>')
            parts.append(f'<text x="{cx + (cw-6)/2}" y="{ry+11.5}" text-anchor="middle" font-family="{MONO}" font-size="7.5" font-weight="700" fill="{fg}">{sc:.1f}</text>')

    parts.append(f'<text x="16" y="{H-7}" font-family="{FONT}" font-size="7.3" fill="{C_MUTED}">选校坐标：欧洲ETH/美系UIUC-CMU统领DRAM/PIM原研；Berkeley/清华MADSys统领KV推理系统；KAIST/SNU独占HBM4产学研全奖通道。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_self_study_skill_tree() -> str:
    """Chart 8 (P.13): Four-Layer AI Memory Systems Self-Study & Open-Source Tooling Tree."""
    W, H = 740, 236
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">AI内存系统四层硬核自学与开源工具树（从硬件周期仿真到分布式KV系统）</text>')

    cols = [
        ("L1 硬件与周期仿真层", "零GPU可上手 · 物理直觉", "CMU-SAFARI/ramulator2\nCXLMemSim / DRAMSim3\nVerilator + Chisel/Verilog", "扩展HBM4/CXL延迟模型", "#EFF6FF", C_US, 16),
        ("L2 GPU算子与访存优化", "单卡可实践 · Roofline", "srush/GPU-Puzzles\ntriton-lang / CUTLASS\nNsight Compute (ncu)", "手写Flash/PagedAttention", "#FFF7ED", C_CN, 195),
        ("L3 推理KV与池化引擎", "高薪Infra核心 · 必读源码", "vLLM V1 / SGLang\nkvcache-ai/Mooncake\nLMCache / NVIDIA NIXL", "提交PR + TTFT压测基准", "#F0FDFA", C_KR, 374),
        ("L4 OS内核与存储旁路", "系统级护城河 · 极高门槛", "DeepSeek 3FS (USRBIO)\nLinux io_uring / libibverbs\nGPUDirect Storage (GDS)", "复现零拷贝KV持久化通道", "#F5F3FF", C_EU, 553),
    ]
    for title, sub, repos, out, bg, col, x in cols:
        parts.append(f'<rect x="{x}" y="36" width="171" height="132" rx="5" fill="{bg}" stroke="{col}" stroke-width="1.4"/>')
        parts.append(f'<text x="{x+85.5}" y="54" text-anchor="middle" font-family="{FONT}" font-size="8.2" font-weight="700" fill="{col}">{title}</text>')
        parts.append(f'<text x="{x+85.5}" y="67" text-anchor="middle" font-family="{FONT}" font-size="6.9" font-weight="700" fill="{C_MUTED}">{sub}</text>')
        parts.append(f'<line x1="{x+10}" y1="73" x2="{x+161}" y2="73" stroke="{col}" stroke-width="0.6" stroke-opacity="0.4"/>')
        ry = 87
        for line in repos.split("\n"):
            parts.append(f'<text x="{x+10}" y="{ry}" font-family="{MONO}" font-size="6.9" font-weight="700" fill="{C_NAVY}">• {line}</text>')
            ry += 14
        parts.append(f'<rect x="{x+8}" y="134" width="155" height="27" rx="3" fill="#FFFFFF" stroke="{col}" stroke-width="0.9"/>')
        parts.append(f'<text x="{x+85.5}" y="151" text-anchor="middle" font-family="{FONT}" font-size="7.1" font-weight="700" fill="{col}">产出: {out}</text>')

    parts.append(f'<rect x="16" y="180" width="708" height="32" rx="4" fill="{C_NAVY}"/>')
    parts.append(f'<text x="370" y="200" text-anchor="middle" font-family="{FONT}" font-size="7.9" font-weight="700" fill="#F8FAFC">黄金组合策略：以“L2+L3 (Triton + vLLM/LMCache/Mooncake)”为主干，向下扎穿L1仿真(Ramulator2)或L4存储I/O(3FS/RDMA)</text>')
    parts.append(f'<text x="16" y="{H-7}" font-family="{FONT}" font-size="7.3" fill="{C_MUTED}">避坑提示：切忌只背体系结构名词不动手——每个工具层都应留下可复现的Profile截图、Benchmark曲线或GitHub开源PR记录。</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def svg_sustech_memory_gantt() -> str:
    """Chart 9 (P.14): 30-Month SUSTech AIM AI Memory Systems Tactical Gantt."""
    W, H = 740, 236
    parts = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;">']
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>')
    parts.append(f'<text x="16" y="21" font-family="{FONT}" font-size="10.6" font-weight="700" fill="{C_NAVY}">南科大自动化(AIM) 30个月（大二下→大四下）AI内存系统进阶作战甘特图</text>')

    sems = ["大二下", "大二暑", "大三上", "大三下", "大三暑", "大四上", "大四下"]
    gx, gy, gw = 174, 42, 548
    sw = gw / len(sems)

    for i, s in enumerate(sems):
        sx = gx + i * sw
        parts.append(f'<rect x="{sx:.1f}" y="{gy}" width="{sw:.1f}" height="18" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="0.8"/>')
        parts.append(f'<text x="{sx+sw/2:.1f}" y="{gy+12}" text-anchor="middle" font-family="{FONT}" font-size="7.8" font-weight="700" fill="{C_NAVY}">{s}</text>')

    lanes = [
        ("跨修硬核课基石", C_US, [
            (0, 1.8, "CSAPP + 操作系统 + CSE计组"),
            (1.8, 3.6, "EEE数字IC + Onur Mutlu内存课"),
            (3.6, 5.5, "Stanford CS149/CS336 + 并行系统"),
            (5.5, 7.0, "毕业设计(软硬协同)"),
        ]),
        ("内存仿真与算子线", C_CN, [
            (0.2, 2.0, "C++20 + GPU-Puzzles + Ramulator2"),
            (2.0, 4.2, "Triton算子 + CXLMemSim池化仿真"),
            (4.2, 6.2, "NIXL / io_uring / 3FS微基准复现"),
        ]),
        ("KV推理系统开源线", C_KR, [
            (1.0, 2.8, "vLLM / SGLang 源码精读"),
            (2.8, 4.8, "LMCache + Mooncake 压测与魔改"),
            (4.8, 7.0, "向vLLM/LMCache提交PR + 顶会实验"),
        ]),
        ("科研实习与升学跃迁", C_EU, [
            (0.8, 2.2, "进AIM/EEE/SME导师组"),
            (2.6, 4.0, "深圳澜起/华为/腾讯实习"),
            (4.0, 5.2, "ETH/UIUC/KAIST暑研套磁"),
            (5.2, 7.0, "PhD/MS/SP收割"),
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

    parts.append(f'<text x="16" y="{H-7}" font-family="{FONT}" font-size="7.3" fill="{C_MUTED}">执行铁律：坚持“周五微交付协议”（每周五产出可运行Benchmark/Profiling报告/开源Commit），用实证工程Artifact打动名校PI与大厂面试官。</text>')
    parts.append('</svg>')
    return "\n".join(parts)
