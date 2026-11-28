# -*- coding: utf-8 -*-
"""
Build script for Path 2 PDF:
南科大自动化大二成长规划（路径二）：存算一体与AI记忆架构双锚发展规划（2026–2035）
Based on 《存算一体与AI记忆架构高附加值产业战略白皮书（2026–2035）》
10-page A4 zero-overflow publication-grade PDF.
"""
from pathlib import Path
from styles import get_css
import charts_memory as ch
from pdf_compiler import AUDIT_SCRIPT, compile_html_to_pdf

SCRIPT_DIR = Path(__file__).resolve().parent
PKG_DIR = SCRIPT_DIR.parent
OUT_HTML = SCRIPT_DIR / "path_2_cim_memory.html"
OUT_PDF = PKG_DIR / "南科大自动化大二成长规划_路径二_存算一体与AI记忆架构双锚版_2026.pdf"
PREVIEW_DIR = PKG_DIR / "preview_pages_path2"


def chrome(sec: str, name: str, pg: int, total: int = 10) -> tuple[str, str]:
    h = f"""
    <div class="page-header">
      <div class="ph-left">{sec} // {name}</div>
      <div class="ph-right">路径二 · 存算一体与AI记忆架构双锚成长规划（南科大AIM大二定制版）</div>
    </div>
    """
    f = f"""
    <div class="page-footer">
      <div>SUSTECH AIM SOPHOMORE PLAYBOOK · PATH 02 (CIM CHIPS &amp; AI COGNITIVE MEMORY) · 2026–2035</div>
      <div class="pf-num">P.{pg:02d} / {total:02d}</div>
    </div>
    """
    return h, f


def build_html() -> str:
    css = get_css("path_2")
    pages: list[str] = []

    # ==================== PAGE 1: COVER ====================
    pages.append("""
    <section class="page cover-page">
      <div class="cover-grid-bg"></div>
      <div class="cover-accent-stripe"></div>
      <div class="cover-glow"></div>
      <div class="cover-glow-2"></div>
      <div class="cover-inner">
        <div class="cover-top-meta">
          <div>PERSONALIZED GROWTH &amp; CAREER BLUEPRINT // PATH 02 — CIM ARCHITECTURE &amp; COGNITIVE MEMORY</div>
          <div class="cover-pill">路径二 · 存算一体与AI记忆架构双锚</div>
        </div>

        <div class="cover-hero">
          <div class="cover-kicker">DIGITAL DIMC · 3D-DRAM · TIMELOOP / RAMULATOR2 · GRAPHITI · GOOGLE TITANS (TTT)</div>
          <h1 class="cover-title">
            南科大自动化大二小白<br/>
            <span class="hl">存算一体与AI记忆架构</span><br/>
            自我发展计划与十年职业规划
          </h1>
          <p class="cover-subtitle">
            基于《存算一体与AI记忆架构高附加值产业战略白皮书（2026–2035）》深度定制——为处于起步期的南方科技大学自动化（AIM）大二同学，打造“以系统为中轴，向下扎穿数字存算芯片/仿真、向上打通Agent认知记忆与测试时学习”的双锚成长与生涯蓝图。
          </p>

          <div class="cover-persona">
            <div>
              <div class="lbl">TARGET PERSONA // 定制画像</div>
              <div class="val">南方科技大学 自动化与智能制造学院 (AIM) · 本科大二起步期</div>
            </div>
            <div>
              <div class="lbl">CORE IDENTITY // 终极标签</div>
              <div class="val">“数字CIM架构仿真 × Graphiti/Titans认知记忆”跨层破壁者</div>
            </div>
          </div>

          <div class="cover-pillars">
            <div class="cover-pillar">
              <div class="num">MODULE 01 // 科学自学体系</div>
              <div class="ttl">T型跨界四层能力树</div>
              <div class="desc">以推理存储系统为中轴，下修Verilog/Timeloop/NeuroSim数字存算，上探Graphiti双时序图谱与Titans神经记忆。</div>
            </div>
            <div class="cover-pillar violet">
              <div class="num">MODULE 02 // L1→L4 实战项目</div>
              <div class="ttl">从零流片到认知闭环</div>
              <div class="desc">从Verilator脉动阵列与Timeloop PPA起步，逐级跃升至3D-DRAM仿真、防幻觉记忆原型与Titans/FPGA毕设旗舰。</div>
            </div>
            <div class="cover-pillar teal">
              <div class="num">MODULE 03 // 十年职业蓝图</div>
              <div class="ttl">顶尖PhD × 高毛利CIM蓝海</div>
              <div class="desc">锚定Stanford/MIT/Princeton/ETH/KAIST与d-Matrix/后摩/亿铸/月之暗面，卡位2035 $44.6B–$65B级蓝海。</div>
            </div>
          </div>
        </div>

        <div class="cover-bottom">
          <div class="cover-stats">
            <div class="cover-stat"><div class="v">70–80%</div><div class="l">PIM/CIM能耗降幅</div></div>
            <div class="cover-stat"><div class="v">2–16×</div><div class="l">存算推理吞吐提升</div></div>
            <div class="cover-stat"><div class="v">$65B</div><div class="l">2035认知记忆蓝海</div></div>
            <div class="cover-stat"><div class="v">70%+</div><div class="l">中国骨干PPP vs 硅谷</div></div>
          </div>
          <div class="cover-sign">
            <div><strong style="color:#FFFFFF;">双轨对比：</strong>详见 P.10 路径二 vs 路径一 全景对照</div>
            <div>定制基线：2026年11月 · 控制论赋能长周期成长</div>
          </div>
        </div>
      </div>
    </section>
    """)

    # ==================== PAGE 2: DIAGNOSTIC & 30-MONTH GANTT ====================
    h, f = chrome("PART 01", "大二小白起步诊断与30个月总控路线", 2)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">DIAGNOSTIC &amp; MASTER TIMELINE // BREAKING THE VON NEUMANN &amp; STATELESS AI BOUNDARIES</span>
          <h1>起步诊断：为什么南科大AIM大二小白选“存算一体+AI记忆”能占据无人区？</h1>
        </div>
        <div class="tag">全局总控路线</div>
      </div>

      <div class="thesis-box violet">
        <strong>给大二小白的战略定调：</strong>2026年AI架构正在经历双重破壁——硬件层从“算存分离”走向<strong>HBM4定制Base Die、全数字DIMC与3D-DRAM存算一体</strong>（降耗70–80%、提速2–16×）；算法层从“无状态RAG拼装”走向<strong>Zep Graphiti双时序图谱与Google Titans测试时记忆(TTT)</strong>。纯微电子学生看不懂Agent记忆演化，纯算法学生不懂SRAM读写干扰与CXL一致性。南科大AIM“控制论 + 硬件电路 + 软硬协同”的基因，恰好让你占领这条全球竞争者最少的<strong>跨层无人区</strong>！
      </div>

      <div class="grid-4" style="margin:1.6mm 0 1.8mm 0;">
        <div class="kpi-box violet">
          <div class="kpi-val">$58B / $42B</div>
          <div class="kpi-lbl">云/端数字CIM 2035 TAM</div>
          <div class="kpi-sub">d-Matrix($20亿估值)、后摩(150+定点)、亿铸(超10亿融资)加速兑现。</div>
        </div>
        <div class="kpi-box">
          <div class="kpi-val">$65B</div>
          <div class="kpi-lbl">Agent认知记忆 2035 TAM</div>
          <div class="kpi-sub">38%最高CAGR：Mem0/Letta/Graphiti/Titans重塑长程智能。</div>
        </div>
        <div class="kpi-box teal">
          <div class="kpi-val">$38B</div>
          <div class="kpi-lbl">车规/具身非易失存算</div>
          <div class="kpi-sub">ReRAM/MRAM“零功耗休眠+瞬时唤醒”，直通具身机器人与ADAS。</div>
        </div>
        <div class="kpi-box amber">
          <div class="kpi-val">70%+ PPP</div>
          <div class="kpi-lbl">跨界稀缺人才高溢价</div>
          <div class="kpi-sub">懂系统+芯片/记忆复合骨干3–5年即可拿齐Staff级包裹。</div>
        </div>
      </div>

      <div class="chart-wrap">
        {ch.svg_gantt_path_2()}
      </div>

      <h2 class="violet">本成长规划全书导航（10页精要结构）</h2>
      <div class="card" style="padding:1.3mm 3.4mm;">
        <div class="toc-item">
          <div class="toc-num">P.03</div>
          <div><div class="toc-title">南科大AIM专属校内杠杆：AIM+EEE/SME+CSE跨系课表、进组攻略与每周15小时作息表</div></div>
          <div class="toc-pg">校内破局</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">P.04–05</div>
          <div><div class="toc-title">科学系统自学资源库：T型四层能力树、MIT 6.5930/CS217/Timeloop/Graphiti/Titans资源矩阵</div></div>
          <div class="toc-pg">自学圣经</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">P.06–07</div>
          <div><div class="toc-title">值得认真钻研的四大阶梯项目（L1→L4）：从零流片脉动阵列到3D-DRAM建模、Graphiti与Titans/FPGA</div></div>
          <div class="toc-pg">核心项目</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">P.08–09</div>
          <div><div class="toc-title">2026–2035未来生涯规划：全球十大CIM/记忆实验室矩阵、十年薪酬PPP与控制论PID防烧毁心法</div></div>
          <div class="toc-pg">生涯蓝图</div>
        </div>
        <div class="toc-item" style="border-bottom:none;">
          <div class="toc-num">P.10</div>
          <div><div class="toc-title">双轨全景对比：路径二（存算一体与认知记忆）vs 路径一（AI内存系统）相同底座与分流协议</div></div>
          <div class="toc-pg">双轨对比</div>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 3: SUSTECH AIM PLAYBOOK & WEEKLY SCHEDULE ====================
    h, f = chrome("PART 02", "南科大AIM校内选课、进组与每周作息表", 3)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">SUSTECH AIM LOCALIZED PLAYBOOK // AIM + EEE/SME + CSE &amp; LAB ENTRY</span>
          <h1>南科大AIM专属校内杠杆：打通EEE/SME微电子与CSE系统课，抢占大二进组先机</h1>
        </div>
        <div class="tag">校内杠杆与作息</div>
      </div>

      <h2 class="violet">1. 跨院系“AIM + EEE/SME + CSE”黄金选课矩阵（保 GPA ≥ 3.75/4.0）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:14%;">学期阶段</th>
            <th style="width:30%;">AIM 本院核心（巩固控制论与信号底盘）</th>
            <th style="width:32%;">EEE/SME 与 CSE 必抢跨系硬课</th>
            <th style="width:24%;">本学期硬核实战目标</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>大二下<br/>(2027春)</strong></td>
            <td>自动控制原理、信号与系统、电路与数字逻辑基础</td>
            <td><strong>CSE</strong> 数据结构与算法；<strong>EEE</strong> 数字系统与Verilog入门</td>
            <td>学通 CSAPP + 跑通 <strong>L1 脉动阵列与Timeloop映射</strong> + 进组</td>
          </tr>
          <tr>
            <td><strong>大三上<br/>(2027秋)</strong></td>
            <td>现代控制理论（将PID/状态估计迁移至DVFS/KV预算控制）、最优化</td>
            <td><strong>EEE</strong> 数字集成电路设计；<strong>CSE</strong> 操作系统、计算机组成原理</td>
            <td>完成 <strong>L2 Ramulator2+NeuroSim 3D-DRAM/CIM建模</strong></td>
          </tr>
          <tr>
            <td><strong>大三下<br/>(2028春)</strong></td>
            <td>智能系统/机器学习理论、综合专业实验</td>
            <td><strong>SME</strong> 超大规模集成电路(VLSI)；<strong>CSE</strong> 计算机体系结构/NLP</td>
            <td>完成 <strong>L3 Graphiti双时序认知记忆原型</strong> + 冲海外暑研套磁</td>
          </tr>
          <tr>
            <td><strong>大四上下<br/>(2028–29)</strong></td>
            <td>本科毕业设计（L4 Titans TTT复现 或 FPGA数字CIM+KV系统）</td>
            <td>按需选修先进封装/AI编译器专题，全力冲刺顶会与申博</td>
            <td>投稿 <strong>ISSCC/DAC/ISCA/NeurIPS</strong> + 收割全奖PhD/SP</td>
          </tr>
        </tbody>
      </table>

      <h2 class="teal">2. 大二小白“零门槛进组 + 深圳存算走廊卡位”策略</h2>
      <div class="grid-2" style="margin-bottom:1.8mm;">
        <div class="card card-accent-eu">
          <h3>瞄准校内哪些院系实验室？如何选模块？</h3>
          <p class="small">依托南科大导师制，大二春季跨院系联系 <strong>AIM、EEE 及深港微电子学院(SME)</strong> 在存内计算、FPGA/ASIC加速或边缘AI方向有流片/顶会产出的课题组。<strong>本科生切忌空手死磕模拟晶体管！</strong>优先认领“数字SRAM-CIM RTL仿真”、“Timeloop/Ramulator2架构建模”或“Agent认知记忆评测”等快产出模块。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>收割深圳“15公里硬科技与存算芯片走廊”</h3>
          <p class="small">校园15公里内汇聚了<strong>华为2012实验室、鹏城实验室、腾讯AI Infra、以及后摩智能/亿铸科技等头部存算独角兽研发分支</strong>。全英文教材体系让你无痛读懂ISSCC/ISCA论文，大三即可凭借RTL/记忆原型抢占产学研实习先机。</p>
        </div>
      </div>

      <h2 class="blue">3. 大二小白“每周15小时课外自学与实战”防挂科作息模板</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:15%;">时间区块</th>
            <th style="width:13%;">每周耗时</th>
            <th style="width:40%;">固定执行内容（精准分配给硬件仿真与认知算法）</th>
            <th style="width:32%;">周五/周日微交付验收标准</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>周二 / 周四晚</strong></td>
            <td class="mono"><strong>4 小时</strong></td>
            <td><strong>课程与数学筑基：</strong>看1–2节 MIT 6.5930 / Stanford CS217 或 CSAPP，推导Dataflow脉动阵列数据复用与矩阵微积分。</td>
            <td>产出1份带Dataflow或TTT梯度推导的Markdown笔记。</td>
          </tr>
          <tr>
            <td><strong>周三晚</strong></td>
            <td class="mono"><strong>2 小时</strong></td>
            <td><strong>论文与框架拆解：</strong>精读1篇 ISSCC/ISCA/NeurIPS 论文（如 d-Matrix、Google Titans 或 Zep Graphiti 架构）。</td>
            <td>画出模块架构图 + 记录3个硬件瓶颈或记忆消融结论。</td>
          </tr>
          <tr>
            <td><strong>周六全天</strong></td>
            <td class="mono"><strong>6 小时</strong></td>
            <td><strong>无干扰项目深潜（核心战力）：</strong>写 SystemVerilog/Verilator 仿真、调 Timeloop/NeuroSim、或写 Graphiti/Titans PyTorch 代码。</td>
            <td>至少1次完整可运行的 Git Commit + PPA曲线或评测得分图。</td>
          </tr>
          <tr>
            <td><strong>周日下午</strong></td>
            <td class="mono"><strong>3 小时</strong></td>
            <td><strong>“周五微交付”复盘：</strong>总结本周波形报错或记忆检索幻觉案例，整理成双语技术博客，并制定下周最小实验目标。</td>
            <td>绝不让一周颗粒无收：30个月累计120+可验证工程切片。</td>
          </tr>
        </tbody>
      </table>

      <div class="thesis-box violet" style="margin-top:1.3mm;">
        <strong>红线铁律：</strong>路径二兼具电路设计与前沿算法，切忌在四个层级平均用力导致GPA滑坡。<strong>大二以“GPA ≥ 3.75 + 锁死第2层系统主干 + 选定1个上下延伸方向”为最高纪律！</strong>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 4: SELF-STUDY RESOURCES PART 1 ====================
    h, f = chrome("PART 03", "科学自学资源库（上）：四层跨界技能树与圣经课程", 4)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">SELF-STUDY SYLLABUS PART I // T-SHAPED FULL-STACK CAPABILITY TREE &amp; COURSES</span>
          <h1>科学自学资源库（上）：T型四层跨界能力树、硬件加速器神课与数学/CS基石</h1>
        </div>
        <div class="tag">能力树与公开课</div>
      </div>

      <p>本科阶段切忌在四个层级平均用力导致流于表面。最科学的策略是：<strong>以“Layer 2 推理存储与互连系统”为中轴主干，向下扎穿“Layer 1 数字CIM/RTL设计”，或向上打通“Layer 3 认知记忆与测试时学习”</strong>，形成“T型+跨界”稀缺壁垒。</p>

      <div class="chart-wrap">
        {ch.svg_skill_tree_path_2()}
      </div>

      <h2 class="violet">1. 核心课程、教材与数学/CS基石清单（L0 → L3 分级推进）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:15%;">能力层级</th>
            <th style="width:35%;">精选顶级公开课与权威教材</th>
            <th style="width:27%;">核心解决的认知盲区</th>
            <th style="width:23%;">通关自测标准</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>L0 数学与<br/>CS四大件</strong><br/><span class="small">4–6周</span></td>
            <td>• <strong>《深入理解计算机系统》(CSAPP)</strong><br/>• <strong>《计算机体系结构：量化研究方法》</strong><br/>• <strong>线代(SVD低秩)、矩阵微积分、概率图模型</strong></td>
            <td>打牢虚存、Cache、分布式一致性；学会把AIM的<strong>PID/状态估计</strong>迁移到KV预算与芯片DVFS热管理</td>
            <td>完成 CSAPP 核心实验，能手推 SVD 低秩压缩与矩阵梯度更新</td>
          </tr>
          <tr>
            <td><strong>L1 数字CIM<br/>与PPA建模</strong><br/><span class="small">6–8周</span></td>
            <td>• <strong>MIT 6.5930</strong> (Hardware Arch for DL)<br/>• <strong>Stanford CS217</strong> (Hardware Accelerators)<br/>• <strong>ETH Onur Mutlu《PIM专题》</strong></td>
            <td>掌握脉动阵列、Dataflow数据流映射、6T/8T SRAM读写干扰、3D-DRAM混合键合与ADC量化误差根源</td>
            <td>用 <strong>SystemVerilog + Verilator</strong> 仿真小型脉动阵列并跑通 Timeloop</td>
          </tr>
          <tr>
            <td><strong>L2 推理存储<br/>与编译器中轴</strong><br/><span class="small">6–8周</span></td>
            <td>• <strong>Stanford CS149</strong> / <strong>GPU Mode</strong><br/>• <strong>CUDA / Triton</strong> 算子开发<br/>• Linux <span class="mono">io_uring</span> / RDMA Verbs</td>
            <td>掌握量化权重下推CIM/GPU、Prefill/Decode分离与零拷贝I/O路径，打通软硬件翻译官通道</td>
            <td>读懂 <strong>vLLM V1 / Mooncake</strong> 调度源码并实现基础量化Kernel</td>
          </tr>
          <tr>
            <td><strong>L3 认知记忆<br/>与测试时计算</strong><br/><span class="small">持续精进</span></td>
            <td>• <strong>Google Titans</strong> / <strong>Mamba-2 / RWKV</strong> 讲义<br/>• <strong>Mem0 / Letta / Zep Graphiti</strong> 官方文档<br/>• <strong>《Speech &amp; Language Processing》</strong></td>
            <td>彻底摆脱朴素切片RAG，理解时间演化知识图谱冲突消解、线性注意力与Surprise驱动的测试时参数记忆</td>
            <td>复现 <strong>TTT</strong> 梯度记忆更新机制，并独立搭建长程记忆评测流水线</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-top:1.3mm;">
        <div class="card card-accent-us">
          <h3>硬件分水岭：为什么重点学“全数字DIMC”而非纯模拟？</h3>
          <p class="small">模拟存算虽单宏能效极高，但外围ADC/DAC常吞噬50%+面积功耗且温漂严重。<strong>全数字SRAM-CIM（如d-Matrix/后摩）</strong>与<strong>3D-DRAM（如亿铸）</strong>才是大模型云/端量产主流；而<strong>STT/SOT-MRAM与ReRAM</strong>凭借零功耗保持与抗辐射主攻车规/具身端侧。</p>
        </div>
        <div class="card card-accent-eu">
          <h3>认知分水岭：从“无状态RAG”到“海马体式测试时记忆”</h3>
          <p class="small">Google Titans 用“短时Attention + 神经长程记忆”实现2M+上下文：日常琐碎信息自然衰减，唯有高 <strong>Surprise（惊奇度）</strong> 事件才触发测试时梯度更新写入权重；再叠加 Graphiti 双时序图谱，让硬件(CXL随机访存/CIM原位更新)与认知层终极交汇。</p>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 5: SELF-STUDY RESOURCES PART 2 ====================
    h, f = chrome("PART 03", "科学自学资源库（下）：开源靶场、必读论文与零浪费阶梯", 5)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">SELF-STUDY SYLLABUS PART II // OPEN-SOURCE TOOLING, PAPERS &amp; ZERO-WASTE HARDWARE TIERS</span>
          <h1>科学自学资源库（下）：高ROI开源仿真靶场、核心论文与本科硬件投入阶梯</h1>
        </div>
        <div class="tag">开源靶场与避坑</div>
      </div>

      <h2 class="violet">1. 精选高ROI开源工具链与实战靶场（零流片经费也能做出顶会级成果）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:23%;">开源仓库 / 仿真靶场</th>
            <th style="width:15%;">所属层级</th>
            <th style="width:32%;">核心训练目标与源码任务</th>
            <th style="width:30%;">可交付简历产出 (Artifact)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="mono">verilator/verilator</span><br/><span class="mono">NVlabs/timeloop</span><br/><span class="mono">Accelergy</span></td>
            <td><strong>L1 数字CIM</strong><br/><span class="small">纯CPU笔记本</span></td>
            <td>编写脉动阵列/全数字CIM宏Verilog RTL；用Timeloop+Accelergy建模不同Dataflow的能量与面积(PPA)</td>
            <td>大模型Attention在SRAM-CIM与3D-DRAM上的PPA映射优化报告</td>
          </tr>
          <tr>
            <td><span class="mono">CMU-SAFARI/ramulator2</span><br/><span class="mono">NeuroSim</span></td>
            <td><strong>L1/L2 存算架构</strong><br/><span class="small">纯CPU笔记本</span></td>
            <td>理解DRAM Bank时序、HBM-PIM指令扩展；对比SRAM-CIM、3D-DRAM、ReRAM在推理下的精度与能效</td>
            <td>扩展支持自定义KV卸载与PIM近存计算的混合体系结构仿真器</td>
          </tr>
          <tr>
            <td><span class="mono">kvcache-ai/Mooncake</span><br/><span class="mono">LMCache/LMCache</span><br/><span class="mono">vllm-project/vllm</span></td>
            <td><strong>L2 推理存储中轴</strong><br/><span class="small">单卡/模拟环境</span></td>
            <td>掌握Prefill/Decode分离调度、RDMA传输、内容哈希前缀树与跨层KV卸载</td>
            <td>本地双卡或模拟环境下的TTFT、前缀命中率与吞吐压测Benchmark</td>
          </tr>
          <tr>
            <td><span class="mono">getzep/graphiti</span><br/><span class="mono">mem0ai/mem0</span><br/><span class="mono">letta-ai/letta</span></td>
            <td><strong>L3 认知记忆层</strong><br/><span class="small">CPU / API / 单卡</span></td>
            <td>实战Mem0偏好抽取、Letta OS级分页、Graphiti双时序边版本控制，解决跨会话事实冲突</td>
            <td>面向医疗/代码/个人助理的“防幻觉跨会话记忆Agent”开源原型</td>
          </tr>
          <tr>
            <td><strong>Titans / TTT 复现</strong><br/><span class="mono">LoCoMo / LongMemEval</span></td>
            <td><strong>L3/L4 前沿算法</strong><br/><span class="small">单卡4090</span></td>
            <td>复现Titans惊奇度测试时权重更新；用LoCoMo、LongMemEval与Needle-in-a-Haystack做消融</td>
            <td>长程记忆遗忘率与幻觉率定量消融实验报告及开源实现</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-top:1.3mm; margin-bottom:1.5mm;">
        <div class="card card-accent-kr">
          <h3>2. 路径二必读8篇里程碑文献与顶会雷达</h3>
          <ul class="clean small">
            <li><strong>电路与CIM：</strong>① <em>Eyeriss</em> (MIT Sze, 数据流圣经)；② <em>A Modern Primer on PIM</em> (Mutlu)；③ d-Matrix / 后摩 / 亿铸全数字DIMC与3D-DRAM架构白皮书及ISSCC代表作。</li>
            <li><strong>存储与池化：</strong>④ <em>Mooncake</em> (FAST'25)；⑤ <em>DeepSeek 3FS &amp; MLA</em> 技术报告；⑥ CXL 3.1/3.2 机架级内存池化综述。</li>
            <li><strong>认知记忆：</strong>⑦ <em>Titans: Learning to Memorize at Test Time</em> (Google)；⑧ <em>MemGPT (Letta)</em> 与 <em>Zep: Temporal Knowledge Graph (Graphiti)</em>。</li>
          </ul>
        </div>
        <div class="card card-accent-us">
          <h3>3. 本科生“零浪费”算力与硬件进阶阶梯</h3>
          <ul class="clean small">
            <li><strong>第1级（¥0 · 个人笔记本）：</strong>Ubuntu + Verilator + Timeloop + Ramulator 2.0 + NeuroSim，覆盖全部L1–L2架构建模，无需花钱流片！</li>
            <li><strong>第2级（¥0 · 校内/Colab单卡）：</strong>用于运行 Mem0/Graphiti 本地小模型记忆评测与 Titans 轻量级梯度更新实验。</li>
            <li><strong>第3级（¥300–1,000 · 开源FPGA开发板）：</strong>若偏硬件路线，可在大三借用实验室或自购入门级 Artix-7/Zynq FPGA，把数字CIM核烧录实测功耗与频率！</li>
            <li><strong>第4级（¥0 · 实验室MPW流片/企业集群）：</strong>进SME/EEE流片组或后摩/亿铸/月之暗面实习，零成本参与28nm以下真实流片测试或大规模集群联调。</li>
          </ul>
        </div>
      </div>

      <div class="card-dark" style="padding:2.2mm 3.4mm;">
        <div style="font-size:8.3pt; font-weight:700; color:#A78BFA; margin-bottom:0.6mm;">★ 南科大本科生切入路径二的三大“避坑铁律”</div>
        <p class="small" style="margin:0;">① <strong>拒绝只用LangChain套壳RAG：</strong>必须深入 Graphiti 双时序冲突消解、Titans 测试时记忆或魔改 Mooncake 调度；② <strong>拒绝无流片渠道硬搓模拟电路：</strong>本科生无先进PDK与流片预算，主攻数字SRAM-CIM RTL、FPGA原型或周期精确仿真；③ <strong>拒绝只刷高GPA不写工程代码：</strong>确保简历每个Bullet都有 GitHub Verilog/C++20/PyTorch Repo 支撑。</p>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 6: PROJECTS L1 & L2 ====================
    h, f = chrome("PART 04", "从易到难四大钻研项目（上）：L1 入门 & L2 进阶", 6)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">PROGRESSIVE HANDS-ON PROJECTS (PART I) // LEVEL 1 (RTL/PPA) &amp; LEVEL 2 (CIM MODELING)</span>
          <h1>值得认真钻研的阶梯项目（上）：L1 脉动阵列PPA映射 &amp; L2 3D-DRAM/CIM仿真</h1>
        </div>
        <div class="tag">L1–L2 项目蓝图</div>
      </div>

      <p>存算一体赛道最容易劝退小白的地方在于“以为必须花几十万流片才能做科研”。其实从 Stanford、MIT 到 ETH，顶会架构师在流片前80%的核心工作都在<strong>RTL原型 + 周期精确仿真 + PPA数据流建模</strong>中完成——大二笔记本就能完美起步！</p>

      <div class="proj-card" style="border-left:4px solid #0F766E;">
        <div class="proj-head">
          <div class="proj-title">项目 L1（易·零流片起步）：SystemVerilog 脉动阵列与 Timeloop 注意力 CIM 映射优化</div>
          <div class="proj-meta"><span class="badge b-kr">大二下 · 4–6周</span><span class="badge b-slate">笔记本开源工具 ¥0</span></div>
        </div>
        <div class="grid-2">
          <div>
            <p class="small"><strong>为什么值得钻研？</strong>这是通往 MIT 6.5930、Stanford CS217 及数字存算芯片前端开发的黄金入门砖。手写一个INT8脉动阵列并用周期精确工具算出面积/功耗/能效（PPA），能让你彻底明白为什么数据搬运占90%能耗。</p>
            <p class="small"><strong>核心技术栈：</strong><span class="mono">SystemVerilog/Chisel + Verilator + Timeloop + Accelergy</span>。</p>
          </div>
          <div>
            <p class="small"><strong>分步攻坚路线：</strong><br/>
            ① Week 1–2：用 SystemVerilog 或 Chisel 编写一个 8×8 INT8 权重固定(Weight-Stationary)脉动阵列，在 Verilator 下跑通矩阵乘波形与单元验证；<br/>
            ② Week 3–4：安装 MIT <span class="mono">Timeloop + Accelergy</span>，对标 Llama/Transformer Attention 算子建立 SRAM 缓冲与乘加阵列架构描述文件；<br/>
            ③ Week 5–6：搜索对比 Weight-Stationary vs Output-Stationary 数据流下的片外访存次数与 TOPS/W 能效比，输出可视化对比图。</p>
          </div>
        </div>
        <div style="background:#F0FDFA; border:1px solid #99F6E4; border-radius:3px; padding:1.3mm 2.3mm; margin-top:0.9mm;" class="small">
          <strong>硬性验收标准 &amp; 简历包装：</strong>Verilator 仿真 100% 通过随机矩阵验证；Timeloop 报告给出至少 3 种数据流映射的片外 DRAM 访存降幅定量对比。<strong>简历话术：</strong>“基于 SystemVerilog 实现 8×8 脉动阵列并通过 Verilator 验证，结合 Timeloop 完成 Attention 算子数据流优化，片外访存能耗降低 40%+。”
        </div>
      </div>

      <div class="proj-card" style="border-left:4px solid #1D4ED8; margin-bottom:1.4mm;">
        <div class="proj-head">
          <div class="proj-title">项目 L2（中·进阶实战）：Ramulator 2 + NeuroSim 3D-DRAM 与数字 SRAM-CIM 对比仿真</div>
          <div class="proj-meta"><span class="badge b-us">大三上 · 6–8周</span><span class="badge b-slate">纯CPU / 实验室服务器</span></div>
        </div>
        <div class="grid-2">
          <div>
            <p class="small"><strong>为什么值得钻研？</strong>2026年工业界正在发生从传统 HBM 到<strong>全数字 SRAM-CIM (d-Matrix/后摩)</strong> 与 <strong>3D-DRAM存算 (亿铸)</strong> 的路线分化。通过建模定量回答“7B大模型在Decode阶段该用哪种存算架构”，可直接对标 ISCA/MICRO 论文方法论。</p>
            <p class="small"><strong>核心技术栈：</strong><span class="mono">CMU-SAFARI/ramulator2 + NeuroSim + Python PPA分析</span>。</p>
          </div>
          <div>
            <p class="small"><strong>分步攻坚路线：</strong><br/>
            ① Week 1–2：深入阅读 Ramulator 2.0 内存控制器源码，扩展一条自定义近存计算（PIM）Bank 级归约指令的时序模型；<br/>
            ② Week 3–5：在 NeuroSim 中分别配置 28nm 数字 SRAM-CIM、3D-DRAM 架构与模拟 ReRAM 参数（引入ADC能耗与精度损失项）；<br/>
            ③ Week 6–8：输入 7B 模型 Prefill (算力密集) 与 Decode (访存密集) 混合负载，定量对比吞吐(tokens/s)、TOPS/W 与片上容量溢出代价。</p>
          </div>
        </div>
        <div style="background:#EFF6FF; border:1px solid #BFDBFE; border-radius:3px; padding:1.3mm 2.3mm; margin-top:0.9mm;" class="small">
          <strong>硬性验收标准 &amp; 简历包装：</strong>产出一份完整的架构级定量消融报告，清晰复现“Decode 阶段 PIM/CIM 能耗降低 70%+、吞吐提升 2–8×”的物理边界。<strong>简历话术：</strong>“扩展 Ramulator 2.0 支持 Bank 级近存规约指令并联合 NeuroSim 建模，定量揭示 3D-DRAM 与数字 SRAM-CIM 在大模型 Prefill/Decode 阶段的性能剪刀差。”
        </div>
      </div>

      <div class="thesis-box violet" style="margin-top:0.8mm;">
        <strong>大三上里程碑检查点：</strong>完成 <strong>L1 + L2</strong> 后，你已经用零流片成本掌握了全球 Top10 硬件/CIM 实验室导师最看重的 <strong>RTL仿真 + 体系结构建模 + PPA量化思维</strong>，可直接敲开 EEE/SME 课题组及海外暑研大门！
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 7: PROJECTS L3 & L4 + RAMP CHART ====================
    h, f = chrome("PART 04", "从易到难四大钻研项目（下）：L3 认知记忆 & L4 旗舰", 7)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">PROGRESSIVE HANDS-ON PROJECTS (PART II) // LEVEL 3 (COGNITIVE MEMORY) &amp; LEVEL 4 (CAPSTONE)</span>
          <h1>值得认真钻研的阶梯项目（下）：L3 Graphiti防幻觉记忆 &amp; L4 Titans/FPGA旗舰</h1>
        </div>
        <div class="tag">L3–L4 旗舰蓝图</div>
      </div>

      <div class="chart-wrap">
        {ch.svg_project_ladder("path_2")}
      </div>

      <div class="proj-card" style="border-left:4px solid #6D28D9;">
        <div class="proj-head">
          <div class="proj-title">项目 L3（难·认知记忆破壁）：基于 Zep Graphiti 双时序图谱 + Mem0 的防幻觉记忆原型</div>
          <div class="proj-meta"><span class="badge b-eu">大三下 · 8–10周</span><span class="badge b-slate">单卡4090 / API</span></div>
        </div>
        <div class="grid-2">
          <div>
            <p class="small"><strong>产业价值：</strong>2026年最痛的Agent落地难题是“多轮对话越聊越傻、新旧事实互相覆盖”。Graphiti通过为知识图谱边赋予<strong>有效时间区间与版本控制</strong>，成为金融/医疗/工业合规代理的核心护城河。</p>
            <p class="small"><strong>技术栈：</strong><span class="mono">Zep Graphiti + Mem0 / Letta + LoCoMo / LongMemEval基准</span>。</p>
          </div>
          <div>
            <p class="small"><strong>核心步骤：</strong>① 构建含动态事实变更的100+轮个人助理或代码库演化测试集；② 分别搭建“朴素向量RAG”、“Mem0事实抽取”、“Graphiti双时序图谱”三条管线；③ 实现冲突事实（如偏好变更/版本升级）自动失效与历史溯源；④ 在 <strong>LoCoMo / LongMemEval</strong> 上跑出召回率、事实冲突幻觉率与P95检索延迟三项消融对比。</p>
          </div>
        </div>
        <div style="background:#F5F3FF; border:1px solid #DDD6FE; border-radius:3px; padding:1.2mm 2.2mm; margin-top:0.8mm;" class="small">
          <strong>验收标准：</strong>在事实冲突演化测试集中，相比朴素向量RAG将记忆幻觉率降低 <strong>50%+</strong> 且多跳检索延迟可控；开源代码库附完整评测脚本与可视化时序图谱Demo。
        </div>
      </div>

      <div class="proj-card" style="border-left:4px solid #0B132B; margin-bottom:1.1mm;">
        <div class="proj-head">
          <div class="proj-title">项目 L4（旗舰·毕设/顶会级 · 二选一）：Titans 测试时记忆(TTT) OR FPGA数字CIM+KV系统</div>
          <div class="proj-meta"><span class="badge b-navy">大三暑–大四 · 12–16周</span><span class="badge b-slate">毕设 / 顶会一作冲击</span></div>
        </div>
        <div class="grid-2">
          <div class="card" style="padding:1.7mm 2.3mm; background:#F8FAFC;">
            <h3 style="color:#6D28D9;">方向 L4-A（算法+架构双栖）：Google Titans 测试时神经记忆复现与映射</h3>
            <p class="small"><strong>对标：</strong>Google Titans (TTT) + Stanford/Princeton 神经记忆研究。<br/>
            <strong>实战内容：</strong>用 PyTorch 复现“短时Attention + 神经长程记忆模块”双分支原型，实现基于 <strong>Surprise（惊奇度）梯度</strong>的测试时在线参数巩固；在 Needle-in-a-Haystack 超长上下文任务中消融衰减率，并评估其原位权重更新对 MRAM/CIM 硬件写入耐久度与带宽的需求。</p>
          </div>
          <div class="card" style="padding:1.7mm 2.3mm; background:#F8FAFC;">
            <h3 style="color:#0F766E;">方向 L4-B（硬核全栈系统）：FPGA数字SRAM-CIM核 + Mooncake/LMCache协同</h3>
            <p class="small"><strong>对标：</strong>ETH Benini PULP + 清华/后摩软硬协同架构。<br/>
            <strong>实战内容：</strong>在实验室FPGA（或Verilator+SystemC全周期仿真）上部署精简版全数字SRAM-CIM量化推理核，上层对接 <span class="mono">LMCache / Mooncake</span> 实现热KV驻留片上、温冷KV分级流式卸载，打通“认知KV流→硬件存算阵列”端到端闭环实测。</p>
          </div>
        </div>
      </div>

      <div class="thesis-box violet" style="margin-top:0.8mm;">
        <strong>一箭三雕策略：</strong>L4项目既可作为<strong>南科大本科毕设</strong>，更具备冲击 <strong>ISCA / DAC / NeurIPS / ICLR</strong> 的新颖跨界视角——全美/欧/韩顶尖导师最爱这种“懂硬件也能跑TTT算法”的复合胚子！
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 8: CAREER PLANNING PART 1 - GRADUATE SCHOOL ====================
    h, f = chrome("PART 05", "未来生涯发展规划（上）：全球十大CIM/记忆实验室矩阵", 8)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CAREER &amp; GRADUATE STRATEGY PART I // GLOBAL TOP 10 CIM &amp; MEMORY LABS</span>
          <h1>未来生涯发展规划（上）：2028–2031 全球十大存算与AI记忆实验室深造矩阵</h1>
        </div>
        <div class="tag">名校深造与套磁</div>
      </div>

      <p>存算一体与AI记忆架构属于典型的<strong>“重流片、重集群、重产学研闭环”</strong>方向。选校绝不能只看综合排名，必须精准锚定拥有 TSMC/Samsung 先进工艺 MPW 流片通道、或百卡级开源推理/认知记忆集群的课题组。</p>

      <table class="compact">
        <thead>
          <tr>
            <th style="width:19%;">区域与靶向梯队</th>
            <th style="width:26%;">核心课题组 / 领衔导师</th>
            <th style="width:25%;">代表成果与产业直通车</th>
            <th style="width:30%;">南科大AIM学子申请与套磁切入点</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="badge b-us">US</span> <strong>电路与CIM双子星</strong><br/><span class="small">Stanford / MIT / Princeton</span></td>
            <td>Stanford (<strong>Horowitz/Rain/SAIL</strong>)<br/>MIT CSAIL (<strong>Sze / Han</strong>)<br/>Princeton (<strong>Naveen Verma</strong>)</td>
            <td>Eyeriss、EnCharge AI、Rain AI；ISSCC/VLSI论文收割机，PhD全奖</td>
            <td><strong>L1/L4-B敲门砖：</strong>展示数字CIM RTL/FPGA原型、Timeloop优化或参与28nm流片测试。</td>
          </tr>
          <tr>
            <td><span class="badge b-us">US</span> <strong>系统与PIM大本营</strong><br/><span class="small">Berkeley / CMU / Gatech</span></td>
            <td>Berkeley (<strong>SkyLab / BAIR</strong>)<br/>CMU (<strong>Mutlu SAFARI</strong>)<br/>Georgia Tech (<strong>Yu Shimeng</strong>)</td>
            <td>vLLM、Ramulator 2.0、<strong>NeuroSim</strong>；全美CXL/CIM/记忆系统核心输出地</td>
            <td><strong>L2/L3敲门砖：</strong>用 NeuroSim/Ramulator2 建模报告或 vLLM/Graphiti 开源PR直击导师痛点。</td>
          </tr>
          <tr>
            <td><span class="badge b-eu">EU</span> <strong>ETH Zürich<br/>数字CIM与架构重镇</strong></td>
            <td><strong>Luca Benini</strong> (PULP / D-IMC)<br/><strong>Onur Mutlu</strong> (PIM / DRAM)</td>
            <td>全球开源RISC-V与全数字IMC标杆；MSc仅~1,500 CHF/年，PhD高薪</td>
            <td>英文全英课表100%对齐；提交 Chisel/SystemVerilog 开源数字CIM仓库+量化对比极具杀伤力。</td>
          </tr>
          <tr>
            <td><span class="badge b-kr">KR</span> <strong>KAIST / SNU<br/>HBM4与封装圣地</strong></td>
            <td>KAIST (<strong>Joungho Kim TERA Lab</strong>)<br/>SNU (电气/计算机 HBM/CXL)</td>
            <td>SK海力士/三星官方联合实验室，直通HBM4与3D封装物理原型；全奖+EPSS</td>
            <td>全英授课+免学费+时差1小时；毕业可拿高额OP分红或借韩系封装经历赴美/回国。</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">CN</span> <strong>清华 / 南科大协同</strong><br/><span class="small">大湾区芯片与生态中心</span></td>
            <td>清华微电子/集成电路学院<br/><strong>南科大 AIM + EEE + SME</strong></td>
            <td>ISSCC主力 + 华为/后摩/亿铸/大湾区芯片企业联培，全公费高补助</td>
            <td>大二进校内SME/EEE流片或系统组积累，进可冲美欧韩Top10 PhD，退可保研清北/直通大厂。</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-top:1.3mm; margin-bottom:1.5mm;">
        <div class="card card-accent-navy">
          <h3>让美/欧/韩导师3秒回信的三大硬通货 Artifact</h3>
          <ul class="clean small">
            <li><strong>① GitHub获Star仓库：</strong>Ramulator 2 扩展模块、Timeloop CIM映射、或 Graphiti/Titans 评测原型。</li>
            <li><strong>② 可运行RTL→FPGA原型：</strong>附波形截图与实测功耗/频率的开源数字CIM代码库。</li>
            <li><strong>③ 扎实实验论文（哪怕在投）：</strong>在 NeurIPS / ICLR / ISCA / DAC / ISSCC 处于 Under Review 的预印本。</li>
          </ul>
        </div>
        <div class="card card-accent-eu">
          <h3>路径二英文套磁信标准结构（突出“软硬双栖”稀缺性）</h3>
          <div style="background:#FFFFFF;border:1px solid #CBD5E1;border-radius:3px;padding:1.7mm 2.2mm;font-family:'Consolas','Noto Sans Mono CJK SC',monospace;font-size:6.55pt;line-height:1.35;color:#0F172A;">
            <strong>Subject:</strong> PhD / Summer Research Inquiry: Digital CIM &amp; Test-Time Memory Modeling (SUSTech)<br/><br/>
            Dear Prof. [Last Name],<br/>
            I am a junior in Automation (AIM) at SUSTech (English-taught, GPA X.XX/4.0), bridging digital CIM modeling and long-context memory. Following your [ISSCC/ISCA/NeurIPS] work "[Title]", I extended [NeuroSim/Timeloop/Titans] in my repo ([link]) and quantified [X% energy reduction / hallucination drop].<br/><br/>
            I would love to contribute to your group's work on [Topic]. Attached are my CV and a 1-page technical summary.<br/>
            Sincerely, [Your Name]
          </div>
        </div>
      </div>

      <div class="thesis-box violet" style="margin-top:0.5mm;">
        <strong>大二到大四季度行动锚点：</strong>2027 Q1–Q2（L1+进组+语言初战）→ 2027 Q3–Q4（L2+11月发套磁信）→ 2028 Q1–Q3（L3+海外暑研或后摩/亿铸/月之暗面实习）→ 2028 Q4–2029 Q2（L4投稿+PhD/保研/SP收割）。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 9: CAREER PLANNING PART 2 - 10-YEAR ROADMAP & CYBERNETICS ====================
    h, f = chrome("PART 05", "未来生涯发展规划（下）：十年职业、薪酬与控制论心法", 9)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CAREER STRATEGY PART II // 10-YEAR TRAJECTORY, HIGH-MOAT SECTORS &amp; CYBERNETICS</span>
          <h1>未来生涯发展规划（下）：2026–2035 十年职业蓝图、薪酬PPP与控制论防烧毁体系</h1>
        </div>
        <div class="tag">十年蓝图与心法</div>
      </div>

      <div class="chart-wrap">
        {ch.svg_career_comp_trajectory("path_2")}
      </div>

      <h2 class="violet">1. 2026–2035 六大高附加值蓝海卡位角色与标杆雇主</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:23%;">高附加值蓝海赛道</th>
            <th style="width:11%;">2035 TAM</th>
            <th style="width:25%;">核心卡点与护城河来源</th>
            <th style="width:21%;">南科大AIM最佳角色</th>
            <th style="width:20%;">全球/国内标杆雇主</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>HBM4定制底片与3D封装</strong></td>
            <td class="mono">$145B</td>
            <td>4nm Base Die逻辑、混合键合良率</td>
            <td>互连架构 / 热-电-力协同仿真</td>
            <td>SK海力士(10% OP峰值$40–50万)、三星、长鑫</td>
          </tr>
          <tr>
            <td><strong>云侧全数字DIMC / 3D-DRAM</strong></td>
            <td class="mono">$58B</td>
            <td>无损精度数字宏 + CUDA兼容编译栈</td>
            <td>CIM RTL工程师 / AI编译器后端</td>
            <td>d-Matrix ($20亿估值)、亿铸科技、华为2012</td>
          </tr>
          <tr>
            <td><strong>端侧SRAM/Flash/MRAM存算</strong></td>
            <td class="mono">$42B+$38B</td>
            <td>零功耗休眠瞬时唤醒、车规/具身合规</td>
            <td>端侧NPU架构 / 边缘嵌入式系统</td>
            <td>后摩智能(150+定点)、知存、苹芯、EnCharge</td>
          </tr>
          <tr>
            <td><strong>CXL池化与Agent认知记忆</strong></td>
            <td class="mono">$72B+$65B</td>
            <td>双时序图谱防幻觉 + Titans TTT内化</td>
            <td>认知记忆算法 / KV存储架构师</td>
            <td>Google、Anthropic、月之暗面、Zep/Mem0</td>
          </tr>
        </tbody>
      </table>

      <div class="card-dark" style="margin:1.3mm 0; padding:2.2mm 3.2mm;">
        <div style="font-size:8.4pt; font-weight:700; color:#38BDF8; margin-bottom:1.1mm;">2. 长期主义工程学：用南科大AIM的“控制论（Cybernetics）”驾驭长周期硬核成长</div>
        <div class="grid-3">
          <div style="background:rgba(255,255,255,0.06);padding:1.8mm;border-radius:4px;">
            <div class="bold" style="color:#FDBA74;font-size:7.6pt;">参考输入 r(t) 与负反馈 e(t)</div>
            <div class="small" style="color:#E2E8F0;">把仿真报错或论文被拒产生的落差 e(t)=r(t)−y(t) 当作负反馈梯度而非内耗，48小时内定位瓶颈并迭代。</div>
          </div>
          <div style="background:rgba(255,255,255,0.06);padding:1.8mm;border-radius:4px;">
            <div class="bold" style="color:#34D399;font-size:7.6pt;">卡尔曼滤波：过滤FOMO噪声</div>
            <div class="small" style="color:#E2E8F0;">屏蔽“某方向已死”的社媒噪音，只采信顶会论文接收、头部JD与自身GitHub提交曲线，执行双周复盘。</div>
          </div>
          <div style="background:rgba(255,255,255,0.06);padding:1.8mm;border-radius:4px;">
            <div class="bold" style="color:#60A5FA;font-size:7.6pt;">PID防烧毁：P聚焦 / I沉淀 / D阻尼</div>
            <div class="small" style="color:#E2E8F0;">每天锁定1–2个硬核Block(P)，踩坑写成可复用脚本(I)，强制7.5h睡眠与有氧运动作为阻尼项(D)防止崩盘。</div>
          </div>
        </div>
      </div>

      <div class="thesis-box" style="margin-top:0.8mm;">
        <strong>2026–2035 十年财富与风险律：</strong>中国骨干名义虽为硅谷35%–54%，但<strong>税后PPP达硅谷70%+</strong>；且“懂PyTorch的芯片人”与“懂CIM/CXL的记忆算法人”能同时对冲芯片生态锁定（深耕Triton/MLIR通用栈）与静态RAG淘汰（转向TTT神经记忆），十年常青！
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 10: PATH 2 vs PATH 1 COMPARISON ====================
    h, f = chrome("PART 06", "双轨全景对比：路径二 vs 路径一 相同与不同之处", 10)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">DUAL-TRACK COMPARISON // CIM &amp; COGNITIVE MEMORY (PATH 2) VS AI MEMORY SYSTEMS (PATH 1)</span>
          <h1>双轨全景对比：路径二与路径一的相同底座、核心分岔与大二零后悔切换协议</h1>
        </div>
        <div class="tag">双轨战略对比</div>
      </div>

      <div class="chart-wrap">
        {ch.svg_radar_comparison()}
      </div>

      <h2 class="violet">1. 路径二（存算一体与AI记忆）vs 路径一（AI内存系统）核心维度对照表</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:14%;">对比维度</th>
            <th style="width:28%;">两条路径的【相同之处】（共同底座）</th>
            <th style="width:29%;"><span class="badge b-eu">路径二</span> 存算一体与AI记忆架构（不同之处）</th>
            <th style="width:29%;"><span class="badge b-cn">路径一</span> AI内存系统与推理存储栈（不同之处）</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>第一性矛盾<br/>与物理对象</strong></td>
            <td>都在攻克<strong>“存储墙”（70% Decode访存受限、90%数据搬运能耗）</strong>，本质都是让AI记忆更低延迟、低成本流动。</td>
            <td>聚焦<strong>“打破冯诺依曼边界 + 认知演化”</strong>：数字SRAM/3D-DRAM存算芯片 + Graphiti双时序图谱 + Titans测试时记忆。</td>
            <td>聚焦<strong>“冯诺依曼体系内的存储层级极致优化”</strong>：HBM4、CXL 3.1池化、GPU显存分页与3FS全闪存储旁路。</td>
          </tr>
          <tr>
            <td><strong>共享课表与<br/>工具差异</strong></td>
            <td>大二共享 <strong>CSAPP、操作系统、计组、C++20/Python、Ramulator 2.0、vLLM/Mooncake/LMCache、io_uring</strong>。</td>
            <td>双向延伸<strong>硬件电路 &amp; 认知算法</strong>：SystemVerilog/Chisel、Timeloop/NeuroSim、Mem0/Letta/Zep Graphiti/Titans。</td>
            <td>偏重<strong>软件系统与算子栈</strong>：CXLMemSim、Triton/CUTLASS、<span class="mono">ncu</span> Roofline剖析、RDMA Verbs与分布式调度。</td>
          </tr>
          <tr>
            <td><strong>L1→L4 项目<br/>硬通货差异</strong></td>
            <td>均坚持<strong>“零基础起步→开源仓库→定量消融基准”</strong>，拒绝只用LangChain调包的浅层应用开发。</td>
            <td><strong>跨层芯片与认知交付：</strong>脉动阵列/Timeloop PPA、3D-DRAM CIM建模、Graphiti防幻觉Agent、Titans TTT复现/FPGA核。</td>
            <td><strong>生产级Infra交付：</strong>CXL KV仿真、Triton 80%+带宽算子、vLLM+LMCache PR、io_uring 仿3FS零拷贝引擎。</td>
          </tr>
          <tr>
            <td><strong>名校实验室与<br/>产业雇主阵地</strong></td>
            <td>均可直通 <strong>Stanford/MIT/Berkeley/CMU/ETH/KAIST/SNU/清华/南科大</strong>，同享中美韩高薪与70–74% CN PPP。</td>
            <td><strong>名校：</strong>Princeton(Verma)、GT(Yu Shimeng)、ETH(Benini)、KAIST TERA；<strong>雇主：</strong>d-Matrix、后摩、亿铸、知存、月之暗面。</td>
            <td><strong>名校：</strong>UIUC(Ghose/Kim)、ETH SAFARI、KAIST CAMELab、清华MADSys；<strong>雇主：</strong>Astera Labs、澜起、DeepSeek、字节、SK海力士。</td>
          </tr>
          <tr>
            <td><strong>职业周期与<br/>风险收益比</strong></td>
            <td>均避开应用层内卷，拥有10年以上技术复利护城河，且均适合用自动化<strong>PID/卡尔曼滤波思维</strong>管理长周期成长。</td>
            <td><strong>跨界壁垒最厚、科研差异化拉满：</strong>同时懂数字CIM与认知记忆的人才全球凤毛麟角，但硬件方向更依赖流片/实验平台。</td>
            <td><strong>岗位基数极大、变现最快：</strong>纯软件Infra即可进大厂拿顶薪(0.15供需比)，硬件依赖低，抗单一路线洗牌极强。</td>
          </tr>
        </tbody>
      </table>

      <div class="thesis-box violet" style="margin-top:1.3mm;">
        <strong>给南科大AIM大二小白的“70%共享底座 + 大三精准分流”零后悔协议：</strong><br/>
        <strong>① 大二全年（前12个月）完全不必纠结二选一！</strong> 两条路径的底层地基（CSAPP + 操作系统 + C++20 + 体系结构 + <span class="mono">Ramulator 2.0</span> + 推理KV基础栈）重合度高达 <strong>70%+</strong>。<br/>
        <strong>② 大三上末期按“心流体感”精准分流：</strong>如果你更着迷于“推演数字CIM阵列PPA、让Agent在测试时通过Surprise更新记忆权重、用跨层创新冲刺顶级PhD”，坚定深耕<strong>路径二（存算一体与AI记忆）</strong>；如果你在写Triton GPU算子、调 <span class="mono">io_uring</span> 与分布式集群KV调度时最爽，果断切入<strong>路径一（AI内存系统）</strong>！
      </div>
      {f}
    </section>
    """)

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>南科大自动化大二成长规划（路径二）：存算一体与AI记忆架构双锚版</title>
<style>{css}</style>
</head>
<body>
{''.join(pages)}
{AUDIT_SCRIPT}
</body>
</html>"""
    return html


if __name__ == "__main__":
    html = build_html()
    compile_html_to_pdf(html, OUT_HTML, OUT_PDF, "path_2", PREVIEW_DIR)
