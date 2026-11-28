# -*- coding: utf-8 -*-
"""
Build script for Path 1 PDF:
南科大自动化大二成长规划（路径一）：AI内存系统与推理存储栈全栈发展规划（2026–2035）
Based on 《AI内存系统领域产业、薪资、名校与自学全景白皮书（2026–2035）》
10-page A4 zero-overflow publication-grade PDF.
"""
from pathlib import Path
from styles import get_css
import charts_memory as ch
from pdf_compiler import AUDIT_SCRIPT, compile_html_to_pdf

SCRIPT_DIR = Path(__file__).resolve().parent
PKG_DIR = SCRIPT_DIR.parent
OUT_HTML = SCRIPT_DIR / "path_1_ai_memory.html"
OUT_PDF = PKG_DIR / "南科大自动化大二成长规划_路径一_AI内存系统与推理存储全栈版_2026.pdf"
PREVIEW_DIR = PKG_DIR / "preview_pages_path1"


def chrome(sec: str, name: str, pg: int, total: int = 10) -> tuple[str, str]:
    h = f"""
    <div class="page-header">
      <div class="ph-left">{sec} // {name}</div>
      <div class="ph-right">路径一 · AI内存系统与推理存储全栈成长规划（南科大AIM大二定制版）</div>
    </div>
    """
    f = f"""
    <div class="page-footer">
      <div>SUSTECH AIM SOPHOMORE PLAYBOOK · PATH 01 (AI MEMORY SYSTEMS &amp; KV STORAGE INFRA) · 2026–2035</div>
      <div class="pf-num">P.{pg:02d} / {total:02d}</div>
    </div>
    """
    return h, f


def build_html() -> str:
    css = get_css("path_1")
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
          <div>PERSONALIZED GROWTH &amp; CAREER BLUEPRINT // PATH 01 — AI MEMORY SYSTEMS &amp; KV INFRA</div>
          <div class="cover-pill">路径一 · AI内存系统与推理存储栈</div>
        </div>

        <div class="cover-hero">
          <div class="cover-kicker">HBM4 &amp; CXL 3.1 · TRITON KERNELS · vLLM / LMCACHE · MOONCAKE · DEEPSEEK 3FS</div>
          <h1 class="cover-title">
            南科大自动化大二小白<br/>
            <span class="hl">AI内存系统与推理存储栈</span><br/>
            自我发展计划与十年职业规划
          </h1>
          <p class="cover-subtitle">
            基于《AI内存系统领域产业、薪资、名校与自学全景白皮书（2026–2035）》深度定制——为处于起步期的南方科技大学自动化（AIM）大二同学，打造从“零GPU仿真”到“集群级分布式KV存储引擎”的科学自学路径、L1→L4阶梯项目与2026–2035升学高薪蓝图。
          </p>

          <div class="cover-persona">
            <div>
              <div class="lbl">TARGET PERSONA // 定制画像</div>
              <div class="val">南方科技大学 自动化与智能制造学院 (AIM) · 本科大二起步期</div>
            </div>
            <div>
              <div class="lbl">CORE IDENTITY // 终极标签</div>
              <div class="val">“懂HBM/CXL硬件时序 × 驾驭KV推理存储OS”稀缺系统架构师</div>
            </div>
          </div>

          <div class="cover-pillars">
            <div class="cover-pillar">
              <div class="num">MODULE 01 // 科学自学体系</div>
              <div class="ttl">从CSAPP到集群KV OS</div>
              <div class="desc">严格按“系统底盘→Mutlu内存圣经→GPU算子→分布式KV/I/O”防劝退顺序编排，配套每周15小时防挂科作息。</div>
            </div>
            <div class="cover-pillar amber">
              <div class="num">MODULE 02 // L1→L4 实战项目</div>
              <div class="ttl">从零GPU到3FS级引擎</div>
              <div class="desc">从笔记本Ramulator2/CXL仿真起步，逐级跃升至Triton融合算子、vLLM+LMCache压测与io_uring零拷贝引擎。</div>
            </div>
            <div class="cover-pillar teal">
              <div class="num">MODULE 03 // 十年职业蓝图</div>
              <div class="ttl">美欧韩中名校 × 0.15供需红利</div>
              <div class="desc">锚定UIUC/Berkeley/ETH/KAIST/清华MADSys，直通NVIDIA/Astera/澜起/DeepSeek/SK海力士高溢价核心岗。</div>
            </div>
          </div>
        </div>

        <div class="cover-bottom">
          <div class="cover-stats">
            <div class="cover-stat"><div class="v">30个月</div><div class="l">大二→大四攻坚周期</div></div>
            <div class="cover-stat"><div class="v">0.15</div><div class="l">国内AI Infra供需比</div></div>
            <div class="cover-stat"><div class="v">74%</div><div class="l">中国一线PPP vs 硅谷</div></div>
            <div class="cover-stat"><div class="v">$54B+</div><div class="l">2035仅KV软件栈TAM</div></div>
          </div>
          <div class="cover-sign">
            <div><strong style="color:#FFFFFF;">双轨对比：</strong>详见 P.10 路径一 vs 路径二 全景对照</div>
            <div>定制基线：2026年11月 · 实证、硬核、可执行</div>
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
          <span class="kicker">DIAGNOSTIC &amp; MASTER TIMELINE // WHY AI MEMORY SYSTEMS IS AN ASYMMETRIC BET</span>
          <h1>起步诊断：为什么南科大AIM大二小白切入“AI内存系统”最容易高薪突围？</h1>
        </div>
        <div class="tag">全局总控路线</div>
      </div>

      <div class="thesis-box amber">
        <strong>给大二小白的定心丸：</strong>2026年大模型竞争的真正卡点早已不是FLOPS算力峰值，而是<strong>内存墙（Memory Wall）</strong>——LLM Decode阶段超过<strong>70%时间受限于显存带宽</strong>，冯诺依曼架构<strong>90%以上能耗</strong>耗费在数据搬运。纯CS应用学生只懂调API，不懂DRAM Bank、CXL一致性与Linux异步I/O；传统微电子学生不熟悉PyTorch/vLLM分布式集群。南科大AIM天然兼具<strong>“硬件总线直觉 + 系统控制思维 + 英文科研底盘”</strong>，正好卡在0.15极低供需比的黄金十字路口！
      </div>

      <div class="grid-4" style="margin:1.6mm 0 1.8mm 0;">
        <div class="kpi-box amber">
          <div class="kpi-val">$145B / $72B</div>
          <div class="kpi-lbl">2035 HBM / CXL 蓝海</div>
          <div class="kpi-sub">HBM4定制底片($31.5/GB)与CXL 3.1/3.2池化(37% CAGR)双轮爆发。</div>
        </div>
        <div class="kpi-box">
          <div class="kpi-val">0.15</div>
          <div class="kpi-lbl">国内Infra人才供需比</div>
          <div class="kpi-sub">1个合格KV/系统工程师对应6–7个高薪坑位，越老越吃香。</div>
        </div>
        <div class="kpi-box teal">
          <div class="kpi-val">74% PPP</div>
          <div class="kpi-lbl">深圳/上海真实购买力</div>
          <div class="kpi-sub">DeepSeek/字节/澜起骨干税后实际购买力已达硅谷74%。</div>
        </div>
        <div class="kpi-box navy">
          <div class="kpi-val">10% OP池</div>
          <div class="kpi-lbl">韩系HBM无上限分红</div>
          <div class="kpi-sub">SK海力士锁定10%营业利润分红，HBM研发总包远超同资历纯软2×+。</div>
        </div>
      </div>

      <div class="chart-wrap">
        {ch.svg_gantt_path_1()}
      </div>

      <h2 class="blue">本成长规划全书导航（10页精要结构）</h2>
      <div class="card" style="padding:1.3mm 3.4mm;">
        <div class="toc-item">
          <div class="toc-num">P.03</div>
          <div><div class="toc-title">南科大AIM专属校内杠杆：AIM+CSE+EEE铁三角选课、大二进组与每周15小时作息表</div></div>
          <div class="toc-pg">校内破局</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">P.04–05</div>
          <div><div class="toc-title">科学系统自学资源库：L0→L3 四层技能树、Mutlu神课/圣经书籍、10篇顶会论文与分级靶场</div></div>
          <div class="toc-pg">自学圣经</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">P.06–07</div>
          <div><div class="toc-title">值得认真钻研的四大阶梯项目（L1→L4）：从零GPU Ramulator2仿真到Triton算子、LMCache与3FS引擎</div></div>
          <div class="toc-pg">核心项目</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">P.08–09</div>
          <div><div class="toc-title">2026–2035未来生涯规划：美欧韩中12大实验室矩阵、英文套磁模板、十年薪酬PPP与避坑清单</div></div>
          <div class="toc-pg">生涯蓝图</div>
        </div>
        <div class="toc-item" style="border-bottom:none;">
          <div class="toc-num">P.10</div>
          <div><div class="toc-title">双轨全景对比：路径一（AI内存系统）vs 路径二（存算一体与认知记忆）相同底座与分流协议</div></div>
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
          <span class="kicker">SUSTECH AIM LOCALIZED PLAYBOOK // AIM + CSE + EEE TRIANGLE &amp; WEEKLY RHYTHM</span>
          <h1>南科大AIM专属校内杠杆：跨系铁三角课表、提前18个月进组与15小时/周作息</h1>
        </div>
        <div class="tag">校内杠杆与作息</div>
      </div>

      <h2 class="blue">1. 锻造“AIM + CSE + EEE/SME”铁三角跨系选课矩阵（保 GPA ≥ 3.75/4.0）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:14%;">学期阶段</th>
            <th style="width:30%;">AIM 本院核心（保留系统与控制底盘）</th>
            <th style="width:32%;">CSE / EEE / SME 必抢跨系硬课</th>
            <th style="width:24%;">本学期硬核实战目标</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>大二下<br/>(2027春)</strong></td>
            <td>自动控制原理、信号与系统、电路与嵌入式基础</td>
            <td><strong>CSE</strong> 数据结构与算法、数字逻辑；选修/旁听 C++系统编程</td>
            <td>啃下 CSAPP + 跑通 <strong>L1 Ramulator2/CXL仿真</strong>，进组拿课题</td>
          </tr>
          <tr>
            <td><strong>大三上<br/>(2027秋)</strong></td>
            <td>现代控制理论、最优化方法、实时嵌入式系统</td>
            <td><strong>CSE</strong> 计算机组成原理、操作系统；<strong>EEE</strong> 数字集成电路设计</td>
            <td>打通 OS 虚存/页表 + 攻克 <strong>L2 Triton KV算子与ncu剖析</strong></td>
          </tr>
          <tr>
            <td><strong>大三下<br/>(2028春)</strong></td>
            <td>机器视觉/智能系统综合实验、科研训练</td>
            <td><strong>CSE</strong> 计算机体系结构、分布式系统、计算机网络 (RDMA基础)</td>
            <td>完成 <strong>L3 vLLM+LMCache压测 &amp; PR</strong> + 启动海外/深圳套磁</td>
          </tr>
          <tr>
            <td><strong>大四上下<br/>(2028–29)</strong></td>
            <td>本科毕业设计（直接做L4 io_uring存储或Mooncake原型）</td>
            <td><strong>SME</strong> VLSI系统 / 先进封装专题（按硬件/软件偏向选修）</td>
            <td>冲刺 <strong>ISCA/OSDI/FAST/MLSys</strong> 投稿 + 全奖硕博/SP收割</td>
          </tr>
        </tbody>
      </table>

      <h2 class="amber">2. 大二小白“低门槛进组 + 深圳15km走廊卡位”四步攻略</h2>
      <div class="grid-2" style="margin-bottom:1.8mm;">
        <div class="card card-accent-cn">
          <h3>校内进组找谁？怎么避免沦为“打杂”？</h3>
          <p class="small">依托南科大导师制，大二春主动联系 <strong>AIM、CSE、EEE 或深港微电子学院(SME)</strong> 中从事体系结构、存储系统、FPGA加速或大模型推理系统的教授。<strong>绝不空手写信！</strong>先用3–4周在笔记本跑通 <span class="mono">Ramulator 2.0</span> 或 <span class="mono">LMCache</span> 基准测试，带着1页性能对比图去认领独立Benchmark或仿真模块。</p>
        </div>
        <div class="card card-accent-us">
          <h3>收割深圳“15公里半导体与Infra走廊”红利</h3>
          <p class="small">南科大周边15公里内集聚了<strong>华为2012实验室、鹏城实验室、腾讯AI Infra、以及国内CXL/存算芯片头部研发分部</strong>。大二大三坚持把所有实验做成可复现 GitHub Repo，大三暑期或学期中即可申请产线级推理系统或内存验证日常实习。</p>
        </div>
      </div>

      <h2 class="teal">3. 大二小白“每周15小时课外自学与实战”防挂科作息模板</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:15%;">时间区块</th>
            <th style="width:13%;">每周耗时</th>
            <th style="width:40%;">固定执行内容（拒绝碎片化刷视频与“只看不写”）</th>
            <th style="width:32%;">周五/周日微交付验收标准</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>周二 / 周四晚</strong></td>
            <td class="mono"><strong>4 小时</strong></td>
            <td><strong>公开课与原理深潜：</strong>看1–2节 CMU 15-213 / ETH Onur Mutlu《Computer Architecture》，手绘Cache/DRAM时序状态图。</td>
            <td>产出1份带时序推导与访存计算笔记（Markdown归档）。</td>
          </tr>
          <tr>
            <td><strong>周三晚</strong></td>
            <td class="mono"><strong>2 小时</strong></td>
            <td><strong>论文精读 / 源码拆解：</strong>精读1篇顶会名篇（如PagedAttention/Mooncake）或逐行阅读vLLM <span class="mono">BlockManager</span>。</td>
            <td>画出模块数据流框图 + 记录3个关键性能调优参数。</td>
          </tr>
          <tr>
            <td><strong>周六全天</strong></td>
            <td class="mono"><strong>6 小时</strong></td>
            <td><strong>无干扰代码深潜（核心战力）：</strong>集中写 C++20/Triton/io_uring 代码、跑 Ramulator2 仿真或 <span class="mono">ncu</span> Roofline 性能剖析。</td>
            <td>至少1次可运行的 Git Commit + 一张定量吞吐/延迟对比图。</td>
          </tr>
          <tr>
            <td><strong>周日下午</strong></td>
            <td class="mono"><strong>3 小时</strong></td>
            <td><strong>周五/周日微交付复盘：</strong>把本周踩坑的Segfault/OOM/Bank冲突原因整理进技术Blog，规划下周单点突破。</td>
            <td>坚持30个月 = <strong>120+硬核工程切片</strong>，彻底屏蔽FOMO焦虑。</td>
          </tr>
        </tbody>
      </table>

      <div class="thesis-box" style="margin-top:1.3mm;">
        <strong>红线铁律：</strong>大二 GPA 是海外全奖 PhD（UIUC/ETH/KAIST）与清北保研的入场券！若期中/期末周数理课程压力大，果断暂停课外项目2周保 <strong>GPA ≥ 3.75/4.0</strong>，再用寒暑假集中攻坚项目。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 4: SELF-STUDY RESOURCES PART 1 ====================
    h, f = chrome("PART 03", "科学自学资源库（上）：L0–L1 课程、圣经书籍与技能树", 4)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">SELF-STUDY SYLLABUS PART I // SYSTEM FOUNDATIONS, MUTLU MEMORY COURSE &amp; TEXTBOOKS</span>
          <h1>科学自学资源库（上）：四层技能树、全球顶尖公开课与圣经书籍清单</h1>
        </div>
        <div class="tag">公开课与书籍</div>
      </div>

      <p>AI内存系统是极少数<strong>完全可以通过顶级公开课 + 开源仿真器实现跨校弯道超车</strong>的赛道。请严格遵循自底向上的四层技能树，切忌跳过 C++、OS 虚存与体系结构直接盲目调包大模型框架。</p>

      <div class="chart-wrap">
        {ch.svg_skill_tree_path_1()}
      </div>

      <h2 class="blue">1. 全球顶级视频公开课（YouTube / B站 / 开源讲义）分级路线</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:14%;">学习阶段</th>
            <th style="width:33%;">精选神课与平台（零水分筛选）</th>
            <th style="width:29%;">核心解决的认知盲区</th>
            <th style="width:24%;">配套Lab与打卡标准</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>L0 系统筑基</strong><br/><span class="small">4–6周</span></td>
            <td>• <strong>CMU 15-213 (CSAPP)</strong> / B站九曲阑干<br/>• <strong>南京大学 蒋炎岩《操作系统》</strong> (B站)<br/>• <strong>MIT Missing Semester</strong></td>
            <td>吃透虚拟内存页表、CPU Cache行对齐、TLB、并发锁与Linux系统调用底层开销</td>
            <td>手写通关 CSAPP <strong>CacheLab、MallocLab</strong> 与 OS 并发实验，告别黑盒编程</td>
          </tr>
          <tr>
            <td><strong>L1 内存圣经</strong><br/><span class="small">6–8周</span></td>
            <td>• <strong>ETH Zürich — Onur Mutlu《Computer Architecture》</strong> (YouTube全套)<br/>• <strong>Onur Mutlu《Processing-in-Memory》</strong></td>
            <td><strong>全球内存系统第一神课！</strong>深入DRAM Bank/Subarray物理结构、刷新、HBM、RowHammer、CXL与PIM</td>
            <td>精读DRAM控制器调度策略，在笔记本安装并跑通 <strong>Ramulator 2.0</strong></td>
          </tr>
          <tr>
            <td><strong>L2 并行算子</strong><br/><span class="small">6–8周</span></td>
            <td>• <strong>Stanford CS149</strong> (Parallel Computing)<br/>• <strong>GPU Mode</strong> (YouTube/B站社区)<br/>• <strong>CMU 10-414</strong> (陈天奇 DL Systems)</td>
            <td>掌握Roofline性能模型、GPU Shared Memory Bank Conflict、Warp调度、算子融合与显存管理</td>
            <td>1周通关 <strong>GPU-Puzzles</strong>，用 Triton 手写 FlashAttention 与 Tiling GEMM</td>
          </tr>
          <tr>
            <td><strong>L3 推理Infra</strong><br/><span class="small">持续精进</span></td>
            <td>• <strong>Stanford CS336</strong> (LM from Scratch)<br/>• <strong>Harvard CS249r / mlsysbook.ai</strong><br/>• <strong>MIT 6.5930</strong> (AI硬件架构)</td>
            <td>打通大模型训练/推理全栈显存估算（激活值/优化器/KV Cache）、3D并行通信与硬件PPA权衡</td>
            <td>独立测算70B/DeepSeek模型的KV显存爆炸点并完成vLLM吞吐剖析</td>
          </tr>
        </tbody>
      </table>

      <h2 class="amber">2. 案头常备四大权威圣经书籍（英文原版与南科大双语环境无缝衔接）</h2>
      <div class="grid-2">
        <div class="card card-accent-us">
          <h3>体系结构与硬件底层双璧</h3>
          <ul class="clean small">
            <li><strong>《Memory Systems: Cache, DRAM, Disk》</strong>（Bruce Jacob等）：内存系统底层终极百科全书，讲透Cache、DRAM时序协议与控制器微架构。</li>
            <li><strong>《Computer Architecture: A Quantitative Approach (第6版)》</strong>（Hennessy &amp; Patterson）：必精读第2章 Memory Hierarchy 与第7章领域专用架构。</li>
          </ul>
        </div>
        <div class="card card-accent-cn">
          <h3>GPU并行与Linux性能剖析双璧</h3>
          <ul class="clean small">
            <li><strong>《Programming Massively Parallel Processors (PMPP, 第4版)》</strong>（Kirk &amp; Hwu）：GPU并行编程与全局/共享内存合并访存圣经。</li>
            <li><strong>《Systems Performance (第2版)》</strong>（Brendan Gregg）&amp; <strong>《OSTEP》</strong>：建立Linux页面缓存、NVMe I/O栈与火焰图性能剖析硬功。</li>
          </ul>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 5: SELF-STUDY RESOURCES PART 2 ====================
    h, f = chrome("PART 03", "科学自学资源库（下）：GitHub靶场、10篇神作与算力阶梯", 5)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">SELF-STUDY SYLLABUS PART II // GITHUB REPOS, 10 MILESTONE PAPERS &amp; HARDWARE TIERS</span>
          <h1>科学自学资源库（下）：GitHub分级靶场、10篇里程碑论文与算力投入阶梯</h1>
        </div>
        <div class="tag">开源靶场与论文</div>
      </div>

      <h2 class="blue">1. 精选高ROI GitHub开源仓库实操指南（从零GPU笔记本到集群全覆盖）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:23%;">GitHub 仓库 / 工具链</th>
            <th style="width:14%;">算力门槛</th>
            <th style="width:33%;">源码精读与实操核心任务</th>
            <th style="width:30%;">简历级可交付产出 (Artifact)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="mono">CMU-SAFARI/ramulator2</span><br/><span class="mono">CXLMemSim</span></td>
            <td><strong>零GPU</strong><br/><span class="small">纯CPU笔记本</span></td>
            <td>读懂DRAM Bank状态机与YAML配置；在CXLMemSim中注入170–300ns CXL延迟惩罚观察性能退化</td>
            <td>HBM3E vs DDR5 vs CXL 3.1 混合内存KV淘汰策略对比仿真报告与开源分支</td>
          </tr>
          <tr>
            <td><span class="mono">srush/GPU-Puzzles</span><br/><span class="mono">triton-lang/triton</span></td>
            <td><strong>单卡/Colab</strong><br/><span class="small">免费算力即可</span></td>
            <td>完成全部GPU线程网格谜题；用Triton重写在线Softmax与分块Attention，用<strong>Nsight Compute</strong>测Roofline</td>
            <td>附带Nsight带宽利用率截图的自定义FP8/INT4反量化融合算子仓库</td>
          </tr>
          <tr>
            <td><span class="mono">vllm-project/vllm</span><br/><span class="mono">sgl-project/sglang</span></td>
            <td><strong>单卡 4090</strong><br/><span class="small">校内/租卡</span></td>
            <td>逐行拆解 <span class="mono">BlockManager</span> (PagedAttention) 与 <span class="mono">RadixCache</span> 前缀树源码，观测高并发碎片与抢占</td>
            <td>向vLLM/SGLang社区提交1个实质性Bug Fix、文档改进或Profiler工具PR</td>
          </tr>
          <tr>
            <td><span class="mono">LMCache/LMCache</span><br/><span class="mono">kvcache-ai/Mooncake</span><br/><span class="mono">ai-dynamo/dynamo</span></td>
            <td><strong>双卡/模拟</strong><br/><span class="small">多级缓存环境</span></td>
            <td>本地搭建vLLM+LMCache分级卸载（GPU→CPU RAM→NVMe）；阅读Mooncake Transfer Engine与NIXL接口</td>
            <td>长对话/代码库场景下不同KV卸载层的TTFT与P99延迟压测Benchmark曲线</td>
          </tr>
          <tr>
            <td><span class="mono">deepseek-ai/3FS</span><br/><span class="mono">axboe/liburing</span></td>
            <td><strong>Linux环境</strong><br/><span class="small">NVMe SSD</span></td>
            <td>学习 <span class="mono">io_uring</span> 异步环形缓冲区编程模型，对比传统POSIX read/FUSE与USRBIO用户态旁路IOPS上限</td>
            <td>基于C++20/io_uring的高并发KV块异步读写微基准测试工具</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-top:1.4mm; margin-bottom:1.6mm;">
        <div class="card card-accent-kr">
          <h3>2. 必追踪顶会与10篇必读里程碑论文</h3>
          <ul class="clean small">
            <li><strong>顶会雷达：</strong>体系结构(ISCA/MICRO/HPCA/ASPLOS)；系统存储(OSDI/SOSP/FAST/NSDI)；ML系统(MLSys/SC)；电路(ISSCC)。</li>
            <li><strong>综述与硬件基石：</strong><em>AI and Memory Wall</em> (Gholami, IEEE Micro)、<em>A Modern Primer on Processing-in-Memory</em> (Mutlu)、<em>Pond: CXL Memory Pooling</em> (ASPLOS'23)。</li>
            <li><strong>推理内存与存储神作：</strong><em>FlashAttention 1/2/3</em>、<em>PagedAttention (vLLM, SOSP'23)</em>、<em>SGLang RadixAttention</em>、<em>Mooncake (FAST'25 Best Paper)</em>、<em>DeepSeek-V3 (MLA) &amp; 3FS Report</em>、<em>LMCache</em>。</li>
          </ul>
        </div>
        <div class="card card-accent-cn">
          <h3>3. 小白算力投入“零浪费”四级阶梯</h3>
          <ul class="clean small">
            <li><strong>第1级（¥0 · 轻薄笔记本）：</strong>Ubuntu/WSL2 + CSAPP + Ramulator 2.0 + CXLMemSim + io_uring，大二下全部核心筑基零成本启动！</li>
            <li><strong>第2级（¥0 · Google Colab / Kaggle）：</strong>免费T4算力足够通关 GPU-Puzzles 与入门级 Triton Kernel 编写与验证。</li>
            <li><strong>第3级（¥50–200/月 · 校内/按需4090）：</strong>用实验室节点或按小时租卡跑 <span class="mono">ncu</span> Roofline 剖析与 vLLM+LMCache 多级卸载压测。</li>
            <li><strong>第4级（¥0 · 实验室/大厂实习集群）：</strong>大三凭借前两级Repo进校内组或深圳大厂实习，免费实操 RDMA 网卡与多机 NVMe 集群！</li>
          </ul>
        </div>
      </div>

      <div class="card-dark" style="padding:2.3mm 3.5mm;">
        <div style="font-size:8.4pt; font-weight:700; color:#F59E0B; margin-bottom:0.8mm;">★ 小白必避的四大低ROI陷阱（防劝退指南）</div>
        <p class="small" style="margin:0;">① <strong>只做LangChain/RAG拼装：</strong>半年即被底座模型淘汰，必须钻入 LMCache/Mooncake 源码；② <strong>无流片渠道硬啃模拟晶体管：</strong>本科优先选数字系统/周期仿真/软件定义内存栈；③ <strong>只读论文不做Profiling：</strong>每篇论文必用 <span class="mono">ncu/perf/Ramulator2</span> 跑对照；④ <strong>跳过C++20与OS底盘：</strong>遇到死锁或OOM立刻露馅。</p>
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
          <span class="kicker">PROGRESSIVE HANDS-ON PROJECTS (PART I) // LEVEL 1 (ZERO GPU) &amp; LEVEL 2 (SINGLE GPU)</span>
          <h1>值得认真钻研的阶梯项目（上）：L1 HBM4/CXL仿真器 &amp; L2 Triton KV融合算子</h1>
        </div>
        <div class="tag">L1–L2 项目蓝图</div>
      </div>

      <p>大厂AI Infra面试与UIUC/Berkeley/ETH导师选人只看两样东西：<strong>你定位过什么内存/I/O瓶颈，以及你的优化带来了多少定量加速</strong>。前两个项目硬件门槛极低，专为大二到大三上打造第一批核武器。</p>

      <div class="proj-card" style="border-left:4px solid #0F766E;">
        <div class="proj-head">
          <div class="proj-title">项目 L1（易·零GPU起步）：HBM4 与 CXL 3.1 分层 KV 访存延迟仿真器</div>
          <div class="proj-meta"><span class="badge b-kr">大二下 · 4–6周</span><span class="badge b-slate">纯CPU笔记本 ¥0</span></div>
        </div>
        <div class="grid-2">
          <div>
            <p class="small"><strong>为什么值得钻研？</strong>不需要任何昂贵显卡！这是叩开 ETH SAFARI、UIUC、KAIST 及美光/澜起体系结构面试的敲门砖。通过周期精确仿真，你会对 HBM Bank 冲突、Row Buffer 命中率及 CXL 170–300ns 池化延迟建立刻骨铭心的硬件体感。</p>
            <p class="small"><strong>核心技术栈：</strong><span class="mono">CMU-SAFARI/ramulator2 + CXLMemSim + Python matplotlib</span>。</p>
          </div>
          <div>
            <p class="small"><strong>分步攻坚路线：</strong><br/>
            ① Week 1：在 Ubuntu/WSL2 编译跑通 Ramulator 2.0，理解 YAML 配置文件与 DRAM 状态机；<br/>
            ② Week 2–3：提取开源大模型 Decode 阶段访存 Trace（或编写合成注意力访存流），分别在 DDR5、HBM3E 与模拟 HBM4（2048-bit）配置下跑出延迟与功耗对比；<br/>
            ③ Week 4–5：接入 CXLMemSim 模拟“热KV驻留HBM、温KV放置CXL池”的分层策略，扫描 170ns vs 300ns 延迟下的吞吐拐点；<br/>
            ④ Week 6：撰写中英文技术分析报告并开源配置脚本与复现指南。</p>
          </div>
        </div>
        <div style="background:#F0FDFA; border:1px solid #99F6E4; border-radius:3px; padding:1.3mm 2.3mm; margin-top:1mm;" class="small">
          <strong>硬性验收标准 &amp; 简历包装：</strong>输出不少于4组参数扫描定量曲线（吞吐 vs CXL延迟/热冷KV比例）。<strong>简历话术：</strong>“基于 Ramulator 2.0 与 CXLMemSim 构建大模型 Decode 访存分层仿真基准，定量标定 170–300ns CXL 池化延迟下的 P99 尾延迟拐点与最优 KV 预取窗口。”
        </div>
      </div>

      <div class="proj-card" style="border-left:4px solid #1D4ED8; margin-bottom:1.4mm;">
        <div class="proj-head">
          <div class="proj-title">项目 L2（中·进阶实战）：Roofline 驱动的 Triton FP8/INT4 Paged KV 融合算子</div>
          <div class="proj-meta"><span class="badge b-us">大三上 · 6–8周</span><span class="badge b-slate">Colab / 单卡GPU</span></div>
        </div>
        <div class="grid-2">
          <div>
            <p class="small"><strong>为什么值得钻研？</strong>大模型推理 Decode 阶段的算存比极低，直接撞上 HBM 带宽墙。学会用 Triton 写融合反量化 Kernel 并用 <span class="mono">Nsight Compute (ncu)</span> 看懂 Roofline 图，你就跨过了 90% 只会写 PyTorch 的算法工程师门槛。</p>
            <p class="small"><strong>核心技术栈：</strong><span class="mono">PyTorch + Triton + CUDA Nsight Compute (ncu)</span>。</p>
          </div>
          <div>
            <p class="small"><strong>分步攻坚路线：</strong><br/>
            ① Week 1：1周集中通关 <span class="mono">srush/GPU-Puzzles</span>，彻底吃透 Block/Thread 网格与 Shared Memory 访存合并；<br/>
            ② Week 2–3：用 Triton 手写 Online Softmax 与分块 FlashDecoding 原型，对齐 PyTorch 数值精度；<br/>
            ③ Week 4–5：加入按页存储（Paged KV）索引与 <strong>INT4/FP8 分组反量化融合</strong>，避免将反量化后的 FP16 KV 写回全局显存；<br/>
            ④ Week 6–8：使用 <span class="mono">ncu</span> 采集 DRAM Throughput (%) 与 L2 Cache Hit Rate，迭代 Tiling 尺寸消除 Bank Conflict。</p>
          </div>
        </div>
        <div style="background:#EFF6FF; border:1px solid #BFDBFE; border-radius:3px; padding:1.3mm 2.3mm; margin-top:1mm;" class="small">
          <strong>硬性验收标准 &amp; 简历包装：</strong>实测单卡有效显存带宽利用率提升至硬件理论峰值的 <strong>80%+</strong>，相对原生 PyTorch 实现 <strong>1.8–2.5×</strong> Decode 加速比。<strong>简历话术：</strong>“基于 Triton 设计融合 INT4 反量化的 Paged KV Attention 算子，经 Nsight Compute Roofline 调优将 HBM 带宽利用率推至 82%，推理延迟降低 2.1×。”
        </div>
      </div>

      <div class="thesis-box" style="margin-top:0.8mm;">
        <strong>大三上里程碑检查点：</strong>手握 <strong>L1（体系结构仿真）+ L2（GPU访存算子）</strong> 一软一硬两个 GitHub 仓库，你在套磁 UIUC/ETH/KAIST 导师或面试芯片/Infra日常实习时已具备绝对稀缺性！
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 7: PROJECTS L3 & L4 + RAMP CHART ====================
    h, f = chrome("PART 04", "从易到难四大钻研项目（下）：L3 硬核 & L4 旗舰", 7)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">PROGRESSIVE HANDS-ON PROJECTS (PART II) // LEVEL 3 (INFERENCE STACK) &amp; LEVEL 4 (CAPSTONE)</span>
          <h1>值得认真钻研的阶梯项目（下）：L3 vLLM+LMCache压测 &amp; L4 3FS/Mooncake引擎</h1>
        </div>
        <div class="tag">L3–L4 旗舰蓝图</div>
      </div>

      <div class="chart-wrap">
        {ch.svg_project_ladder("path_1")}
      </div>

      <div class="proj-card" style="border-left:4px solid #D95D24;">
        <div class="proj-head">
          <div class="proj-title">项目 L3（难·高薪Infra杀手锏）：vLLM + LMCache 多级 KV 卸载压测与社区 PR</div>
          <div class="proj-meta"><span class="badge b-cn">大三下 · 8–10周</span><span class="badge b-slate">单卡4090 / 实验室</span></div>
        </div>
        <div class="grid-2">
          <div>
            <p class="small"><strong>工业价值：</strong>UC Berkeley SkyLab 与工业界最抢手的正是能解决长上下文 Agent/RAG 显存爆炸的工程师。深入 vLLM 与 LMCache 源码排查序列化与传输开销，直接对标字节/DeepSeek/阿里云推理引擎核心一面。</p>
            <p class="small"><strong>技术栈：</strong><span class="mono">vLLM + LMCache + Redis / 本地NVMe + PySpy火焰图</span>。</p>
          </div>
          <div>
            <p class="small"><strong>核心步骤：</strong>① 构建多轮代码助手/LoCoMo长对话压测集；② 对比“无缓存 vs 纯GPU Prefix Cache vs LMCache卸载至CPU DRAM/NVMe”下的 TTFT 与吞吐曲线；③ 用火焰图定位张量序列化与锁竞争热点；④ 向 <span class="mono">vllm</span> 或 <span class="mono">LMCache</span> 提交至少1个性能优化/Bug Fix/Benchmark PR。</p>
          </div>
        </div>
        <div style="background:#FFF7ED; border:1px solid #FED7AA; border-radius:3px; padding:1.2mm 2.2mm; margin-top:0.8mm;" class="small">
          <strong>验收标准：</strong>输出完整长上下文 TTFT 压测报告（展示多轮复用场景 TTFT 降低 <strong>3–8×</strong> 的实测曲线），并收获至少 1 个开源社区 PR Merge 记录（Berkeley SkyLab 套磁直接加分项）。
        </div>
      </div>

      <div class="proj-card" style="border-left:4px solid #0B132B; margin-bottom:1.1mm;">
        <div class="proj-head">
          <div class="proj-title">项目 L4（旗舰·毕设/顶会级 · 二选一）：io_uring 仿 3FS 引擎 OR Mooncake 解耦原型</div>
          <div class="proj-meta"><span class="badge b-navy">大三暑–大四 · 12–16周</span><span class="badge b-slate">Linux NVMe / 多机集群</span></div>
        </div>
        <div class="grid-2">
          <div class="card" style="padding:1.7mm 2.3mm; background:#F8FAFC;">
            <h3 style="color:#0F766E;">方向 L4-A（单机可做）：C++20 io_uring 零拷贝 KV 持久化引擎</h3>
            <p class="small"><strong>对标：</strong>DeepSeek 3FS (USRBIO 用户态环形 I/O)。<br/>
            <strong>实战内容：</strong>用 <span class="mono">C++20 + liburing (SQPOLL模式) + O_DIRECT</span> 实现固定块大小（64KB/1MB）KV Block 异步批量落盘与预取引擎，彻底绕开内核页缓存拷贝。对比传统 POSIX 多线程 <span class="mono">read/write</span> 在队列深度64下的 IOPS 与系统调用 CPU 占用率，展现 <strong>10×级系统调用开销降幅</strong>。</p>
          </div>
          <div class="card" style="padding:1.7mm 2.3mm; background:#F8FAFC;">
            <h3 style="color:#1D4ED8;">方向 L4-B（集群/实习可做）：Mooncake Prefill/Decode 解耦原型</h3>
            <p class="small"><strong>对标：</strong>清华 MADSys / 月之暗面 Mooncake + NVIDIA NIXL。<br/>
            <strong>实战内容：</strong>依托实验室双卡/多机或软模拟 RDMA，部署基于内容哈希的全局 KV Store，实现 Prefill 与 Decode 节点解耦及跨机 KV 传输调度，在异构负载下验证 SLA（TTFT/TPOT）达标率与集群吞吐提升。</p>
          </div>
        </div>
      </div>

      <div class="thesis-box amber" style="margin-top:0.8mm;">
        <strong>一箭三雕策略：</strong>L4项目既可直接作为<strong>南科大本科毕业设计</strong>，也可整理为 <strong>ISCA / FAST / MLSys / OSDI</strong> 论文投稿，更是斩获 Top15 全奖 PhD 与一线大模型 Infra SP Offer 的终极王牌！
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 8: CAREER PLANNING PART 1 - GRADUATE SCHOOL ====================
    h, f = chrome("PART 05", "未来生涯发展规划（上）：全球12大内存实验室与套磁", 8)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CAREER &amp; GRADUATE STRATEGY PART I // GLOBAL TOP 12 MEMORY LABS &amp; COLD EMAIL</span>
          <h1>未来生涯发展规划（上）：2028–2031 全球名校深造矩阵与“3秒Hook”套磁实战</h1>
        </div>
        <div class="tag">名校深造与套磁</div>
      </div>

      <p>体系结构与系统方向对本科生极其友好：纯大模型应用申博已内卷至数百比一，而具备<strong>C++20系统功底、Ramulator2仿真、或vLLM/LMCache开源PR</strong>的南科大本科生在全球招生池中极其稀缺。</p>

      <table class="compact">
        <thead>
          <tr>
            <th style="width:18%;">区域与靶向院校</th>
            <th style="width:24%;">王牌课题组与核心PI</th>
            <th style="width:25%;">独门科研方向与奖学金/成本</th>
            <th style="width:33%;">南科大AIM学子精准切入点</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="badge b-us">US</span> <strong>UIUC / Gatech<br/>UT Austin / UCSD</strong></td>
            <td>UIUC (<strong>Saugata Ghose / Nam Sung Kim</strong>); GT (Qureshi/Yu); UCSD (Swanson)</td>
            <td>全美DRAM/HBM-PIM、CXL池化与NVMe存储大本营；PhD全奖$38K–$50K/年</td>
            <td><strong>全奖PhD高命中区！</strong>基于 Ramulator 2.0 做 HBM/CXL 扩展报告极其契合 Ghose/Kim 口味。</td>
          </tr>
          <tr>
            <td><span class="badge b-us">US</span> <strong>UC Berkeley /<br/>Stanford / MIT / CMU</strong></td>
            <td>Berkeley <strong>SkyLab / SLICE</strong>; Stanford (Kozyrakis); CMU <strong>PDL</strong>; MIT (Sze/Han)</td>
            <td>vLLM/LMCache发源地、Warehouse CXL、Dataflow加速器；PhD全奖，MS自费$60K–$90K/年</td>
            <td>向 <strong>vLLM / LMCache</strong> 提高质量PR敲开SkyLab大门；用量化Kernel作品集套磁MIT/CMU。</td>
          </tr>
          <tr>
            <td><span class="badge b-eu">EU</span> <strong>ETH Zürich<br/>苏黎世联邦理工</strong></td>
            <td><strong>SAFARI</strong> (Onur Mutlu)<br/><strong>SPCL</strong> (Torsten Hoefler)</td>
            <td>全球DRAM/HBM/PIM第一高地(Ramulator创始人)+超算RDMA；MSc仅~1,500 CHF/年</td>
            <td><strong>性价比之王！</strong>GPA≥3.75 + 极其扎实的CSAPP/Mutlu课程复现 + Ramulator2扩展分支。</td>
          </tr>
          <tr>
            <td><span class="badge b-kr">KR</span> <strong>KAIST / SNU<br/>POSTECH / SKKU</strong></td>
            <td>KAIST <strong>CAMELab</strong> (M. Jung) &amp; <strong>TERA Lab</strong> (J. Kim); SNU (J. Kim / J.W. Lee)</td>
            <td>CXL/SSD顶会收割机 + SK海力士/三星HBM4联合实验室；全英+免学费+EPSS企业全奖</td>
            <td>零家庭负担直通韩国存储超级周期红利（含10% OP分红链条），时差1小时，回复率极高。</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">CN</span> <strong>清华 / 上交 /<br/>华科 / 南科大</strong></td>
            <td>清华 <strong>MADSys</strong> (Mooncake发源地); 上交 <strong>IPADS</strong> (陈海波); 华科 <strong>WNLO</strong>; 南科大协同</td>
            <td>定义全球KV分离架构与OSDI/SOSP顶会；全公费/联培，毕业直通DeepSeek/华为/澜起</td>
            <td>专业前10%保研或大三进DeepSeek/华为实习；大四即可实操百万级国产超节点集群。</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-top:1.3mm; margin-bottom:1.5mm;">
        <div class="card card-accent-cn">
          <h3>套磁“3秒Hook法则”（大三上11月–次年1月黄金窗）</h3>
          <ul class="clean small">
            <li><strong>绝不群发空洞简历：</strong>导师每天看50封信，只关心你读懂了他哪篇最新论文、跑通了组里什么开源代码。</li>
            <li><strong>附件只放两样硬货：</strong>① 1页英文学术CV（突出GitHub链接与性能数据）；② 针对该组工具的<strong>1页技术Mini-Note</strong>（如用Ramulator 2复现贵组论文并测得X%延迟变化）。</li>
            <li><strong>底层心法：</strong>提前两周Clone目标组GitHub跑通Baseline再发信，回复率将从5%暴涨至<strong>40%+</strong>！</li>
          </ul>
        </div>
        <div class="card card-accent-navy">
          <h3>可直接套用的英文套磁信模板（高回复率结构）</h3>
          <div style="background:#FFFFFF;border:1px solid #CBD5E1;border-radius:3px;padding:1.8mm 2.3mm;font-family:'Consolas','Noto Sans Mono CJK SC',monospace;font-size:6.6pt;line-height:1.36;color:#0F172A;">
            <strong>Subject:</strong> Summer Research / PhD Inquiry: Extending [Ramulator 2 / LMCache] for KV-Cache Tiering (SUSTech)<br/><br/>
            Dear Prof. [Last Name],<br/>
            I am a junior in Automation (AIM) at SUSTech (English-medium, GPA X.XX/4.0). Inspired by your [ISCA/FAST] paper "[Title]", I reproduced [Mechanism] using [Tool] and observed [1 concrete metric, e.g., 23% tail-latency drop under CXL pooling].<br/><br/>
            My GitHub ([link]) implements [L1/L3 artifact]. I would be honored to contribute to your group as an intern/PhD student. Attached are my CV and a 1-page technical note.<br/>
            Best regards, [Your Name]
          </div>
        </div>
      </div>

      <div class="thesis-box amber" style="margin-top:0.5mm;">
        <strong>美/欧/韩/中四选一决策律：</strong>冲刺全球顶薪R&amp;D选<strong>美国Top15全奖PhD</strong>；追求极致学术ROI选<strong>ETH Zürich</strong>；偏爱HBM/CXL硬件且零经济压力选<strong>KAIST/SNU</strong>；看好国内超节点与74% PPP高性价比生活选<strong>清华MADSys/上交IPADS/南科大直博或直通大厂</strong>。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 9: CAREER PLANNING PART 2 - 10-YEAR ROADMAP & COMP ====================
    h, f = chrome("PART 05", "未来生涯发展规划（下）：2026–2035 十年职业与薪酬PPP", 9)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CAREER STRATEGY PART II // 10-YEAR TRAJECTORY, COMPENSATION PPP &amp; RISK RADAR</span>
          <h1>未来生涯发展规划（下）：2026–2035 十年职业跃迁、中美韩薪酬实证与避坑尽调</h1>
        </div>
        <div class="tag">十年职业与薪酬</div>
      </div>

      <div class="chart-wrap">
        {ch.svg_career_comp_trajectory("path_1")}
      </div>

      <h2 class="blue">1. 2026–2035 十年四阶段职业跃迁与标杆雇主锚点（Levels.fyi / 实证口径）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:15%;">人生阶段</th>
            <th style="width:24%;">典型岗位 / 身份</th>
            <th style="width:32%;">必须建立的不可替代壁垒</th>
            <th style="width:29%;">标杆雇主与实证薪酬锚点 (2026基准)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>2026–2029<br/>本科筑基期</strong></td>
            <td>南科大AIM本科生 / 校内系统组主力 / 大厂Infra实习</td>
            <td>C++20/OS + Ramulator2 + Triton <span class="mono">ncu</span> + vLLM/LMCache PR（具备独立定位带宽瓶颈力）。</td>
            <td><strong>深圳周边：</strong>华为2012、腾讯AI Infra、鹏城、澜起分部、海外暑研。</td>
          </tr>
          <tr>
            <td><strong>2029–2031<br/>硕博/初阶期</strong></td>
            <td>名校硕博 或 推理引擎/内存芯片初级研发 (0–2Y)</td>
            <td>独立负责1个子系统：如CXL MXC验证、Mooncake KV调度或Triton FP8算子集群上线。</td>
            <td><strong>US：</strong>NVIDIA/Astera/Micron ($20.5万±)；<strong>CN：</strong>澜起40–65万/大厂45–80万 RMB；<strong>KR：</strong>SK海力士。</td>
          </tr>
          <tr>
            <td><strong>2031–2033<br/>资深骨干期</strong></td>
            <td>Senior KV Infra / Memory Architect (3–5Y)</td>
            <td>打通“HBM4/CXL物理特性 × RDMA/io_uring零拷贝 × 分布式推理SLA调度”全栈链路。</td>
            <td><strong>US：</strong>$31万–$45万+(含RSU)；<strong>CN：</strong>100–160万 RMB (74% SV PPP)；<strong>KR：</strong>HBM核心含10% OP分红爆发。</td>
          </tr>
          <tr>
            <td><strong>2033–2035<br/>定义者期</strong></td>
            <td>Staff / Principal Memory Architect / 首席Infra科学家</td>
            <td>主导下一代超节点互联、Custom Base Die架构定义或百万Token推理成本降维打击。</td>
            <td><strong>US：</strong>NVIDIA IC6/Astera Principal $52万–$80万；<strong>CN：</strong>DeepSeek/字节骨干至280万 RMB；<strong>KR：</strong>1.1–4.5亿 KRW+。</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-top:1.3mm; margin-bottom:1.4mm;">
        <div class="card card-accent-us">
          <h3>2. 穿透名义美元的三大薪酬真相</h3>
          <ul class="clean small">
            <li><strong>美国靠RSU复利：</strong>NVIDIA/Astera/Micron 50–65%总包为RSU，核心架构师(IC4–IC6)均值显著高于普通码农。</li>
            <li><strong>韩国“硬件暴富、纯软偏低”剪刀差：</strong>韩国纯软偏低($6.2–9万)，但SK海力士10% OP分红无上限，去韩国务必锁死<strong>KAIST/SNU→HBM/CXL硬件链</strong>。</li>
            <li><strong>中国74% PPP与0.15供需比：</strong>扣除加州35–40%重税与高房租后，深圳/上海骨干税后购买力达硅谷74%，且国产超节点练兵机会全球最密。</li>
          </ul>
        </div>
        <div class="card card-accent-kr">
          <h3>3. 穿越十年周期的三大风险对冲护城河</h3>
          <ul class="clean small">
            <li><strong>对冲MLA/稀疏压缩减少单请求KV：</strong>多Agent并发与2M+长视频记忆会迅速填满释放的容量——深耕通用的<strong>跨层数据搬运(NIXL/RDMA)</strong>稳赚不赔。</li>
            <li><strong>对冲先进制程/HBM4地缘封锁：</strong>同时掌握国际开源栈(vLLM/CXL/Ramulator)与国内超节点/存储生态，实现中美韩三极自由切换。</li>
            <li><strong>对冲协议快速迭代：</strong>锚定<strong>第一性原理（局部性、一致性、零拷贝I/O、Roofline）</strong>，PCIe 6/7/CXL 4怎么变都能秒级迁移。</li>
          </ul>
        </div>
      </div>

      <div class="card-dark" style="padding:2.2mm 3.4mm;">
        <div style="font-size:8.3pt; font-weight:700; color:#F59E0B; margin-bottom:0.6mm;">★ 求职/进组“五问反泡沫尽调清单”（一眼识别伪AI Infra岗位）</div>
        <p class="small" style="margin:0;">① 团队核心瓶颈是调Prompt还是压榨 <strong>TTFT/TPOT、RDMA带宽与显存碎片</strong>？ ② 是否自研/深度魔改 <strong>vLLM/SGLang/LMCache/3FS</strong> 或CXL硬件？ ③ 是否有真实 <strong>NcU/Perf/Ramulator</strong> 量化压测文化？ ④ 硬件岗位做的是高毛利接口/Base Die设计还是低端封测？ ⑤ 我进组能否直接触碰<strong>C++/CUDA/Verilog核心链路</strong>？</p>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 10: PATH 1 vs PATH 2 COMPARISON ====================
    h, f = chrome("PART 06", "双轨全景对比：路径一 vs 路径二 相同与不同之处", 10)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">DUAL-TRACK COMPARISON // AI MEMORY SYSTEMS (PATH 1) VS CIM &amp; COGNITIVE MEMORY (PATH 2)</span>
          <h1>双轨全景对比：路径一与路径二的相同底座、核心分岔与大二零后悔切换协议</h1>
        </div>
        <div class="tag">双轨战略对比</div>
      </div>

      <div class="chart-wrap">
        {ch.svg_radar_comparison()}
      </div>

      <h2 class="blue">1. 路径一（AI内存系统）vs 路径二（存算一体与AI记忆架构）核心维度对照表</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:14%;">对比维度</th>
            <th style="width:28%;">两条路径的【相同之处】（共同底座）</th>
            <th style="width:29%;"><span class="badge b-cn">路径一</span> AI内存系统与推理存储栈（不同之处）</th>
            <th style="width:29%;"><span class="badge b-eu">路径二</span> 存算一体与AI记忆架构（不同之处）</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>第一性矛盾<br/>与物理对象</strong></td>
            <td>都在攻克<strong>“存储墙”（70% Decode访存受限、90%数据搬运能耗）</strong>，本质都是让AI记忆更低延迟、低成本流动。</td>
            <td>聚焦<strong>“冯诺依曼体系内的存储层级极致优化”</strong>：HBM4、CXL 3.1池化、GPU显存分页与3FS全闪存储旁路。</td>
            <td>聚焦<strong>“打破冯诺依曼边界 + 认知演化”</strong>：数字SRAM/3D-DRAM存算芯片 + Graphiti双时序图谱 + Titans测试时记忆。</td>
          </tr>
          <tr>
            <td><strong>共享课表与<br/>工具差异</strong></td>
            <td>大二共享 <strong>CSAPP、操作系统、计组、C++20/Python、Ramulator 2.0、vLLM/Mooncake/LMCache、io_uring</strong>。</td>
            <td>偏重<strong>软件系统与算子栈</strong>：CXLMemSim、Triton/CUTLASS、<span class="mono">ncu</span> Roofline剖析、RDMA Verbs与分布式调度。</td>
            <td>双向延伸<strong>硬件电路 &amp; 认知算法</strong>：SystemVerilog/Chisel、Timeloop/NeuroSim、Mem0/Letta/Zep Graphiti/Titans。</td>
          </tr>
          <tr>
            <td><strong>L1→L4 项目<br/>硬通货差异</strong></td>
            <td>均坚持<strong>“零基础起步→开源仓库→定量消融基准”</strong>，拒绝只用LangChain调包的浅层应用开发。</td>
            <td><strong>生产级Infra交付：</strong>CXL KV仿真、Triton 80%+带宽算子、vLLM+LMCache PR、io_uring 仿3FS零拷贝引擎。</td>
            <td><strong>跨层芯片与认知交付：</strong>脉动阵列/Timeloop PPA、3D-DRAM CIM建模、Graphiti防幻觉Agent、Titans TTT复现/FPGA核。</td>
          </tr>
          <tr>
            <td><strong>名校实验室与<br/>产业雇主阵地</strong></td>
            <td>均可直通 <strong>Stanford/MIT/Berkeley/CMU/ETH/KAIST/SNU/清华/南科大</strong>，同享中美韩高薪与70–74% CN PPP。</td>
            <td><strong>名校：</strong>UIUC(Ghose/Kim)、ETH SAFARI、KAIST CAMELab、清华MADSys；<strong>雇主：</strong>Astera Labs、澜起、DeepSeek、字节、SK海力士。</td>
            <td><strong>名校：</strong>Princeton(Verma)、GT(Yu Shimeng)、ETH(Benini)、KAIST TERA；<strong>雇主：</strong>d-Matrix、后摩、亿铸、知存、月之暗面。</td>
          </tr>
          <tr>
            <td><strong>职业周期与<br/>风险收益比</strong></td>
            <td>均避开应用层内卷，拥有10年以上技术复利护城河，且均适合用自动化<strong>PID/卡尔曼滤波思维</strong>管理长周期成长。</td>
            <td><strong>岗位基数极大、变现最快：</strong>纯软件Infra即可进大厂拿顶薪(0.15供需比)，硬件依赖低，抗单一路线洗牌极强。</td>
            <td><strong>跨界壁垒最厚、科研差异化拉满：</strong>同时懂数字CIM与认知记忆的人才全球凤毛麟角，但硬件方向更依赖流片/实验平台。</td>
          </tr>
        </tbody>
      </table>

      <div class="thesis-box amber" style="margin-top:1.3mm;">
        <strong>给南科大AIM大二小白的“70%共享底座 + 大三精准分流”零后悔协议：</strong><br/>
        <strong>① 大二全年（前12个月）两条路径完全共用一套底座！</strong> 老老实实啃完 CSAPP + 南大OS + C++20 + ETH Mutlu 内存课 + 跑通 <span class="mono">Ramulator 2.0</span> 与 <span class="mono">vLLM/LMCache</span> 基础实验，这两条路的前期积木重合度高达 <strong>70%+</strong>。<br/>
        <strong>② 大三上末期按“心流体感”精准分流：</strong>如果你在写 Triton 算子、抠 <span class="mono">io_uring</span> 零拷贝、剖析分布式集群 TTFT 尾延迟时兴奋不已，主攻<strong>路径一（AI内存系统）</strong>；如果你对设计数字存算宏、评估 3D-DRAM PPA 或让 Agent 在测试时动态改写记忆权重（Titans/Graphiti）着迷，果断切入<strong>路径二（存算一体与AI记忆）</strong>！
      </div>
      {f}
    </section>
    """)

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>南科大自动化大二成长规划（路径一）：AI内存系统与推理存储全栈版</title>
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
    compile_html_to_pdf(html, OUT_HTML, OUT_PDF, "path_1", PREVIEW_DIR)
