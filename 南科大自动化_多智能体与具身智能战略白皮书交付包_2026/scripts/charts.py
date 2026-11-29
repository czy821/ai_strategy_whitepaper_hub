# -*- coding: utf-8 -*-
"""10 Pure-Vector SVG Chart Generators for the 2026 Multi-Agent x Embodied AI Whitepaper."""


def svg_cover_convergence() -> str:
    """Cover hero schematic: Digital Multi-Agent Swarm x Physical Embodied Robotics."""
    return """
    <svg viewBox="0 0 670 215" width="100%" height="215" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="gAmber" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="#F59E0B" stop-opacity="0.28"/>
          <stop offset="100%" stop-color="#D97706" stop-opacity="0.06"/>
        </linearGradient>
        <linearGradient id="gTeal" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="#14B8A6" stop-opacity="0.28"/>
          <stop offset="100%" stop-color="#0F766E" stop-opacity="0.06"/>
        </linearGradient>
        <linearGradient id="gBridge" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stop-color="#F59E0B"/>
          <stop offset="100%" stop-color="#14B8A6"/>
        </linearGradient>
      </defs>

      <!-- Subtle grid lines -->
      <g stroke="#334155" stroke-opacity="0.25" stroke-width="0.6">
        <line x1="0" y1="54" x2="670" y2="54"/>
        <line x1="0" y1="108" x2="670" y2="108"/>
        <line x1="0" y1="162" x2="670" y2="162"/>
      </g>

      <!-- Left Panel: Digital World Multi-Agent -->
      <rect x="10" y="16" width="225" height="182" rx="10" fill="url(#gAmber)" stroke="#F59E0B" stroke-width="1.2"/>
      <text x="24" y="37" fill="#FCD34D" font-size="11" font-weight="700">DIGITAL WORLD · 数字世界</text>
      <text x="24" y="53" fill="#FFFFFF" font-size="13" font-weight="700">多智能体协同大脑 (System 2)</text>

      <!-- Agent Nodes -->
      <rect x="24" y="68" width="92" height="34" rx="5" fill="#0F172A" stroke="#F59E0B" stroke-width="0.9"/>
      <text x="70" y="83" text-anchor="middle" fill="#F8FAFC" font-size="9.5" font-weight="700">任务规划 Agent</text>
      <text x="70" y="96" text-anchor="middle" fill="#94A3B8" font-size="8">长程推理 / 分解</text>

      <rect x="128" y="68" width="93" height="34" rx="5" fill="#0F172A" stroke="#F59E0B" stroke-width="0.9"/>
      <text x="174" y="83" text-anchor="middle" fill="#F8FAFC" font-size="9.5" font-weight="700">代码/工具 Agent</text>
      <text x="174" y="96" text-anchor="middle" fill="#94A3B8" font-size="8">MCP / 仿真验证</text>

      <rect x="24" y="114" width="92" height="34" rx="5" fill="#0F172A" stroke="#F59E0B" stroke-width="0.9"/>
      <text x="70" y="129" text-anchor="middle" fill="#F8FAFC" font-size="9.5" font-weight="700">群智调度 Agent</text>
      <text x="70" y="142" text-anchor="middle" fill="#94A3B8" font-size="8">A2A 多机协同</text>

      <rect x="128" y="114" width="93" height="34" rx="5" fill="#0F172A" stroke="#F59E0B" stroke-width="0.9"/>
      <text x="174" y="129" text-anchor="middle" fill="#F8FAFC" font-size="9.5" font-weight="700">世界模型记忆</text>
      <text x="174" y="142" text-anchor="middle" fill="#94A3B8" font-size="8">物理先验 / 纠偏</text>

      <text x="122" y="176" text-anchor="middle" fill="#FDE68A" font-size="9">语义推理 · 0.2–2 Hz · 云边协同</text>

      <!-- Center Bridge -->
      <rect x="255" y="48" width="160" height="118" rx="9" fill="#0B1120" stroke="url(#gBridge)" stroke-width="1.6"/>
      <text x="335" y="70" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700">高附加值交汇层</text>
      <text x="335" y="87" text-anchor="middle" fill="#FCD34D" font-size="9.2" font-weight="700">MCP / A2A 协议总线</text>
      <line x1="272" y1="96" x2="398" y2="96" stroke="#334155" stroke-width="1"/>
      <text x="335" y="112" text-anchor="middle" fill="#5EEAD4" font-size="9.2" font-weight="700">VLA / 世界动作模型</text>
      <text x="335" y="127" text-anchor="middle" fill="#CBD5E1" font-size="8.2">π0.5 · GR00T N1.7 · Gemini</text>
      <text x="335" y="142" text-anchor="middle" fill="#CBD5E1" font-size="8.2">Sim2Real 闭环数据飞轮</text>
      <text x="335" y="157" text-anchor="middle" fill="#94A3B8" font-size="8">← 价值捕获率最高层 →</text>

      <!-- Arrows -->
      <path d="M 235 90 L 253 90" stroke="#F59E0B" stroke-width="2" marker-end="none"/>
      <polygon points="254,90 247,86 247,94" fill="#F59E0B"/>
      <path d="M 253 125 L 235 125" stroke="#14B8A6" stroke-width="1.5" stroke-dasharray="3,2"/>
      <polygon points="234,125 241,121 241,129" fill="#14B8A6"/>

      <path d="M 415 90 L 433 90" stroke="#14B8A6" stroke-width="2"/>
      <polygon points="434,90 427,86 427,94" fill="#14B8A6"/>
      <path d="M 433 125 L 415 125" stroke="#F59E0B" stroke-width="1.5" stroke-dasharray="3,2"/>
      <polygon points="414,125 421,121 421,129" fill="#F59E0B"/>

      <!-- Right Panel: Physical World Embodied Robot -->
      <rect x="435" y="16" width="225" height="182" rx="10" fill="url(#gTeal)" stroke="#14B8A6" stroke-width="1.2"/>
      <text x="449" y="37" fill="#5EEAD4" font-size="11" font-weight="700">PHYSICAL WORLD · 物理世界</text>
      <text x="449" y="53" fill="#FFFFFF" font-size="13" font-weight="700">具身机器人集群 (System 1)</text>

      <rect x="449" y="68" width="93" height="34" rx="5" fill="#0F172A" stroke="#14B8A6" stroke-width="0.9"/>
      <text x="495" y="83" text-anchor="middle" fill="#F8FAFC" font-size="9.5" font-weight="700">全身运控 WBC</text>
      <text x="495" y="96" text-anchor="middle" fill="#94A3B8" font-size="8">RL / MPC 200Hz</text>

      <rect x="553" y="68" width="93" height="34" rx="5" fill="#0F172A" stroke="#14B8A6" stroke-width="0.9"/>
      <text x="599" y="83" text-anchor="middle" fill="#F8FAFC" font-size="9.5" font-weight="700">灵巧手与触觉</text>
      <text x="599" y="96" text-anchor="middle" fill="#94A3B8" font-size="8">六维力 / 电子皮肤</text>

      <rect x="449" y="114" width="93" height="34" rx="5" fill="#0F172A" stroke="#14B8A6" stroke-width="0.9"/>
      <text x="495" y="129" text-anchor="middle" fill="#F8FAFC" font-size="9.5" font-weight="700">黑灯工厂智造</text>
      <text x="495" y="142" text-anchor="middle" fill="#94A3B8" font-size="8">汽车 / 3C / 晶圆</text>

      <rect x="553" y="114" width="93" height="34" rx="5" fill="#0F172A" stroke="#14B8A6" stroke-width="0.9"/>
      <text x="599" y="129" text-anchor="middle" fill="#F8FAFC" font-size="9.5" font-weight="700">自驱动实验室</text>
      <text x="599" y="142" text-anchor="middle" fill="#94A3B8" font-size="8">AI4Science / 物流</text>

      <text x="547" y="176" text-anchor="middle" fill="#99F6E4" font-size="9">实时闭环 · 50–200 Hz · 物理执行</text>
    </svg>
    """


def svg_market_trajectory() -> str:
    """Chart 1: Dual-Engine Global Market Forecast 2025-2035 ($B)."""
    years = ["2025", "2026", "2027", "2028", "2029", "2030", "2032", "2035"]
    agent_vals = [7.8, 11.55, 16.8, 24.5, 35.8, 52.6, 112.0, 294.66]
    emb_vals = [4.44, 6.2, 8.7, 12.1, 16.8, 23.06, 42.5, 96.0]

    W, H = 690, 210
    ml, mr, mt, mb = 50, 22, 24, 30
    cw, ch = W - ml - mr, H - mt - mb
    max_y = 320.0

    def x_pos(i):
        return ml + i * (cw / (len(years) - 1))

    def y_pos(v):
        return mt + ch - (v / max_y) * ch

    pts_a = " ".join(f"{x_pos(i):.1f},{y_pos(v):.1f}" for i, v in enumerate(agent_vals))
    pts_e = " ".join(f"{x_pos(i):.1f},{y_pos(v):.1f}" for i, v in enumerate(emb_vals))
    area_a = f"{x_pos(0):.1f},{y_pos(0):.1f} " + pts_a + f" {x_pos(len(years)-1):.1f},{y_pos(0):.1f}"
    area_e = f"{x_pos(0):.1f},{y_pos(0):.1f} " + pts_e + f" {x_pos(len(years)-1):.1f},{y_pos(0):.1f}"

    grid = []
    for tick in [0, 80, 160, 240, 320]:
        yy = y_pos(tick)
        grid.append(f'<line x1="{ml}" y1="{yy:.1f}" x2="{W-mr}" y2="{yy:.1f}" stroke="#E2E8F0" stroke-width="0.9"/>')
        grid.append(f'<text x="{ml-7}" y="{yy+3:.1f}" text-anchor="end" fill="#64748B" font-size="9">${tick}B</text>')

    x_labels = []
    dots = []
    for i, yr in enumerate(years):
        xx = x_pos(i)
        x_labels.append(f'<text x="{xx:.1f}" y="{H-10}" text-anchor="middle" fill="#334155" font-size="9.5" font-weight="700">{yr}</text>')
        ya, ye = y_pos(agent_vals[i]), y_pos(emb_vals[i])
        dots.append(f'<circle cx="{xx:.1f}" cy="{ya:.1f}" r="3.5" fill="#D97706" stroke="#FFF" stroke-width="1.2"/>')
        dots.append(f'<circle cx="{xx:.1f}" cy="{ye:.1f}" r="3.5" fill="#0F766E" stroke="#FFF" stroke-width="1.2"/>')
        if i in (1, 5, 6, 7):
            dots.append(f'<text x="{xx:.1f}" y="{ya-7:.1f}" text-anchor="middle" fill="#B45309" font-size="8.8" font-weight="700">${agent_vals[i]:.1f}B</text>')
        if i in (0, 5, 7):
            dy = 13 if i == 0 else (12 if i == 5 else -8)
            dots.append(f'<text x="{xx:.1f}" y="{ye+dy:.1f}" text-anchor="middle" fill="#0F766E" font-size="8.8" font-weight="700">${emb_vals[i]:.1f}B</text>')

    return f"""
    <svg viewBox="0 0 {W} {H}" width="100%" height="{H}" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="areaA" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#F59E0B" stop-opacity="0.22"/>
          <stop offset="100%" stop-color="#F59E0B" stop-opacity="0.02"/>
        </linearGradient>
        <linearGradient id="areaE" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#14B8A6" stop-opacity="0.24"/>
          <stop offset="100%" stop-color="#14B8A6" stop-opacity="0.02"/>
        </linearGradient>
      </defs>
      {''.join(grid)}
      <polygon points="{area_a}" fill="url(#areaA)"/>
      <polygon points="{area_e}" fill="url(#areaE)"/>
      <polyline points="{pts_a}" fill="none" stroke="#D97706" stroke-width="2.4"/>
      <polyline points="{pts_e}" fill="none" stroke="#0F766E" stroke-width="2.4"/>
      {''.join(dots)}
      {''.join(x_labels)}

      <!-- Legend -->
      <rect x="65" y="10" width="10" height="10" rx="2" fill="#D97706"/>
      <text x="80" y="19" fill="#0F172A" font-size="9.5" font-weight="700">数字世界 AI Agents (2026–2035 CAGR 43.6%)</text>
      <rect x="330" y="10" width="10" height="10" rx="2" fill="#0F766E"/>
      <text x="345" y="19" fill="#0F172A" font-size="9.5" font-weight="700">物理世界 具身智能 Embodied AI (CAGR 39.0%)</text>
    </svg>
    """


def svg_multi_agent_stack() -> str:
    """Chart 2: Digital Multi-Agent 5-Layer Technology & Value-Capture Stack."""
    layers = [
        ("L5 垂直行业多智能体群 (Vertical Swarms)", "研发编码 · 供应链ERP · AI4Science · 工业排产 · 网络攻防", "毛利 70–85%", "#0F172A", "#F59E0B"),
        ("L4 编排、状态机与长时记忆 (Orchestration & Memory)", "LangGraph · AutoGen · CrewAI · Claude/OpenAI Agent SDK · 向量/图记忆", "护城河核心", "#1E293B", "#F59E0B"),
        ("L3 开放互操作协议总线 (Open Agent Protocols)", "MCP (模型-工具上下文) · A2A (智能体间通信) · 事件驱动实时流 (EDA)", "2026标准层", "#0F766E", "#14B8A6"),
        ("L2 沙箱执行与观测治理 (Sandbox, Eval & Guardrails)", "Computer-Use / Browser-Use · Docker沙箱 · 权限审计 · 失败回滚", "解决60%失败率", "#334155", "#38BDF8"),
        ("L1 推理基座大模型 (Reasoning Foundation Models)", "多模态长推理模型 (o-series / Claude / Gemini / DeepSeek / Qwen)", "算力密集层", "#475569", "#94A3B8"),
    ]
    rows = []
    y = 8
    for title, desc, tag, bg, accent in layers:
        rows.append(f"""
        <rect x="6" y="{y}" width="575" height="36" rx="6" fill="{bg}"/>
        <rect x="6" y="{y}" width="6" height="36" rx="2" fill="{accent}"/>
        <text x="20" y="{y+15}" fill="#FFFFFF" font-size="10.2" font-weight="700">{title}</text>
        <text x="20" y="{y+29}" fill="#CBD5E1" font-size="8.6">{desc}</text>
        <rect x="590" y="{y+5}" width="94" height="26" rx="5" fill="#F8FAFC" stroke="{accent}" stroke-width="1.2"/>
        <text x="637" y="{y+21}" text-anchor="middle" fill="#0F172A" font-size="9" font-weight="700">{tag}</text>
        """)
        y += 42
    return f'<svg viewBox="0 0 690 218" width="100%" height="218" xmlns="http://www.w3.org/2000/svg">{"".join(rows)}</svg>'


def svg_humanoid_shipments_2026() -> str:
    """Chart 3: H1 2026 Global Humanoid Robot Shipments by Leader."""
    data = [
        ("智元机器人 AgiBot (中国)", 8600, "39.5%", "#D97706"),
        ("宇树科技 Unitree (中国)", 5600, "25.7%", "#F59E0B"),
        ("优必选 UBTECH (深圳)", 1800, "8.3%", "#0F766E"),
        ("Tesla Optimus (美国)", 1400, "6.4%", "#334155"),
        ("Figure AI (美国 · $39B估值)", 950, "4.4%", "#475569"),
        ("其他厂商 (逐际/众擎/Agility等)", 3450, "15.7%", "#94A3B8"),
    ]
    W, H = 690, 198
    ml, max_v, bar_max_w = 172, 9500.0, 255.0
    rows = []
    y = 14
    for label, val, share, color in data:
        bw = (val / max_v) * bar_max_w
        rows.append(f'<text x="{ml-8}" y="{y+14}" text-anchor="end" fill="#0F172A" font-size="9.8" font-weight="700">{label}</text>')
        rows.append(f'<rect x="{ml}" y="{y+2}" width="{bar_max_w}" height="17" rx="3" fill="#F1F5F9"/>')
        rows.append(f'<rect x="{ml}" y="{y+2}" width="{bw:.1f}" height="17" rx="3" fill="{color}"/>')
        rows.append(f'<text x="{ml+bw+7:.1f}" y="{y+14}" fill="#0F172A" font-size="9.5" font-weight="700">{val:,} 台 ({share})</text>')
        y += 29

    # Right-side Callout Box
    callout = """
    <rect x="530" y="16" width="152" height="164" rx="7" fill="#0F172A"/>
    <text x="542" y="36" fill="#FCD34D" font-size="9.8" font-weight="700">2026 商业化拐点指标</text>
    <line x1="542" y1="44" x2="670" y2="44" stroke="#334155" stroke-width="1"/>
    <text x="542" y="63" fill="#94A3B8" font-size="8.5">全球人形均价 (ASP)</text>
    <text x="542" y="80" fill="#FFFFFF" font-size="13" font-weight="700">$37.0K → $29.6K</text>
    <text x="542" y="94" fill="#5EEAD4" font-size="8.2">同比降幅 -20.0% (H1 2026)</text>
    <text x="542" y="117" fill="#94A3B8" font-size="8.5">中国年度总出货预测 (GGII)</text>
    <text x="542" y="134" fill="#FFFFFF" font-size="13" font-weight="700">1.8万 → 6.25万台</text>
    <text x="542" y="148" fill="#FCD34D" font-size="8.2">2025→2026 增长 +247%</text>
    <text x="542" y="170" fill="#CBD5E1" font-size="8">宇树核心业务毛利率维持 ~60%</text>
    """
    return f'<svg viewBox="0 0 {W} {H}" width="100%" height="{H}" xmlns="http://www.w3.org/2000/svg">{"".join(rows)}{callout}</svg>'


def svg_supply_chain_profit_pool() -> str:
    """Chart 4: Humanoid Supply Chain BOM Share vs. Gross Margin (%)."""
    items = [
        ("端侧AI芯片/算力", 12, 62),
        ("六维力/电子皮肤", 11, 54),
        ("高自由度灵巧手", 16, 48),
        ("行星滚柱丝杠/减速器", 28, 46),
        ("3D视觉/激光雷达", 8, 41),
        ("无框电机/伺服驱动", 15, 36),
        ("结构件/电池/线束", 10, 22),
    ]
    W, H = 690, 195
    ml, mt, ch = 42, 22, 132
    col_w = (W - ml - 16) / len(items)
    bars = []
    # Y axis grid (0-70%)
    for tick in [0, 20, 40, 60]:
        yy = mt + ch - (tick / 70.0) * ch
        bars.append(f'<line x1="{ml}" y1="{yy:.1f}" x2="{W-14}" y2="{yy:.1f}" stroke="#E2E8F0" stroke-width="0.8"/>')
        bars.append(f'<text x="{ml-6}" y="{yy+3:.1f}" text-anchor="end" fill="#64748B" font-size="8.5">{tick}%</text>')

    for i, (name, bom, gm) in enumerate(items):
        cx = ml + i * col_w + col_w * 0.5
        h_bom = (bom / 70.0) * ch
        h_gm = (gm / 70.0) * ch
        y_bom = mt + ch - h_bom
        y_gm = mt + ch - h_gm
        bars.append(f'<rect x="{cx-22:.1f}" y="{y_bom:.1f}" width="19" height="{h_bom:.1f}" rx="2.5" fill="#0F766E"/>')
        bars.append(f'<text x="{cx-12.5:.1f}" y="{y_bom-4:.1f}" text-anchor="middle" fill="#0F766E" font-size="8.2" font-weight="700">{bom}%</text>')
        bars.append(f'<rect x="{cx+2:.1f}" y="{y_gm:.1f}" width="19" height="{h_gm:.1f}" rx="2.5" fill="#D97706"/>')
        bars.append(f'<text x="{cx+11.5:.1f}" y="{y_gm-4:.1f}" text-anchor="middle" fill="#B45309" font-size="8.2" font-weight="700">{gm}%</text>')
        bars.append(f'<text x="{cx:.1f}" y="{mt+ch+14}" text-anchor="middle" fill="#0F172A" font-size="8.6" font-weight="700">{name}</text>')

    legend = """
      <rect x="46" y="4" width="10" height="9" rx="2" fill="#0F766E"/>
      <text x="60" y="12" fill="#0F172A" font-size="9" font-weight="700">整机 BOM 成本占比 (%)</text>
      <rect x="200" y="4" width="10" height="9" rx="2" fill="#D97706"/>
      <text x="214" y="12" fill="#0F172A" font-size="9" font-weight="700">细分环节综合毛利率 (%)</text>
      <text x="674" y="12" text-anchor="end" fill="#64748B" font-size="8.5">高附加值聚焦：芯片、传感器、丝杠、灵巧手</text>
    """
    return f'<svg viewBox="0 0 {W} {H}" width="100%" height="{H}" xmlns="http://www.w3.org/2000/svg">{legend}{"".join(bars)}</svg>'


def svg_dual_system_architecture() -> str:
    """Chart 5: System 2 (Digital Multi-Agent) x System 1 (Physical Embodied Control) Closed-Loop."""
    return """
    <svg viewBox="0 0 690 228" width="100%" height="228" xmlns="http://www.w3.org/2000/svg">
      <!-- Top Box: System 2 Cloud/Edge Multi-Agent -->
      <rect x="10" y="8" width="670" height="72" rx="8" fill="#0F172A" stroke="#F59E0B" stroke-width="1.5"/>
      <text x="24" y="26" fill="#FCD34D" font-size="10.2" font-weight="700">SYSTEM 2 · 数字世界多智能体协同层 (0.2–2 Hz · 云/厂区边缘集群)</text>

      <rect x="24" y="34" width="146" height="36" rx="5" fill="#1E293B" stroke="#F59E0B" stroke-width="0.9"/>
      <text x="97" y="49" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">ERP/MES 订单解析 Agent</text>
      <text x="97" y="62" text-anchor="middle" fill="#94A3B8" font-size="8">自然语言/工单 → DAG任务图</text>

      <rect x="186" y="34" width="146" height="36" rx="5" fill="#1E293B" stroke="#F59E0B" stroke-width="0.9"/>
      <text x="259" y="49" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">多机集群调度 Agent</text>
      <text x="259" y="62" text-anchor="middle" fill="#94A3B8" font-size="8">A2A 协商 · 路径/电量/产能均衡</text>

      <rect x="348" y="34" width="150" height="36" rx="5" fill="#1E293B" stroke="#F59E0B" stroke-width="0.9"/>
      <text x="423" y="49" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">视觉异常诊断与反思 Agent</text>
      <text x="423" y="62" text-anchor="middle" fill="#94A3B8" font-size="8">VLM 质检 · 失败恢复与重规划</text>

      <rect x="514" y="34" width="152" height="36" rx="5" fill="#1E293B" stroke="#F59E0B" stroke-width="0.9"/>
      <text x="590" y="49" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">世界模型仿真验证器</text>
      <text x="590" y="62" text-anchor="middle" fill="#94A3B8" font-size="8">Cosmos/Isaac 预演 · 零碰撞校验</text>

      <!-- Middle Bus -->
      <rect x="80" y="93" width="530" height="28" rx="14" fill="#FEF3C7" stroke="#D97706" stroke-width="1.2"/>
      <text x="345" y="111" text-anchor="middle" fill="#92400E" font-size="9.8" font-weight="700">协议与语义动作总线：MCP 工具调用 · A2A 群智通信 · ROS 2 DDS 实时中间件 · 安全控制障碍函数 (CBF)</text>

      <!-- Down & Up Arrows -->
      <line x1="210" y1="80" x2="210" y2="93" stroke="#D97706" stroke-width="2"/>
      <line x1="210" y1="121" x2="210" y2="136" stroke="#D97706" stroke-width="2"/>
      <polygon points="210,138 205,131 215,131" fill="#D97706"/>
      <text x="122" y="132" fill="#B45309" font-size="8.2" font-weight="700">技能指令 / 目标位姿下发</text>

      <line x1="480" y1="138" x2="480" y2="121" stroke="#0F766E" stroke-width="2" stroke-dasharray="3,2"/>
      <line x1="480" y1="93" x2="480" y2="80" stroke="#0F766E" stroke-width="2" stroke-dasharray="3,2"/>
      <polygon points="480,79 475,86 485,86" fill="#0F766E"/>
      <text x="490" y="132" fill="#0F766E" font-size="8.2" font-weight="700">多模态触觉/视觉状态反馈</text>

      <!-- Bottom Box: System 1 On-Robot Embodied Control -->
      <rect x="10" y="139" width="670" height="82" rx="8" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.5"/>
      <text x="24" y="157" fill="#0F766E" font-size="10.2" font-weight="700">SYSTEM 1 · 物理世界具身执行层 (20–200 Hz 策略 / 1000 Hz 伺服 · 端侧 Jetson Thor)</text>

      <rect x="24" y="166" width="198" height="44" rx="5" fill="#FFFFFF" stroke="#0F766E" stroke-width="1"/>
      <text x="123" y="182" text-anchor="middle" fill="#0F172A" font-size="9.5" font-weight="700">VLA 视觉-语言-动作策略</text>
      <text x="123" y="195" text-anchor="middle" fill="#475569" font-size="8.2">π0.5 / GR00T / ViLLA / Diffusion Policy</text>
      <text x="123" y="206" text-anchor="middle" fill="#0F766E" font-size="7.8">端到端灵巧操作 (20–50 Hz)</text>

      <rect x="242" y="166" width="198" height="44" rx="5" fill="#FFFFFF" stroke="#0F766E" stroke-width="1"/>
      <text x="341" y="182" text-anchor="middle" fill="#0F172A" font-size="9.5" font-weight="700">全身运动控制 (WBC / RL / MPC)</text>
      <text x="341" y="195" text-anchor="middle" fill="#475569" font-size="8.2">双足平衡 · 移动操作协同 · 柔顺阻抗控制</text>
      <text x="341" y="206" text-anchor="middle" fill="#0F766E" font-size="7.8">高动态抗扰闭环 (200–1000 Hz)</text>

      <rect x="460" y="166" width="206" height="44" rx="5" fill="#FFFFFF" stroke="#0F766E" stroke-width="1"/>
      <text x="563" y="182" text-anchor="middle" fill="#0F172A" font-size="9.5" font-weight="700">异构具身硬件集群</text>
      <text x="563" y="195" text-anchor="middle" fill="#475569" font-size="8.2">人形机器人 + 双臂复合机器人 + AMR</text>
      <text x="563" y="206" text-anchor="middle" fill="#0F766E" font-size="7.8">六维力/触觉闭环 + 自主换电</text>
    </svg>
    """


def svg_convergence_roi_matrix() -> str:
    """Chart 6: 2D Matrix of Top 5 High-Value Convergence Industries."""
    W, H = 690, 205
    ml, mr, mt, mb = 55, 25, 20, 32
    cw, ch = W - ml - mr, H - mt - mb

    # Quadrant lines
    mx, my = ml + cw * 0.5, mt + ch * 0.5
    # (name, nx, ny, r, color, sub, dx, dy, anchor)
    pts = [
        ("汽车/3C柔性黑灯工厂", 0.62, 0.80, 19, "#D97706", "ROI 1.5–2.5年", -24, -4, "end"),
        ("半导体晶圆厂AMHS运维", 0.88, 0.78, 17, "#0F172A", "极高毛利/洁净刚需", -22, 16, "end"),
        ("自驱动科学实验室(SDL)", 0.66, 0.44, 16, "#3730A3", "研发提速 5–10×", -21, 0, "end"),
        ("无人仓配与多机物流", 0.28, 0.66, 18, "#0F766E", "最快规模放量", 23, -2, "start"),
        ("医疗手术与高危特种作业", 0.90, 0.28, 15, "#BE123C", "不可替代性极强", -20, 0, "end"),
    ]
    bubbles = []
    for name, nx, ny, r, color, sub, dx, dy, anchor in pts:
        cx = ml + nx * cw
        cy = mt + (1 - ny) * ch
        bubbles.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{color}" fill-opacity="0.88" stroke="#FFFFFF" stroke-width="1.5"/>')
        tx = cx + dx
        ty = cy + dy
        bubbles.append(f'<text x="{tx:.1f}" y="{ty-2:.1f}" text-anchor="{anchor}" fill="#0F172A" font-size="9.3" font-weight="700">{name}</text>')
        bubbles.append(f'<text x="{tx:.1f}" y="{ty+10:.1f}" text-anchor="{anchor}" fill="#475569" font-size="8.1">{sub}</text>')

    return f"""
    <svg viewBox="0 0 {W} {H}" width="100%" height="{H}" xmlns="http://www.w3.org/2000/svg">
      <rect x="{ml}" y="{mt}" width="{cw}" height="{ch}" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>
      <rect x="{mx}" y="{mt}" width="{cw/2}" height="{ch/2}" fill="#FFFBEB" fill-opacity="0.7"/>
      <line x1="{mx}" y1="{mt}" x2="{mx}" y2="{mt+ch}" stroke="#94A3B8" stroke-dasharray="4,3"/>
      <line x1="{ml}" y1="{my}" x2="{ml+cw}" y2="{my}" stroke="#94A3B8" stroke-dasharray="4,3"/>
      <text x="{ml+cw-8}" y="{mt+14}" text-anchor="end" fill="#B45309" font-size="8.8" font-weight="700">黄金利润池：高壁垒 × 高商业回报</text>
      <text x="{ml+8}" y="{mt+14}" fill="#0F766E" font-size="8.8" font-weight="700">快速放量区：中壁垒 × 高商业回报</text>
      {''.join(bubbles)}
      <text x="{ml+cw/2}" y="{H-8}" text-anchor="middle" fill="#334155" font-size="9.5" font-weight="700">技术综合壁垒（多智能体调度复杂度 × 物理灵巧操作精度）→</text>
      <text x="16" y="{mt+ch/2}" text-anchor="middle" fill="#334155" font-size="9.5" font-weight="700" transform="rotate(-90 16 {mt+ch/2})">商业化ROI与毛利 →</text>
    </svg>
    """


def svg_shenzhen_robot_valley() -> str:
    """Chart 7: SUSTech-Centered Shenzhen Robot Valley 15/30-Minute Ecosystem Map."""
    return """
    <svg viewBox="0 0 690 218" width="100%" height="218" xmlns="http://www.w3.org/2000/svg">
      <rect x="0" y="0" width="690" height="218" rx="8" fill="#0B1120"/>
      <!-- Concentric Rings centered at (345, 112) -->
      <ellipse cx="345" cy="112" rx="315" ry="96" fill="none" stroke="#334155" stroke-width="1" stroke-dasharray="4,3"/>
      <ellipse cx="345" cy="112" rx="205" ry="66" fill="#1E293B" fill-opacity="0.45" stroke="#14B8A6" stroke-width="1.2" stroke-dasharray="4,3"/>
      <ellipse cx="345" cy="112" rx="95" ry="34" fill="#D97706" fill-opacity="0.22" stroke="#F59E0B" stroke-width="1.6"/>

      <text x="345" y="106" text-anchor="middle" fill="#FFFFFF" font-size="11.5" font-weight="700">南方科技大学 (SUSTech)</text>
      <text x="345" y="121" text-anchor="middle" fill="#FCD34D" font-size="8.6" font-weight="700">自动化与智能制造学院 · 南科盘古</text>
      <text x="345" y="133" text-anchor="middle" fill="#CBD5E1" font-size="7.8">留仙大道机器人谷核心坐标</text>

      <!-- Ring Labels -->
      <text x="345" y="57" text-anchor="middle" fill="#5EEAD4" font-size="8.2" font-weight="700">15分钟科研与产业核心圈 (西丽湖国际科教城)</text>
      <text x="345" y="27" text-anchor="middle" fill="#94A3B8" font-size="8.2">30分钟大湾区具身智能全产业链闭环 (“半小时配齐一台机器人”)</text>

      <!-- Inner Ring Nodes (15 min) -->
      <rect x="148" y="68" width="104" height="28" rx="4" fill="#0F172A" stroke="#14B8A6" stroke-width="1"/>
      <text x="200" y="80" text-anchor="middle" fill="#FFFFFF" font-size="8.8" font-weight="700">优必选 UBTECH</text>
      <text x="200" y="91" text-anchor="middle" fill="#5EEAD4" font-size="7.5">人形第一股 · Walker S2</text>

      <rect x="438" y="68" width="108" height="28" rx="4" fill="#0F172A" stroke="#14B8A6" stroke-width="1"/>
      <text x="492" y="80" text-anchor="middle" fill="#FFFFFF" font-size="8.8" font-weight="700">逐际动力 / 众擎</text>
      <text x="492" y="91" text-anchor="middle" fill="#5EEAD4" font-size="7.5">双足运控与全尺寸人形</text>

      <rect x="148" y="128" width="104" height="28" rx="4" fill="#0F172A" stroke="#14B8A6" stroke-width="1"/>
      <text x="200" y="140" text-anchor="middle" fill="#FFFFFF" font-size="8.8" font-weight="700">中科院深圳先进院</text>
      <text x="200" y="151" text-anchor="middle" fill="#5EEAD4" font-size="7.5">SIAT · 具身与材智所</text>

      <rect x="438" y="128" width="108" height="28" rx="4" fill="#0F172A" stroke="#14B8A6" stroke-width="1"/>
      <text x="492" y="140" text-anchor="middle" fill="#FFFFFF" font-size="8.8" font-weight="700">帕西尼 / 奥比中光</text>
      <text x="492" y="151" text-anchor="middle" fill="#5EEAD4" font-size="7.5">触觉灵巧手 · 3D视觉</text>

      <!-- Outer Ring Nodes (30 min) -->
      <rect x="16" y="42" width="106" height="28" rx="4" fill="#1E293B" stroke="#F59E0B" stroke-width="0.9"/>
      <text x="69" y="54" text-anchor="middle" fill="#FFFFFF" font-size="8.8" font-weight="700">大疆创新 DJI</text>
      <text x="69" y="65" text-anchor="middle" fill="#FCD34D" font-size="7.5">飞控/视觉/车载智驾</text>

      <rect x="16" y="150" width="106" height="28" rx="4" fill="#1E293B" stroke="#F59E0B" stroke-width="0.9"/>
      <text x="69" y="162" text-anchor="middle" fill="#FFFFFF" font-size="8.8" font-weight="700">腾讯 Robotics X</text>
      <text x="69" y="173" text-anchor="middle" fill="#FCD34D" font-size="7.5">具身大脑与灵巧操作</text>

      <rect x="568" y="42" width="106" height="28" rx="4" fill="#1E293B" stroke="#F59E0B" stroke-width="0.9"/>
      <text x="621" y="54" text-anchor="middle" fill="#FFFFFF" font-size="8.8" font-weight="700">华为具身智能</text>
      <text x="621" y="65" text-anchor="middle" fill="#FCD34D" font-size="7.5">昇腾算力 · 盘古具身</text>

      <rect x="568" y="150" width="106" height="28" rx="4" fill="#1E293B" stroke="#F59E0B" stroke-width="0.9"/>
      <text x="621" y="162" text-anchor="middle" fill="#FFFFFF" font-size="8.8" font-weight="700">越疆 / 乐聚 / 鹏城</text>
      <text x="621" y="173" text-anchor="middle" fill="#FCD34D" font-size="7.5">协作臂 · 算力底座</text>
    </svg>
    """


def svg_sustech_4yr_gantt() -> str:
    """Chart 8: SUSTech Automation Sophomore-Start 3-Year (6-Semester) Progression Gantt."""
    tracks = [
        ("大二上：工程破冰 × Agent", 0.00, 0.34, "#334155", "Ubuntu/Git · Python/C++ · 自控原理 · PyTorch · L1多智能体助手 · 锁定导师"),
        ("大二下：ROS2 × 真机进组", 0.22, 0.56, "#0F766E", "现代控制 · ROS 2/Nav2 · L2小车仿真 · L3 SO-ARM101机械臂 · 进南科大课题组"),
        ("大三全年：RL/VLA × 科研", 0.46, 0.82, "#D97706", "Isaac Lab Sim2Real · OpenVLA/π0 · L4/L5双臂协同 · 顶会投稿 · 暑研/实习"),
        ("大四全年：升学/大厂冲刺", 0.72, 1.00, "#0F172A", "深圳机器人谷核心实习 · 毕业设计升维 · 顶尖PhD(中美港新)/高薪SP Offer"),
    ]
    W, H = 690, 178
    ml, mr, mt = 148, 16, 26
    cw = W - ml - mr
    semesters = ["大二上", "大二下", "大三上", "大三下", "大四上", "大四下"]
    elems = []
    for i, s in enumerate(semesters):
        xx = ml + i * (cw / 6.0)
        elems.append(f'<line x1="{xx:.1f}" y1="{mt}" x2="{xx:.1f}" y2="{H-12}" stroke="#E2E8F0" stroke-width="0.9"/>')
        elems.append(f'<text x="{xx + cw/12:.1f}" y="16" text-anchor="middle" fill="#475569" font-size="9" font-weight="700">{s}</text>')
    elems.append(f'<line x1="{W-mr}" y1="{mt}" x2="{W-mr}" y2="{H-12}" stroke="#E2E8F0" stroke-width="0.9"/>')

    y = 34
    for label, s0, s1, color, desc in tracks:
        bx = ml + s0 * cw
        bw = (s1 - s0) * cw
        elems.append(f'<text x="{ml-8}" y="{y+16}" text-anchor="end" fill="#0F172A" font-size="9.5" font-weight="700">{label}</text>')
        elems.append(f'<rect x="{bx:.1f}" y="{y+2}" width="{bw:.1f}" height="22" rx="5" fill="{color}"/>')
        elems.append(f'<text x="{ml+4}" y="{y+34}" fill="#475569" font-size="8.3">{desc}</text>')
        y += 36

    return f'<svg viewBox="0 0 {W} {H}" width="100%" height="{H}" xmlns="http://www.w3.org/2000/svg">{"".join(elems)}</svg>'


def svg_compensation_trajectory() -> str:
    """Chart 9: 2026-2035 Career Total Compensation Benchmarks (CN vs US, CNY Wan Equiv)."""
    stages = [
        ("本科应届\n(硬核项目)", 34, 118),
        ("硕士应届\n(具身/Agent)", 60, 145),
        ("博士应届\n(顶会一作)", 110, 215),
        ("3–5年资深\n(算法/架构)", 92, 260),
        ("8年+首席\n(Staff/Tech Lead)", 165, 390),
    ]
    W, H = 690, 198
    ml, mr, mt, mb = 50, 20, 24, 34
    cw, ch = W - ml - mr, H - mt - mb
    max_y = 420.0
    col_w = cw / len(stages)

    elems = []
    for tick in [0, 100, 200, 300, 400]:
        yy = mt + ch - (tick / max_y) * ch
        elems.append(f'<line x1="{ml}" y1="{yy:.1f}" x2="{W-mr}" y2="{yy:.1f}" stroke="#E2E8F0" stroke-width="0.9"/>')
        elems.append(f'<text x="{ml-6}" y="{yy+3:.1f}" text-anchor="end" fill="#64748B" font-size="8.5">¥{tick}W</text>')

    for i, (lbl, cn_v, us_v) in enumerate(stages):
        cx = ml + i * col_w + col_w * 0.5
        h_cn = (cn_v / max_y) * ch
        h_us = (us_v / max_y) * ch
        y_cn = mt + ch - h_cn
        y_us = mt + ch - h_us
        elems.append(f'<rect x="{cx-24:.1f}" y="{y_cn:.1f}" width="21" height="{h_cn:.1f}" rx="3" fill="#D97706"/>')
        elems.append(f'<text x="{cx-13.5:.1f}" y="{y_cn-4:.1f}" text-anchor="middle" fill="#B45309" font-size="8.5" font-weight="700">¥{cn_v}W</text>')
        elems.append(f'<rect x="{cx+3:.1f}" y="{y_us:.1f}" width="21" height="{h_us:.1f}" rx="3" fill="#0F172A"/>')
        elems.append(f'<text x="{cx+13.5:.1f}" y="{y_us-4:.1f}" text-anchor="middle" fill="#0F172A" font-size="8.5" font-weight="700">¥{us_v}W</text>')
        lines = lbl.split("\n")
        elems.append(f'<text x="{cx:.1f}" y="{mt+ch+13}" text-anchor="middle" fill="#0F172A" font-size="8.8" font-weight="700">{lines[0]}</text>')
        elems.append(f'<text x="{cx:.1f}" y="{mt+ch+24}" text-anchor="middle" fill="#64748B" font-size="8">{lines[1]}</text>')

    legend = """
      <rect x="52" y="5" width="10" height="9" rx="2" fill="#D97706"/>
      <text x="66" y="13" fill="#0F172A" font-size="9" font-weight="700">中国一线 (深圳/上海/北京) 综合年包中位 (¥万 RMB)</text>
      <rect x="335" y="5" width="10" height="9" rx="2" fill="#0F172A"/>
      <text x="349" y="13" fill="#0F172A" font-size="9" font-weight="700">美国硅谷/顶级实验室 折合人民币年包 (1 USD≈7.2 CNY)</text>
    """
    return f'<svg viewBox="0 0 {W} {H}" width="100%" height="{H}" xmlns="http://www.w3.org/2000/svg">{legend}{"".join(elems)}</svg>'
