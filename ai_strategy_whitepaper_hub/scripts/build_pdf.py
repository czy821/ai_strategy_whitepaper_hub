# -*- coding: utf-8 -*-
"""
Build script for the 16-page Multi-Chart Executive PDF Whitepaper:
AI时代大国竞合与个体跃迁：中美韩前沿产业、顶级深造与南科大自动化成长战略白皮书（2026–2035）
"""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

import charts
from styles import CSS

SCRATCH_DIR = Path(__file__).resolve().parent
PREVIEW_DIR = SCRATCH_DIR / "preview_pages"
OUT_HTML = SCRATCH_DIR / "report.html"
OUT_PDF = Path("/home/antigravity/AI前沿产业调研与南科大自动化成长战略白皮书_2026.pdf")


def page_chrome(sec_code: str, sec_name: str, page_num: int, total_pages: int = 16) -> tuple[str, str]:
    header = f"""
    <div class="page-header">
      <div class="ph-left">{sec_code} // {sec_name}</div>
      <div class="ph-right">AI前沿产业调研与南科大自动化成长战略白皮书（2026–2035）</div>
    </div>
    """
    footer = f"""
    <div class="page-footer">
      <div>STRATEGIC INTELLIGENCE EDITION · 2026.11 · US / CHINA / SOUTH KOREA</div>
      <div class="pf-num">P.{page_num:02d} / {total_pages:02d}</div>
    </div>
    """
    return header, footer


def build_html() -> str:
    # Generate all 9 vector SVG charts
    c1 = charts.svg_radar_capabilities()
    c2 = charts.svg_memory_dual()
    c3 = charts.svg_salary_comparison()
    c4 = charts.svg_comp_structure_ppp()
    c5 = charts.svg_skill_tree()
    c6 = charts.svg_uni_heatmap()
    c7 = charts.svg_roadmap_gantt()
    c8 = charts.svg_control_loop()
    c9 = charts.svg_blue_ocean_bubble()

    pages = []

    # ==================== PAGE 1: COVER ====================
    pages.append("""
    <section class="page cover-page">
      <div class="cover-grid-bg"></div>
      <div class="cover-accent-stripe"></div>
      <div class="cover-glow"></div>
      <div class="cover-glow-2"></div>
      <div class="cover-inner">
        <div class="cover-top-meta">
          <div>STRATEGIC RESEARCH WHITEPAPER // VOL. 2026.11</div>
          <div class="cover-pill">FOR SUSTECH AUTOMATION UNDERGRADS</div>
        </div>

        <div class="cover-hero">
          <div class="cover-kicker">FRONTIER AI GEOPOLITICS · TALENT ARBITRAGE · ENGINEERING ROADMAP</div>
          <h1 class="cover-title">
            AI时代大国竞合与<span class="hl">个体跃迁</span><br/>
            中美韩前沿产业、顶级深造<br/>
            与南科大自动化成长战略白皮书
          </h1>
          <p class="cover-subtitle">
            以严谨战略家视角与一线前沿技术洞察，全景穿透“AI内存与底层系统”、“物理AI与世界模型”、“前沿大模型与多智能体”三大高附加值赛道的产业格局、薪酬真相、美韩顶尖学术通道与未来十年产业蓝海。
          </p>

          <div class="cover-pillars">
            <div class="cover-pillar">
              <div class="num">TRACK 01 // CORE: AI MEMORY</div>
              <div class="ttl">AI系统与底层基础设施</div>
              <div class="desc">聚焦HBM4、CXL池化、KV Cache分离式架构与算存墙突破，辅以算力芯片与高速互连生态。</div>
            </div>
            <div class="cover-pillar amber">
              <div class="num">TRACK 02 // EMBODIED FRONTIER</div>
              <div class="ttl">物理AI与世界模型</div>
              <div class="desc">解构Cosmos 3/Genie 3/GR00T软件定义浪潮、中国人形量产供应链与韩国财阀工业协同。</div>
            </div>
            <div class="cover-pillar teal">
              <div class="num">TRACK 03 // AGENTIC PARADIGM</div>
              <div class="ttl">前沿大模型与多智能体</div>
              <div class="desc">对比美国闭源协议霸权、中国开源极致降本引擎与韩国主权AI淘汰赛下的工程机会。</div>
            </div>
          </div>
        </div>

        <div class="cover-bottom">
          <div class="cover-stats">
            <div class="cover-stat"><div class="v">03</div><div class="l">核心竞合国 (中/美/韩)</div></div>
            <div class="cover-stat"><div class="v">09</div><div class="l">高密度战略矢量图表</div></div>
            <div class="cover-stat"><div class="v">12+</div><div class="l">美韩顶尖硕博名校矩阵</div></div>
            <div class="cover-stat"><div class="v">2035</div><div class="l">十年产业蓝海推演</div></div>
          </div>
          <div class="cover-sign">
            <div><strong style="color:#FFFFFF;">面向读者：</strong>南方科技大学 自动化与智能制造学院（AIM）本科生</div>
            <div>发布时间：2026年11月 · 理性、硬核、进取</div>
          </div>
        </div>
      </div>
    </section>
    """)

    # ==================== PAGE 2: EXECUTIVE SUMMARY & TOC ====================
    h, f = page_chrome("OVERVIEW", "执行摘要与全书导航", 2)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">EXECUTIVE SUMMARY // 2026 STRATEGIC SYNTHESIS</span>
          <h1>执行摘要：2026全球AI“三极分化”与自动化青年的历史杠杆</h1>
        </div>
        <div class="tag">核心战略总览</div>
      </div>

      <div class="thesis-box">
        <strong>核心战略判断：</strong>截至2026年末，全球AI竞争已彻底告别“纯文本对话参数竞赛”，进入<strong>“底层内存带宽决胜（Memory Wall）× 物理世界具身闭环（Physical AI）× 自主多智能体交付（Agentic Execution）”</strong>的三维深水区。中美韩三国并非同质竞争，而是演化出高度互补又激烈博弈的<strong>三极高附加值结构</strong>——对正处于大二起跑线的南方科技大学自动化本科生而言，读懂这种结构性错配，就能用30个月完成从“专业小白”到“跨软硬系统稀缺人才”的非线性跃迁。
      </div>

      <div class="grid-4" style="margin: 2.5mm 0 3.5mm 0;">
        <div class="kpi-box teal">
          <div class="kpi-val">83%</div>
          <div class="kpi-lbl">韩国掌控全球HBM营收</div>
          <div class="kpi-sub">SK海力士(50%)+三星(33%)卡位AI内存咽喉；SK海力士无上限10%利润分红引爆工程师薪酬超级周期。</div>
        </div>
        <div class="kpi-box">
          <div class="kpi-val">$87万</div>
          <div class="kpi-lbl">美国前沿Lab软件中位总包</div>
          <div class="kpi-sub">Anthropic/OpenAI股权主导薪酬塔尖；NVIDIA AI软件/硬件中位达$30万-$33万，定义全球技术标准。</div>
        </div>
        <div class="kpi-box amber">
          <div class="kpi-val">69%</div>
          <div class="kpi-lbl">中国开源模型占OpenRouter流量</div>
          <div class="kpi-sub">DeepSeek/Qwen/Kimi实现5-30×推理降本；宇树/智元/银河通用主导全球人形机器人量产与降本。</div>
        </div>
        <div class="kpi-box navy">
          <div class="kpi-val">30个月</div>
          <div class="kpi-lbl">南科大自动化本科黄金跃迁期</div>
          <div class="kpi-sub">依托AIM控制底座+跨院系选课+深圳南山具身与硬科技硅谷地缘，大二起步完全来得及冲刺美韩顶校或大厂SP。</div>
        </div>
      </div>

      <h2 class="blue">白皮书结构导航（TABLE OF CONTENTS）</h2>
      <div class="card" style="padding: 2mm 4.5mm;">
        <div class="toc-item">
          <div class="toc-num">CH.01</div>
          <div>
            <div class="toc-title">中美韩三大前沿方向高附加值产业建设与岗位薪资全景对比</div>
            <div class="toc-sub">三国六维战略雷达 · AI内存系统(HBM4/CXL/KV Cache)核心剖析 · 物理AI世界模型 · 前沿大模型与多智能体 · 三职级薪资/结构/PPP对比</div>
          </div>
          <div class="toc-pg">P.03 – P.07</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">CH.02</div>
          <div>
            <div class="toc-title">南科大自动化大二本科生硬核自学圣经（全平台分级资源矩阵）</div>
            <div class="toc-sub">通用底层基石 · 方向A/B/C精选GitHub开源仓库、B站/YouTube神课、经典与前沿书籍、顶会论文与期刊精读路线 · 三维技能树图谱</div>
          </div>
          <div class="toc-pg">P.08 – P.09</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">CH.03</div>
          <div>
            <div class="toc-title">美、韩前沿AI领域顶尖大学与对应研究生项目（MS / PhD）深度调研</div>
            <div class="toc-sub">美国七大名校核心项目(Stanford/MIT/CMU/UCB/UIUC/GT/UCSD) · 韩国五大顶尖院校与全奖体系(KAIST/SNU/POSTECH/SKKU/延高) · 实力热力矩阵</div>
          </div>
          <div class="toc-pg">P.10 – P.11</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">CH.04</div>
          <div>
            <div class="toc-title">南科大自动化“小白”破局路径与长期主义内驱力工程学</div>
            <div class="toc-sub">盘活AIM/书院/导师制与深圳南山湾区杠杆 · 30个月作战甘特图 · 三方向禀赋决策树 · “控制论式”个人抗焦虑与正向闭环系统</div>
          </div>
          <div class="toc-pg">P.12 – P.14</div>
        </div>
        <div class="toc-item" style="border-bottom:none;">
          <div class="toc-num">CH.05</div>
          <div>
            <div class="toc-title">2026–2035 未来世界深刻结构性变革与五大高壁垒产业蓝海预测</div>
            <div class="toc-sub">五大文明级范式重构 · 未来十年五大蓝海机会气泡矩阵（存算记忆/特种物理AI/Agentic OS/AI能源/自主湿实验室） · 写给自动化青年的战略结语</div>
          </div>
          <div class="toc-pg">P.15 – P.16</div>
        </div>
      </div>

      <div class="grid-3" style="margin-top:3.5mm;">
        <div class="card card-accent-us">
          <h3>给战略阅读者的锚点</h3>
          <p class="small">所有薪资、份额与高校数据均基于2026年最新实证基准（Levels.fyi、Counterpoint、SK海力士财报、高校2026招生简章），剔除营销泡沫，直击本质壁垒。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>给南科大自动化同学的定位</h3>
          <p class="small">自动化（控制+系统+硬件+算法）天然位于“物理AI”和“异构系统”的黄金交叉点。你不是纯码农的劣质替代品，而是下一代AI最稀缺的<strong>全栈闭环物种</strong>。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>本报告的使用方式</h3>
          <p class="small">先用第1章建立全局视野与价值坐标；用第2-3章锁定具体学习清单与美韩目标项目；最后把第4章的30个月甘特图与控制闭环贴在书桌前逐周执行。</p>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 3: CH1 PART 1 - MACRO LANDSCAPE & CHART 1 ====================
    h, f = page_chrome("CHAPTER 01", "中美韩三大方向产业格局全景", 3)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 01 // GEOPOLITICAL & INDUSTRIAL BENCHMARK</span>
          <h1>中美韩三大前沿方向高附加值产业建设宏观格局</h1>
        </div>
        <div class="tag">宏观战略格局</div>
      </div>

      <p>2026年的全球AI高附加值产业链呈现清晰的<strong>“美定范式、中做工程与量产、韩扼内存咽喉”</strong>三极非对称竞合态势。任何一个理性规划未来十年职业生涯的技术青年，都必须看清三国在不同技术栈上的比较优势与结构性短板，从而在最陡峭的价值曲线上押注个人筹码。</p>

      <div class="chart-wrap">
        {c1}
      </div>

      <h2 class="blue">中美韩三国核心战略禀赋与高附加值环节拆解</h2>
      <table>
        <thead>
          <tr>
            <th style="width:12%;">国家/战略定位</th>
            <th style="width:30%;">方向A：AI系统与底层基础设施<br/><span style="font-weight:400;font-size:7.3pt;color:#93C5FD;">(以AI内存系统为核心)</span></th>
            <th style="width:29%;">方向B：物理AI与世界模型</th>
            <th style="width:29%;">方向C：前沿大模型与多智能体</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="badge b-us">美国 US</span><br/><strong>架构定义与闭源塔尖</strong></td>
            <td>主导<strong>GPU/ASIC架构+CUDA软件栈+互联标准</strong>（NVIDIA Vera Rubin/Blackwell、Broadcom、Astera Labs CXL）；美光占17% HBM份额；vLLM/SGLang/FlashAttention定义系统软件范式。</td>
            <td>垄断<strong>基础世界模型与通用VLA范式</strong>：NVIDIA Cosmos 3 + Isaac GR00T + Thor算力底座；DeepMind Genie 3；Meta V-JEPA 2；Physical Intelligence (π系列)、Tesla Optimus、Figure AI。</td>
            <td>领跑<strong>最高智力天花板与Agent协议标准</strong>：OpenAI、Anthropic（Claude+MCP协议）、Google DeepMind（Gemini+A2A协议）、xAI；企业级Coding/科研Agent商业化溢价全球第一。</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">中国 CN</span><br/><strong>开源降本与硬件量产之王</strong></td>
            <td>在先进制程与HBM受限下，走出<strong>“系统软件破内存墙+超节点集群”</strong>硬核路径：DeepSeek MLA/3FS、Mooncake(FAST'25最佳论文)、华为昇腾950+UnifiedBus+KV集群，长鑫CXMT加速HBM3突围。</td>
            <td>全球<strong>人形与具身硬件量产绝对霸主</strong>：宇树Unitree H2 Plus被NVIDIA选为GR00T官方参考本体；智元AgiBot、银河通用Galbot、优必选、深圳逐际动力LimX形成低成本快迭代供应链。</td>
            <td>主导<strong>全球开源权重生态与极致推理降本</strong>（占OpenRouter近69% Token，成本低5-30×）：DeepSeek V4、阿里Qwen 3、Kimi K3、字节Seed、智谱GLM；Manus/Coze/Dify引领多智能体应用落地。</td>
          </tr>
          <tr>
            <td><span class="badge b-kr">韩国 KR</span><br/><strong>AI内存咽喉与财阀垂直生态</strong></td>
            <td>掌握全球AI算力最硬“卡脖子”环节——<strong>垄断83%全球HBM营收</strong>：SK海力士(50%，首发量产HBM4并绑定NVIDIA)与三星电子(33%，HBM4强力反攻)，并向Custom HBM与PIM近存计算延伸。</td>
            <td>启动<strong>“Team Korea”财阀工业机器人闭环</strong>：现代汽车+波士顿动力(电动Atlas进厂)、三星CEO直管机器人部+Rainbow Robotics、韩“One Team”物理AI联盟与K-Moonshot 3万台人形目标。</td>
            <td>推行<strong>政府“淘汰赛制”主权AI垂直全栈</strong>：MSIT筛选LG AI(K-EXAONE)、Upstage(Solar Open 2)、SKT(A.X)角逐国家冠军；Naver(HyperCLOVA X)联手建设海南1.5万卡国家AI算力中心。</td>
          </tr>
        </tbody>
      </table>

      <div class="thesis-box amber" style="margin-top:2mm;">
        <strong>战略家洞察：</strong>高附加值绝不均匀分布在产业链中。2026年利润率与人才稀缺度最高的“黄金交汇点”集中在三处：① <strong>算存协同层</strong>（HBM4+CXL+KV Cache调度）；② <strong>物理Sim2Real与灵巧操作闭环</strong>（中国硬件+中美世界模型/VLA）；③ <strong>长程可验证多智能体系统</strong>（不再是套壳Prompt，而是具备状态记忆、工具编排与形式化校验的Agent Infra）。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 4: CH1 PART 2 - TRACK A: AI SYSTEMS & MEMORY ====================
    h, f = page_chrome("CHAPTER 01", "方向A：AI系统与底层基础设施（AI内存核心）", 4)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">TRACK A DEEP DIVE // AI MEMORY WALL & SYSTEMS INFRASTRUCTURE</span>
          <h1>方向A深度剖析：AI系统与底层基础设施（以AI内存系统为核心）</h1>
        </div>
        <div class="tag">AI内存与系统</div>
      </div>

      <p>当大语言模型迈入百万级长上下文（Long-Context）、慢思考推理（Test-Time Scaling）与多智能体并发交互时代，AI计算的绝对第一瓶颈已从“浮点算力（FLOPS）”彻底转移至<strong>“内存容量、内存带宽与跨节点访存延迟（Memory Wall）”</strong>。解码（Decode）阶段极低的算术强度使昂贵的GPU核心在70%以上时间内空等数据搬运——<strong>谁掌控AI内存系统，谁就掌控AI单位Token的边际成本与算力主权。</strong></p>

      <div class="chart-wrap">
        {c2}
      </div>

      <h2>1. 硬件内存层：HBM4超级周期、定制化Logic Die与CXL/PIM演进</h2>
      <div class="grid-3">
        <div class="card card-accent-kr">
          <h3><span class="badge b-kr">韩国</span> 绝对制造与工艺霸权</h3>
          <p class="small"><strong>SK海力士</strong>凭借MR-MUF封装与1c DRAM工艺抢先量产HBM4，2026 Q2占据约50% HBM营收份额，深度绑定NVIDIA Vera Rubin与台积电CoWoS底座。<strong>三星电子</strong>依托“逻辑代工+存储+封装”一站式IDM优势，在HBM4基底层（Base Die）发力，份额反弹至33%。韩国正全力推进<strong>Custom HBM</strong>（将部分AI逻辑下沉至内存底层）与HBM-PIM存内计算。</p>
        </div>
        <div class="card card-accent-us">
          <h3><span class="badge b-us">美国</span> 系统架构与互连标准垄断</h3>
          <p class="small"><strong>美光(Micron)</strong>稳守17%-18% HBM份额并扩建美日台晶圆厂。更关键的是美国掌控<strong>“内存周边生态”</strong>：NVIDIA以NVLink 5/6与NVL72机柜将多卡HBM统一为巨型共享内存域；<strong>Astera Labs、Broadcom、Marvell</strong>主导PCIe 6.0、CXL 3.1内存池化控制器与以太网RDMA互连，决定跨机柜内存扩展效率。</p>
        </div>
        <div class="card card-accent-cn">
          <h3><span class="badge b-cn">中国</span> 硬件突围与超节点重构</h3>
          <p class="small">面对先进光刻与HBM出口管制，<strong>长鑫存储(CXMT)</strong>与<strong>华为</strong>协同攻关国产HBM3/HBM3E堆栈，同时<strong>华为昇腾(Ascend 910C/950系列)</strong>通过自研<strong>UnifiedBus(灵衢)</strong>超节点总线，在系统级将数百颗芯片内存池化互连，并以“专用KV Cache存储集群”替代单纯堆砌单卡HBM，2026 Q2中国AI基础设施单季支出达130亿美元。</p>
        </div>
      </div>

      <h2 class="blue" style="margin-top:3mm;">2. 系统软件层（最高性价比护城河）：从算子融合到KV Cache分离式架构</h2>
      <table>
        <thead>
          <tr>
            <th style="width:18%;">核心技术模块</th>
            <th style="width:36%;">解决的内存墙本质痛点</th>
            <th style="width:26%;">2026中美代表项目/架构</th>
            <th style="width:20%;">自动化/系统生切入点</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>IO感知算子与低精度量化</strong></td>
            <td>减少HBM与片上SRAM之间的高延迟反复读写，将Attention计算压入SRAM闭环；FP8/FP4削减显存占用50%-75%。</td>
            <td>FlashAttention-3/4、Triton、CUTLASS、DeepSeek DeepGEMM</td>
            <td>CUDA/Triton手写Kernel、Roofline性能建模</td>
          </tr>
          <tr>
            <td><strong>显存虚拟化与分页管理</strong></td>
            <td>消除大模型并发推理中KV Cache的碎片浪费（原浪费>60%），支持Prefix前缀共享与动态批处理。</td>
            <td>UC Berkeley <strong>vLLM</strong> (PagedAttention)、LMSYS <strong>SGLang</strong> (RadixAttention)</td>
            <td>操作系统内存管理思想迁移至GPU调度</td>
          </tr>
          <tr>
            <td><strong>PD分离与多级KV Cache池</strong></td>
            <td>将算力密集的Prefill与访存密集的Decode物理拆机，把海量冷热KV Cache分级卸载至DDR5/CXL/NVMe集群。</td>
            <td>Moonshot <strong>Mooncake</strong> (FAST'25)、DeepSeek <strong>3FS</strong>、NVIDIA <strong>Dynamo</strong>、LMCache</td>
            <td>分布式存储、RDMA网络、缓存替换算法</td>
          </tr>
          <tr>
            <td><strong>算法-硬件协同降存 (辅助)</strong></td>
            <td>从模型结构源头压缩KV Cache体积（如MLA压缩率超90%）及稀疏MoE通信重叠（DualPipe/DeepEP）。</td>
            <td>DeepSeek MLA/NSA、华为昇腾CANN图编译、NVIDIA TensorRT-LLM</td>
            <td>控制论/图优化视角做计算通信流水线调度</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 5: CH1 PART 3 - TRACK B & TRACK C ====================
    h, f = page_chrome("CHAPTER 01", "方向B(物理AI)与方向C(前沿大模型/多智能体)", 5)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">TRACK B & C DEEP DIVE // PHYSICAL AI, WORLD MODELS & AGENTIC SYSTEMS</span>
          <h1>方向B与方向C深度剖析：物理AI世界模型 &amp; 前沿大模型与多智能体</h1>
        </div>
        <div class="tag">具身智能 &amp; 多智能体</div>
      </div>

      <div class="grid-2">
        <!-- LEFT COLUMN: TRACK B -->
        <div>
          <h2>方向B：物理AI与世界模型（Physical AI）</h2>
          <p class="small" style="margin-bottom:2.2mm;">2026年被业界公认为<strong>“物理AI奇点之年”</strong>。核心突破在于<strong>世界基础模型（WFM）</strong>与<strong>视觉-语言-动作模型（VLA）</strong>正加速融合为统一的<strong>世界动作模型（World Action Model）</strong>，一举打破制约机器人几十年的“真实物理交互数据稀缺”死锁。</p>

          <div class="card card-accent-us" style="margin-bottom:2.5mm;">
            <h3><span class="badge b-us">美国</span> 定义世界模型与具身操作系统</h3>
            <ul class="clean small">
              <li><strong>NVIDIA全栈霸权：</strong>2026年5-6月开源发布<strong>Cosmos 3</strong>（MoT混合架构，20T多模态Token，支持文/图/视频/音频/动作五模态）及<strong>Isaac GR00T N1.7/N2</strong>，配合端侧<strong>Jetson AGX Thor T5000</strong>（2,070 FP4 TFLOPS），首次实现前沿大模型直接在机器人本体实时运行。</li>
              <li><strong>前沿科研多点开花：</strong>DeepMind推出实时可交互世界模型<strong>Genie 3</strong>（720p/24fps）与<strong>Gemini Robotics</strong>；Meta发布特征预测路线<strong>V-JEPA 2</strong>；Fei-Fei Li的World Labs推出空间模型<strong>Marble</strong>；Physical Intelligence（π<sub>0</sub> / π<sub>0.7</sub>）、Tesla Optimus与Figure AI领跑通用灵巧操作。</li>
            </ul>
          </div>

          <div class="card card-accent-cn" style="margin-bottom:2.5mm;">
            <h3><span class="badge b-cn">中国</span> 人形量产霸权与场景落地闭环</h3>
            <ul class="clean small">
              <li><strong>硬件供应链统治力：</strong>中国控制全球超70%核心关节电机、行星滚柱丝杠、灵巧手与激光雷达低成本产能。<strong>宇树科技(Unitree)</strong>的H2 Plus直接入选NVIDIA官方GR00T参考人形本体；<strong>智元(AgiBot)、银河通用(Galbot)、优必选、深圳逐际动力(LimX)</strong>在整机出货、合成数据引擎（如上海AI Lab InternData）与工厂实训上实现全球领跑。</li>
              <li><strong>深圳地缘红利：</strong>南科大所在的深圳南山区集聚大疆、优必选、逐际动力、众擎、乐聚等核心梯队，是全球最密集的具身硬件试验场。</li>
            </ul>
          </div>

          <div class="card card-accent-kr">
            <h3><span class="badge b-kr">韩国</span> “Team Korea”财阀工业协同</h3>
            <ul class="clean small">
              <li><strong>现代×波士顿动力：</strong>2026 CES正式发布面向汽车产线的全电动<strong>新一代Atlas</strong>，构建端到端工业AI机器人价值链。</li>
              <li><strong>三星×现代物理AI结盟：</strong>2026年7月三星设立CEO直管机器人事业部（整合Rainbow Robotics），11月三星与现代宣布物理AI“One Team”战略；韩国政府推进K-Moonshot 3万台人形机器人量产计划。</li>
            </ul>
          </div>
        </div>

        <!-- RIGHT COLUMN: TRACK C -->
        <div>
          <h2 class="teal">方向C：前沿大模型与多智能体协作</h2>
          <p class="small" style="margin-bottom:2.2mm;">2026年大模型竞争已从“单次问答（Chatbot）”全面切换至<strong>“长程推理（RLVR/Test-Time Compute）+ 自主工具执行 + 多智能体协同网络（Multi-Agent Orchestration）”</strong>，单Agent能力趋同，<strong>系统级编排、长记忆与可靠验证</strong>成为核心护城河。</p>

          <div class="card card-accent-us" style="margin-bottom:2.5mm;">
            <h3><span class="badge b-us">美国</span> 闭源智力上限与Agent协议标准</h3>
            <ul class="clean small">
              <li><strong>推理与编码前沿：</strong>OpenAI、Anthropic（Claude Code/Opus系）、Google DeepMind（Gemini系）与xAI持续拉高复杂软件工程、数学证明与自主科研基准；高毛利企业级API与AI Coding订阅形成强大现金流反哺超大规模算力集群。</li>
              <li><strong>多智能体协议霸权：</strong>Anthropic主导的<strong>MCP (Model Context Protocol)</strong>与Google推动的<strong>A2A (Agent-to-Agent)</strong>成为全球多智能体跨工具、跨组织协作的事实标准，LangGraph、CrewAI、AutoGen构成企业级编排底座。</li>
            </ul>
          </div>

          <div class="card card-accent-cn" style="margin-bottom:2.5mm;">
            <h3><span class="badge b-cn">中国</span> 全球开源权重领导者与推理降本引擎</h3>
            <ul class="clean small">
              <li><strong>开源与性价比革命：</strong>2026年11月数据显示，中国前沿模型在OpenRouter全球Token调用中占比高达<strong>69%</strong>，单位推理成本仅为美国闭源旗舰的1/5至1/30。<strong>DeepSeek (V3/R1/V4系列)、阿里Qwen 3、月之暗面Kimi K2/K3、字节Seed、智谱GLM-5、MiniMax</strong>形成高密度“开源前沿群岛”，与美国顶尖闭源的代差压缩至约3-6个月。</li>
              <li><strong>多智能体产品创新：</strong>在通用Agent执行（Manus系）、企业工作流平台（Dify、Coze、Qwen-Agent）及软件多Agent框架（MetaGPT）上，中国团队展现出极强的产品化与场景闭环迭代速度。</li>
            </ul>
          </div>

          <div class="card card-accent-kr">
            <h3><span class="badge b-kr">韩国</span> “淘汰赛制”主权AI垂直全栈</h3>
            <ul class="clean small">
              <li><strong>国家锦标赛式工业政策：</strong>韩国科技部(MSIT)采取每6个月末位淘汰机制遴选国家级主权基础模型，2026年8月<strong>LG AI Research (K-EXAONE)、Upstage (Solar Open 2, 获4亿美元主权资金)、SK Telecom (A.X)</strong>晋级核心梯队。</li>
              <li><strong>算力与垂类绑定：</strong><strong>Naver (HyperCLOVA X Think)</strong>转型主权云与超算枢纽，依托海南1.5万卡国家AI算力中心与NVIDIA DSX千兆瓦规划，深耕韩语政务、金融、制造与医疗高合规Agent场景。</li>
            </ul>
          </div>
        </div>
      </div>

      <table style="margin-top:2.8mm;">
        <thead>
          <tr>
            <th style="width:16%;">核心比较维度</th>
            <th style="width:28%;">美国 US 竞争优势</th>
            <th style="width:28%;">中国 CN 竞争优势</th>
            <th style="width:28%;">韩国 KR 竞争优势</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>高附加值变现逻辑</strong></td>
            <td>标准税（CUDA/MCP/A2A）+ 高毛利闭源API与SaaS股权溢价</td>
            <td>极致工程降本 + 硬件整机量产规模效应 + 全行业场景渗透</td>
            <td>HBM垄断超额利润 + 财阀制造场景内生消化（汽车/半导体/家电）</td>
          </tr>
          <tr>
            <td><strong>核心结构性风险</strong></td>
            <td>硬件制造空心化、高人力与电力扩张瓶颈</td>
            <td>先进制程/HBM硬件卡脖子、国内初级软件岗过度内卷</td>
            <td>顶级纯软件AI人才向硅谷外流、本土市场规模偏小</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 6: CH1 PART 4 - SALARY BENCHMARK & CHART 3 ====================
    h, f = page_chrome("CHAPTER 01", "中美韩三大方向岗位薪资全景对比", 6)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">COMPENSATION INTELLIGENCE // 2026 CROSS-BORDER SALARY BENCHMARK</span>
          <h1>中美韩三大方向高附加值岗位薪资全景实证对比（2026）</h1>
        </div>
        <div class="tag">薪酬实证数据</div>
      </div>

      <p>薪资是市场对技术稀缺度最诚实的投票。综合<strong>Levels.fyi（2026年11月最新提交）、中美韩一线大厂2026秋招/社招真实录用数据、以及SK海力士/三星电子最新财报与劳资利润分配协议</strong>，我们剔除“纯Prompt套壳/传统CRUD”等贬值岗位，仅锚定三大方向的核心研发岗进行跨国横向对标。</p>

      <div class="chart-wrap">
        {c3}
      </div>

      <h2 class="blue">2026 中美韩三大方向核心岗位年总包（Total Comp）本币与美元精细对照表</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:14%;">方向与代表企业</th>
            <th style="width:11%;">职级层级</th>
            <th style="width:25%;">美国 US（美元 USD）</th>
            <th style="width:25%;">中国 CN（人民币 / 折美元）</th>
            <th style="width:25%;">韩国 KR（韩元 / 折美元）</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td rowspan="3"><strong>方向A：<br/>AI系统与内存架构</strong><br/><span class="small">NVIDIA/Micron<br/>华为/DeepSeek/字节<br/>SK海力士/三星DS</span></td>
            <td><strong>应届硕博</strong><br/><span class="small">Entry / PhD</span></td>
            <td><strong>$18万–$24万</strong><br/><span class="small">NVIDIA IC2-3 / 硬件&amp;CUDA岗</span></td>
            <td><strong>40–60万 RMB</strong> ($5.5–8.3万)<br/><span class="small">华为天才少年/顶尖博士可达100万+</span></td>
            <td><strong>1.1–1.6亿 KRW</strong> ($7.8–11.4万)<br/><span class="small">SK海力士含10% OP高分红大幅跃升</span></td>
          </tr>
          <tr>
            <td><strong>3–5年骨干</strong><br/><span class="small">Senior</span></td>
            <td><strong>$30万–$41万</strong><br/><span class="small">NVIDIA AI/HW中位$30–33万</span></td>
            <td><strong>75–120万 RMB</strong> ($10.4–16.7万)<br/><span class="small">算子/KV缓存/集群岗供需比0.15</span></td>
            <td><strong>1.8–2.6亿 KRW</strong> ($12.8–18.5万)<br/><span class="small">SK海力士2025全员均薪1.85亿KRW</span></td>
          </tr>
          <tr>
            <td><strong>资深Staff</strong><br/><span class="small">Staff / Lead</span></td>
            <td><strong>$50万–$75万+</strong><br/><span class="small">NVIDIA顶尖IC5/IC6及体系架构师</span></td>
            <td><strong>150–280万 RMB</strong> ($21–39万)<br/><span class="small">头部推理框架/异构芯片主架构师</span></td>
            <td><strong>3.0–4.5亿 KRW</strong> ($21.4–32万)<br/><span class="small">HBM4核心研发/三星DS高管预备</span></td>
          </tr>

          <tr>
            <td rowspan="3"><strong>方向B：<br/>物理AI与世界模型</strong><br/><span class="small">Tesla/Figure/PI<br/>宇树/智元/银河<br/>现代BD/三星机器人</span></td>
            <td><strong>应届硕博</strong><br/><span class="small">Entry / PhD</span></td>
            <td><strong>$14万–$21万</strong><br/><span class="small">湾区具身感知/规控高于全美均值25%</span></td>
            <td><strong>38–58万 RMB</strong> ($5.3–8.0万)<br/><span class="small">2026具身岗位暴增15倍，复合型抢手</span></td>
            <td><strong>0.7–0.95亿 KRW</strong> ($5.0–6.8万)<br/><span class="small">现代/三星机器人事业部新招硕士</span></td>
          </tr>
          <tr>
            <td><strong>3–5年骨干</strong><br/><span class="small">Senior</span></td>
            <td><strong>$24万–$35万</strong><br/><span class="small">Figure AI中位$25.5万; Tesla ML $41万</span></td>
            <td><strong>70–110万 RMB</strong> ($9.7–15.3万)<br/><span class="small">VLA/Sim2Real/运控全栈月薪6万+</span></td>
            <td><strong>1.1–1.5亿 KRW</strong> ($7.8–10.7万)<br/><span class="small">Rainbow/现代/LG机器人骨干</span></td>
          </tr>
          <tr>
            <td><strong>资深Staff</strong><br/><span class="small">Staff / Lead</span></td>
            <td><strong>$42万–$65万+</strong><br/><span class="small">Optimus/PI世界模型与灵巧操作主力</span></td>
            <td><strong>140–240万 RMB</strong> ($19.4–33万)<br/><span class="small">头部具身独角兽核心算法+期权</span></td>
            <td><strong>2.0–2.8亿 KRW</strong> ($14.3–20万)<br/><span class="small">韩国波士顿动力派驻与首席研究员</span></td>
          </tr>

          <tr>
            <td rowspan="3"><strong>方向C：<br/>前沿大模型与Agent</strong><br/><span class="small">OpenAI/Anthropic<br/>DeepSeek/字节Seed<br/>LG AI/Naver/Upstage</span></td>
            <td><strong>应届硕博</strong><br/><span class="small">Entry / PhD</span></td>
            <td><strong>$22万–$34万</strong><br/><span class="small">顶尖PhD入职前沿Lab起薪$35万+</span></td>
            <td><strong>48–80万 RMB</strong> ($6.7–11.1万)<br/><span class="small">字节Seed/DeepSeek顶博可达130万</span></td>
            <td><strong>0.75–1.0亿 KRW</strong> ($5.4–7.1万)<br/><span class="small">Naver/LG AI/Upstage应届硕博</span></td>
          </tr>
          <tr>
            <td><strong>3–5年骨干</strong><br/><span class="small">Senior</span></td>
            <td><strong>$42万–$68万</strong><br/><span class="small">Google/Meta ML $27–35万; Lab翻倍</span></td>
            <td><strong>95–160万 RMB</strong> ($13.2–22.2万)<br/><span class="small">强化学习Post-Training/长程Agent主力</span></td>
            <td><strong>1.2–1.6亿 KRW</strong> ($8.6–11.4万)<br/><span class="small">LG AI中位$8.5万; Naver RS $8.9万</span></td>
          </tr>
          <tr>
            <td><strong>资深Staff</strong><br/><span class="small">Staff / Lead</span></td>
            <td><strong>$75万–$150万+</strong><br/><span class="small">Anthropic/OpenAI SWE中位达$87–88万</span></td>
            <td><strong>200–500万+ RMB</strong> ($28–70万+)<br/><span class="small">大模型核心预训练/RL科学家塔尖</span></td>
            <td><strong>2.2–3.2亿 KRW</strong> ($15.7–23万)<br/><span class="small">韩国主权大模型核心技术负责人</span></td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 7: CH1 PART 5 - COMP STRUCTURE, PPP & SCISSORS ====================
    h, f = page_chrome("CHAPTER 01", "薪酬结构、PPP校正与人才供需剪刀差", 7)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">STRUCTURAL ECONOMICS // EQUITY, PROFIT-SHARING &amp; PPP REALITY</span>
          <h1>穿透名义年薪：薪酬结构、购买力平价与人才供需剪刀差</h1>
        </div>
        <div class="tag">薪酬深层解构</div>
      </div>

      <p>仅看名义美元数字会产生严重的战略误判。2026年中美韩AI薪酬体系背后隐藏着三种截然不同的财富分配机制：<strong>美国的“高估值股权复利”、韩国存储业的“无上限营业利润分红”、以及中国的“极度两极化哑铃结构”</strong>。</p>

      <div class="chart-wrap">
        {c4}
      </div>

      <h2 class="blue">四大必须看透的2026人才市场结构性真相</h2>
      <div class="grid-2">
        <div class="card card-accent-us">
          <h3>真相一：美国塔尖由股权(RSU)制造断层，而非Base</h3>
          <p class="small">美国全行业AI工程师中位数约$15.5万–$17.3万，但一旦进入<strong>Anthropic、OpenAI、DeepMind、NVIDIA</strong>等核心平台，中位总包瞬间跃升至$30万–$88万。其中60%以上来自高成长股权或股票增值。<strong>战略推论：</strong>赴美发展的真正溢价不在“普通美国码农”，而在于凭借PhD/硬核系统背景挤入前5%的头部平台。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>真相二：韩国出现“硬件暴富、软件偏低”的惊人剪刀差</h3>
          <p class="small">韩国AI软件工程师中位总包仅约$6.3万–$8.9万（8,900万–1.25亿韩元），明显落后于中、美一线大厂；但<strong>SK海力士</strong>于2025年9月取消利润分红(PS)上限、锁定营业利润10%全员分配（2025营业利润达47.2万亿韩元，2026年初发出2,964%月基薪天价奖金，2026预期人均奖金更创历史新高）。<strong>战略推论：</strong>去韩国深造/就业，<strong>AI半导体/内存架构(KAIST/SKKU→SK/三星)</strong>的回报率远超纯软件岗。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>真相三：中国市场呈“哑铃型暴走”——塔尖狂抢，底座塌陷</h3>
          <p class="small">2026年中国大厂招聘呈现极致分化：字节跳动春招AI岗暴增8.7倍，阿里AI岗占比超60%-80%，高性能计算/AI Infra供需比低至<strong>0.15（7家抢1人）</strong>，具身智能岗暴增15倍，顶尖应届博士直冲100-130万RMB；但与此同时，<strong>只会调LangChain、写Prompt或简单LoRA微调的初级开发者严重供过于求</strong>，简历石沉大海。按PPP校正后，深圳/北京头部骨干的实际生活品质与储蓄率已达硅谷的<strong>74%</strong>。</p>
        </div>
        <div class="card card-accent-navy">
          <h3>真相四：自动化学生的“复合溢价”正在兑现</h3>
          <p class="small">无论中美，2026年<strong>“纯软件转机器人”卡在动力学/实时控制/硬件调试</strong>，而<strong>“传统机械自动化”卡在深度学习/VLA/PyTorch系统工程</strong>。同时掌握<strong>控制理论+嵌入式/C+++强化学习/世界模型</strong>的复合型人才，在宇树、智元、大疆、Tesla Optimus、Figure AI均享有25%–45%的稀缺性溢价，这正是南科大自动化学生最大的护城河。</p>
        </div>
      </div>

      <div class="thesis-box" style="margin-top:3mm;">
        <strong>选赛道第一性原理公式：</strong>个体长期高薪 = <strong>行业毛利池 × 个人不可替代性（进入壁垒）× 杠杆载体（股权/分红/平台）</strong>。千万不要在“门槛最低、最热闹的浅水区”（如纯Prompt应用层）与十万人肉搏，而要在大二就向<strong>AI内存/系统底层、物理AI闭环、或具备RL后训练与协议编排能力的硬核Agent底座</strong>扎根。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 8: CH2 PART 1 - SELF-STUDY FOUNDATION & TRACK A ====================
    h, f = page_chrome("CHAPTER 02", "南科大自动化大二自学圣经：基石与方向A", 8)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 02 // CURATED SELF-STUDY CURRICULUM FOR SUSTECH SOPHOMORES</span>
          <h1>南科大自动化大二自学圣经：通用硬核基石 &amp; 方向A资源矩阵</h1>
        </div>
        <div class="tag">硬核自学清单</div>
      </div>

      <p>大二是工程能力的分水岭。南科大自动化大二已具备微积分、线性代数、概率论、电路、C++/Python初阶与自动控制原理基础，且拥有极佳的<strong>全英文教材阅读环境</strong>。以下所有资源均遵循<strong>“少而精、重第一性原理、能直接产出GitHub硬核代码”</strong>原则精选，剔除冗长过时教程。</p>

      <h2 class="blue">阶段零：三大方向通用硬核基石（大二下必过关，耗时8–12周）</h2>
      <div class="grid-3">
        <div class="card">
          <h3>工程与系统内功</h3>
          <ul class="clean small">
            <li><strong>MIT Missing Semester</strong>（YouTube/官网）：Linux、Shell、Git、Vim、Profiling一次性打通。</li>
            <li><strong>CSAPP《深入理解计算机系统》</strong>+ <strong>B站九曲阑干/CMU 15-213</strong>：建立内存层级、Cache与并发的直觉。</li>
            <li><strong>Modern C++ (C++17/20)</strong>：《Effective Modern C++》+ Cherno C++（YouTube/B站搬运）。</li>
          </ul>
        </div>
        <div class="card">
          <h3>深度学习底层手撕</h3>
          <ul class="clean small">
            <li><strong>Andrej Karpathy — Neural Networks: Zero to Hero</strong>（YouTube/B站）：从手写Autograd到完整手撕GPT-2，必看神课。</li>
            <li><strong>B站：跟李沐学AI（动手学深度学习 + 论文精读）</strong>：中文区最高质量的底层直觉与论文阅读方法论。</li>
            <li><strong>Stanford CS336 (2025/26)</strong>：Language Modeling from Scratch，全网最硬核现代大模型从零构建课。</li>
          </ul>
        </div>
        <div class="card">
          <h3>数理与自动化原生优势</h3>
          <ul class="clean small">
            <li><strong>Gilbert Strang《线性代数》</strong>+ <strong>Boyd《Convex Optimization》</strong>（凸优化是控制与ML共同语言）。</li>
            <li><strong>DR_CAN（B站神级UP主）</strong>：现代控制理论、卡尔曼滤波、MPC、LQR最清晰直观的推导。</li>
            <li><strong>强化学习奠基：</strong>Sutton &amp; Barto《RL: An Introduction》+ B站西湖大学赵世钰《强化学习的数学原理》。</li>
          </ul>
        </div>
      </div>

      <h2 style="margin-top:2.2mm;">方向A：AI系统与底层基础设施（以AI内存系统为核心）全平台精选清单</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:14%;">资源维度</th>
            <th style="width:43%;">核心精选资源（2026硬核推荐）</th>
            <th style="width:43%;">学习路径与核心收获（如何落地）</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>GitHub<br/>开源平台</strong></td>
            <td>
              • <span class="mono">vllm-project/vllm</span> &amp; <span class="mono">sgl-project/sglang</span>（推理与KV内存管理）<br/>
              • <span class="mono">kvcache-ai/Mooncake</span> &amp; <span class="mono">LMCache/LMCache</span>（KVCache池化/PD分离）<br/>
              • <span class="mono">Dao-AILab/flash-attention</span> &amp; <span class="mono">deepseek-ai/3FS</span>, <span class="mono">DeepEP</span><br/>
              • <span class="mono">srush/GPU-Puzzles</span> &amp; <span class="mono">triton-lang/triton</span>（GPU编程通关）
            </td>
            <td>
              <strong>三步通关法：</strong>先1周刷完 <em>GPU-Puzzles</em> 建立线程块与Shared Memory直觉；再手写极简版Tiled GEMM与FlashAttention Triton Kernel；最后精读 <em>vLLM PagedAttention</em> 或 <em>SGLang RadixCache</em> 核心C++/Python源码，尝试提交首个开源PR。
            </td>
          </tr>
          <tr>
            <td><strong>B站 / YouTube<br/>视频公开课</strong></td>
            <td>
              • <strong>Stanford CS149</strong>（Parallel Computing）&amp; <strong>CMU 15-418</strong>（并行体系结构）<br/>
              • <strong>ETH Zürich — Onur Mutlu《Computer Architecture》</strong>（YouTube，全球内存系统/DRAM/PIM第一神课！）<br/>
              • <strong>CMU 10-414 Deep Learning Systems (陈天奇)</strong>（手写针织框架Needle）<br/>
              • <strong>B站：</strong>“GPU Mode”官方搬运频道、季宇/贾扬清/陈天奇系统讲座、CUDA编程精讲（如“我是土堆/CUDA实战”系列）
            </td>
            <td>
              <strong>内存系统必追：</strong>Onur Mutlu教授的课程专门深挖DRAM物理结构、RowHammer、HBM、CXL与近存计算(PIM)，是建立“AI内存系统专家”视野的核武器；配合GPU Mode社区每周前沿Kernel优化分享，半年内达到准一线Infra实习生水准。
            </td>
          </tr>
          <tr>
            <td><strong>经典与前沿<br/>专业书籍</strong></td>
            <td>
              • <em>Programming Massively Parallel Processors (PMPP, 第4版)</em> — Kirk &amp; Hwu（CUDA圣经）<br/>
              • <em>Computer Architecture: A Quantitative Approach (第6版)</em> — Hennessy &amp; Patterson（量化分析圣经）<br/>
              • <em>Memory Systems: Cache, DRAM, Disk</em> — Bruce Jacob（内存系统底层百科）<br/>
              • <em>Machine Learning Systems</em>（开源在线书 <span class="mono">mlsysbook.ai</span> — Harvard Vijay Janapa Reddi）
            </td>
            <td>
              不要从头死背！把PMPP当作手边实验手册（配合Nsight Compute做Roofline性能剖析）；精读Hennessy &amp; Patterson中关于Memory Hierarchy与Domain-Specific Architectures章节，掌握算存比（Operational Intensity）计算。
            </td>
          </tr>
          <tr>
            <td><strong>顶会期刊与<br/>必读论文</strong></td>
            <td>
              • <strong>顶级会议：</strong>ISCA、MICRO、HPCA、ASPLOS（体系结构与内存）；OSDI、SOSP、FAST、NSDI（系统存储）；MLSys、SC<br/>
              • <strong>必读论文：</strong><em>FlashAttention (1/2/3)</em>、<em>PagedAttention (vLLM, SOSP'23)</em>、<em>SGLang (NeurIPS'24)</em>、<em>Mooncake (FAST'25 Best Paper)</em>、<em>DeepSeek-V3/MLA &amp; 3FS Technical Report</em>、<em>AI and Memory Wall (Gholami et al., IEEE Micro)</em>、<em>CXL Memory Pooling Surveys (ASPLOS/ISCA)</em>
            </td>
            <td>
              <strong>强烈首推：</strong>先读UC Berkeley的 <em>AI and Memory Wall</em> 综述，建立全局坐标；再精读 <em>Mooncake</em> 与 <em>FlashAttention</em>，看懂顶级系统工程师如何用软件调度与数学重排绕过物理带宽天花板。
            </td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 9: CH2 PART 2 - TRACK B & C RESOURCES + CHART 5 ====================
    h, f = page_chrome("CHAPTER 02", "方向B(物理AI)与方向C(大模型/Agent)自学清单", 9)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CURRICULUM MATRIX // PHYSICAL AI &amp; FRONTIER AGENTIC RESOURCES</span>
          <h1>方向B（物理AI世界模型）与方向C（大模型多智能体）全平台自学圣经</h1>
        </div>
        <div class="tag">B/C方向资源+技能树</div>
      </div>

      <h2>方向B：物理AI与世界模型（最契合南科大自动化本专业基因）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:13%;">平台维度</th>
            <th style="width:48%;">精选硬核资源（2026最新标准栈）</th>
            <th style="width:39%;">南科大自动化落地实操建议</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>GitHub 开源</strong></td>
            <td><span class="mono">isaac-sim/IsaacLab</span>（NVIDIA GPU并行仿真）、<span class="mono">NVIDIA/Isaac-GR00T</span> &amp; <span class="mono">nvidia-cosmos</span>、<span class="mono">huggingface/lerobot</span>（低成本具身入门神库）、<span class="mono">google-deepmind/mujoco</span>、<span class="mono">unitreerobotics/unitree_rl_gym</span>、<span class="mono">Physical-Intelligence/openpi</span></td>
            <td><strong>黄金入门路线：</strong>用 <em>LeRobot</em> 搭低成本机械臂复现ACT/Diffusion Policy → 进 <em>Isaac Lab + unitree_rl_gym</em> 在单张RTX 4090上用PPO训练人形机器人行走 → 复现 <em>openpi (π<sub>0</sub>)</em> 或 <em>GR00T</em> 微调。</td>
          </tr>
          <tr>
            <td><strong>B站 / YouTube</strong></td>
            <td><strong>UC Berkeley CS285</strong>（Sergey Levine 深度强化学习圣经）、<strong>MIT 6.8210</strong>（Russ Tedrake 欠驱动机器人与控制）、<strong>CMU 16-831</strong>（机器人学习）；<strong>B站：</strong>古月居ROS2、高翔《视觉SLAM十四讲》、深蓝具身智能公开课、DR_CAN现代控制与MPC</td>
            <td>把学校《自动控制原理》与MIT 6.8210/CS285打通——你会瞬间顿悟：传统最优控制(LQR/MPC)与现代深度RL/扩散策略本质是在不同假设下求解同一个序贯决策问题！</td>
          </tr>
          <tr>
            <td><strong>书籍与顶会论文</strong></td>
            <td><strong>书：</strong>Lynch &amp; Park《Modern Robotics》、Siciliano《Robotics》、高翔《视觉SLAM十四讲》<br/><strong>顶会/期刊：</strong>RSS、CoRL、ICRA、IROS、CVPR、IJRR、IEEE T-RO<br/><strong>必读论文：</strong><em>Diffusion Policy (RSS'23)</em>、<em>RT-2 / OpenVLA</em>、<em>π<sub>0</sub> (Physical Intelligence)</em>、<em>NVIDIA Cosmos &amp; GR00T N1/N2</em>、<em>Meta V-JEPA 2</em>、<em>DeepMind Genie 3</em>、<em>DreamerV3 (Nature'25)</em></td>
            <td>重点研读 <strong>Sim2Real Domain Randomization</strong> 与 <strong>Flow Matching / Diffusion Action Head</strong>，这两块是2026年具身智能校招与科研面试最高频考题。</td>
          </tr>
        </tbody>
      </table>

      <h2 class="teal" style="margin-top:1.8mm;">方向C：前沿大模型开发与多智能体研发和协作</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:13%;">平台维度</th>
            <th style="width:48%;">精选硬核资源（拒绝浅层套壳，直击核心引擎）</th>
            <th style="width:39%;">核心区分度构建（甩开初级调包侠）</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>GitHub 开源</strong></td>
            <td><strong>训练/RL：</strong><span class="mono">volcengine/verl</span>（字节开源RLHF/GRPO神框）、<span class="mono">OpenRLHF</span>、<span class="mono">hiyouga/LLaMA-Factory</span>、<span class="mono">NVIDIA/Megatron-LM</span><br/><strong>多智能体：</strong><span class="mono">modelcontextprotocol/servers</span>（MCP官方）、<span class="mono">google/A2A</span>、<span class="mono">langchain-ai/langgraph</span>、<span class="mono">All-Hands-AI/OpenHands</span>、<span class="mono">FoundationAgents/MetaGPT</span></td>
            <td><strong>核心分水岭：</strong>90%的人只停留在调API；你要重点研究 <em>verl</em> 中的 <strong>RLVR（可验证奖励强化学习，如GRPO）</strong>，以及 <em>OpenHands / LangGraph</em> 的沙盒执行、状态持久化与多Agent冲突消解协议。</td>
          </tr>
          <tr>
            <td><strong>B站 / YouTube</strong></td>
            <td><strong>Stanford CS224N / CS324 / CS336</strong>、<strong>Berkeley CS294-196 (LLM Agents MOOC)</strong>；<strong>YouTube：</strong>Andrej Karpathy、Yannic Kilcher、Anthropic Engineering官方频道；<strong>B站：</strong>台大李宏毅（生成式AI与Agent最新2025/26版）、王树森/张俊林/苏剑林(科学空间博客)</td>
            <td><strong>强烈推荐：</strong>精读苏剑林《科学空间》数学推导 + Berkeley LLM Agents MOOC，再结合Anthropic官方工程博客（<em>Building Effective Agents</em>），形成“底层训练+系统评测”双重视角。</td>
          </tr>
          <tr>
            <td><strong>书籍与顶会论文</strong></td>
            <td><strong>书：</strong>Chip Huyen《AI Engineering (O'Reilly 2025)》、Sebastian Raschka《Build a Large Language Model (From Scratch)》、Jurafsky《SLP3》<br/><strong>顶会：</strong>NeurIPS、ICML、ICLR、ACL、EMNLP、COLM<br/><strong>必读论文：</strong><em>Attention Is All You Need</em>、<em>Scaling Laws &amp; Chinchilla</em>、<em>DeepSeek-R1 (RL激发推理)</em>、<em>ReAct / Reflexion / Tree of Thoughts</em>、<em>SWE-bench &amp; SWE-agent</em>、<em>MCP &amp; Multi-Agent Collaboration Surveys (2025-26)</em></td>
            <td>建立<strong>Eval-Driven Development（评测驱动开发）</strong>思维：任何多智能体系统没有基准评测（Benchmark）和自动化轨迹归因，就是玩具；能设计高质量Reward Model和Verifier的工程师永远稀缺。</td>
          </tr>
        </tbody>
      </table>

      <div class="chart-wrap" style="margin-top:2mm; margin-bottom:0;">
        {c5}
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 10: CH3 PART 1 - TOP US UNIVERSITIES ====================
    h, f = page_chrome("CHAPTER 03", "美国顶尖大学及前沿研究生项目调研", 10)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 03 // GLOBAL ELITE GRADUATE PROGRAMS — UNITED STATES</span>
          <h1>美国前沿AI领域顶尖大学及对应研究生项目（MS / PhD）深度调研</h1>
        </div>
        <div class="tag">美国顶尖院校</div>
      </div>

      <p>美国在三大方向的学术原研密度仍稳居全球第一，尤其是<strong>“全奖PhD直博”</strong>与<strong>“强科研导向MS”</strong>是通往NVIDIA、OpenAI、Anthropic、DeepMind、Physical Intelligence及教职的最高效通道。南科大拥有全英文授课体系、高含金量海外教授推荐信网络与本科早进组传统，在美研申请中具备显著高于传统高校的辨识度。</p>

      <table class="compact">
        <thead>
          <tr>
            <th style="width:15%;">顶尖大学</th>
            <th style="width:23%;">核心对应研究生项目</th>
            <th style="width:20%;">三大方向王牌匹配</th>
            <th style="width:24%;">旗舰实验室与前沿方向</th>
            <th style="width:18%;">南科大申请策略</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Stanford<br/>斯坦福大学</strong></td>
            <td>CS (MS/PhD)<br/>EE (MS/PhD)<br/>ME Robotics Track</td>
            <td><span class="badge b-us">全能霸主</span><br/>A: 9.8 · B: 9.8 · C: 10</td>
            <td><strong>SAIL</strong>（Fei-Fei Li空间智能、Chelsea Finn/Karen Liu具身）、<strong>Scaling Intelligence / Hazy</strong>（Chris Ré系统与内存优化/FlashAttn诞生地）、HAI</td>
            <td>极难。PhD需顶会一作+强推；MSCS偏重全能高GPA(3.9+)+强科研，地处硅谷创业就业无敌。</td>
          </tr>
          <tr>
            <td><strong>MIT<br/>麻省理工学院</strong></td>
            <td>EECS (PhD直博为主)<br/>MechE Robotics<br/>AeroAstro Autonomy</td>
            <td><span class="badge b-us">硬核原研</span><br/>A: 9.7 · B: 9.9 · C: 9.5</td>
            <td><strong>CSAIL</strong>（Russ Tedrake控制与机器人、Pulkit Agrawal、Song Han韩松AI系统与量化压缩）、<strong>MTL</strong>（存算一体/AI芯片架构）</td>
            <td>EECS外部极少招纯MS，主申PhD。极其看重<strong>数学/物理底层深度+硬件系统原研</strong>，契合自动化尖子。</td>
          </tr>
          <tr>
            <td><strong>CMU<br/>卡内基梅隆</strong></td>
            <td><strong>RI</strong>: MSR / MRSD / PhD Robotics<br/><strong>LTI</strong>: MLT / MIIS<br/><strong>MLD</strong>: MSML / PhD<br/>ECE / MSCS</td>
            <td><span class="badge b-cn">物理AI世界第一</span><br/>A: 9.4 · B: 10 · C: 9.7</td>
            <td><strong>Robotics Institute (RI)</strong>（全球最大最全机器人学院，Deepak Pathak/Guanya Shi等）、<strong>Catalyst/Systems</strong>（陈天奇MLC/TVM）、LTI（Agent与评测）</td>
            <td><strong>南科大最友好神校之一！</strong>项目细分极多：科研冲<strong>MSR/MLT</strong>，硬核工程转具身冲<strong>MRSD</strong>，务必早套RI导师。</td>
          </tr>
          <tr>
            <td><strong>UC Berkeley<br/>加州伯克利</strong></td>
            <td>EECS (PhD / MS)<br/>MEng EECS (1年产业)<br/>ME Controls/Robotics</td>
            <td><span class="badge b-us">AI系统全球第一</span><br/>A: 9.9 · B: 9.7 · C: 9.8</td>
            <td><strong>Sky Computing Lab</strong>（Ion Stoica — vLLM/Ray/SGLang开源帝国）、<strong>BAIR</strong>（Sergey Levine/Pieter Abbeel/Ken Goldberg具身与RL）</td>
            <td>PhD竞争惨烈但极看重<strong>顶级开源项目贡献(vLLM/RL)</strong>；MEng适合预算充足、志在湾区大厂就业者。</td>
          </tr>
          <tr>
            <td><strong>UIUC<br/>伊利诺伊香槟</strong></td>
            <td>CS (MS Thesis / PhD)<br/>ECE (MS / PhD)<br/>CSL控制与系统</td>
            <td><span class="badge b-navy">体系结构与硬件重镇</span><br/>A: 9.5 · B: 8.8 · C: 8.6</td>
            <td><strong>CSL (Coordinated Science Lab)</strong>：全美顶尖计算机体系结构、GPU/CXL内存系统、控制理论与硬件加速重镇，NVIDIA/AMD核心人才库。</td>
            <td><strong>性价比极高的硬核名校！</strong>MS CS带全额TA/RA奖学金（几乎免学费），极偏爱自动化/EE/CS扎实工程背景。</td>
          </tr>
          <tr>
            <td><strong>Georgia Tech<br/>佐治亚理工</strong></td>
            <td><strong>MS Robotics</strong>（跨院系旗舰）<br/>MS CS / ECE / PhD</td>
            <td><span class="badge b-cn">机器人与系统强校</span><br/>A: 8.7 · B: 9.4 · C: 8.5</td>
            <td><strong>IRIM (机器人与智能机器研究所)</strong>、CRNCH（新型内存与异构计算中心）、VLSI与控制工程实力雄厚。</td>
            <td>学费亲民，<strong>MS Robotics</strong>与南科大自动化课程100%无缝衔接，录取友好度与北美就业ROI极高。</td>
          </tr>
          <tr>
            <td><strong>UCSD<br/>加州圣地亚哥</strong></td>
            <td>CSE / ECE (ISRC智能系统、机器人与控制Track)</td>
            <td><span class="badge b-cn">具身控制新贵</span><br/>A: 8.9 · B: 9.1 · C: 8.4</td>
            <td><strong>Contextual Robotics Institute</strong>（苏昊、王小龙等华裔大牛坐镇，已入选NVIDIA GR00T参考人形首批4大合作高校！）、计算机架构强。</td>
            <td>华人顶尖具身导师密集，非常认可南科大本科科研经历，是申请物理AI方向PhD与研究型MS的黄金梯队。</td>
          </tr>
          <tr>
            <td><strong>UW / Cornell /<br/>UMich / Caltech</strong></td>
            <td>UW Allen School PhD<br/>Cornell CS/ECE/Tech<br/>UMich Robotics MS/PhD</td>
            <td><span class="badge b-slate">垂直精锐梯队</span><br/>各具顶尖王牌</td>
            <td>UW（Dieter Fox/Ai2开放具身与LLM）、UMich（全美首个独立机器人系，自动驾驶与控制强）、Caltech（Aaron Ames控制理论与仿生控制）。</td>
            <td>UMich Robotics与Cornell ECE对自动化背景极友好；Caltech适合数理与控制理论极强的研究型人才。</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-top:2mm;">
        <div class="card card-accent-us">
          <h3>美国申请硬门槛与“PhD vs MS”财务账</h3>
          <p class="small"><strong>全奖PhD：</strong>免学费+$3.8万–$5.0万/年生活津贴，需<strong>GPA 3.75+、托福105+、至少1篇顶会一作/共一或顶级海外暑研强推</strong>（5-6年，回报上限最高）。<strong>自费研究型MS（如CMU MSR/MRSD、Stanford/UCSD/GT）：</strong>1.5-2年总花费约60-110万RMB，适合作为转博跳板或直接进入湾区大厂拿$20万+起薪回本。</p>
        </div>
        <div class="card card-accent-cn">
          <h3>南科大同学的隐蔽破冰通道：海外暑研（Summer Research）</h3>
          <p class="small">大三寒假（2027年11-12月）向上述美校实验室<strong>陶瓷申请大三暑期科研（2028夏）</strong>，或通过南科大导师的海外学术人脉内推。只要拿到1封美校大牛教授的强推信（Strong LoR），你在Top 10 PhD录取池中的胜率将提升3倍以上。</p>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 11: CH3 PART 2 - TOP KOREAN UNIVERSITIES & CHART 6 ====================
    h, f = page_chrome("CHAPTER 03", "韩国顶尖大学及美韩选校热力对比", 11)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">GLOBAL ELITE GRADUATE PROGRAMS — SOUTH KOREA &amp; COMPARATIVE MATRIX</span>
          <h1>韩国前沿AI与半导体顶尖大学项目调研 + 美韩实力热力矩阵</h1>
        </div>
        <div class="tag">韩国顶尖名校+对比</div>
      </div>

      <p>韩国高校是全球高性价比深造的“隐形冠军”：在<strong>AI内存/存算一体半导体（全球绝对前二）</strong>、<strong>工业与人形机器人</strong>领域具备世界级产学研深度，且头部理工名校（KAIST、POSTECH、SNU、SKKU）研究生阶段<strong>全英文授课比例极高、几乎全员覆盖学费减免+科研津贴（RA/BK21/GKS国家奖学金）</strong>，零家庭财务压力，同时可无缝跳板美国顶校PhD或三星/SK海力士/现代高薪研发岗。</p>

      <table class="compact">
        <thead>
          <tr>
            <th style="width:15%;">韩国顶尖名校</th>
            <th style="width:24%;">核心对应研究生项目（英授友好）</th>
            <th style="width:27%;">三大方向王牌实验室与产业绑定</th>
            <th style="width:34%;">资助体系与南科大申请要点</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>KAIST<br/>韩国科学技术院</strong><br/><span class="badge b-kr">韩版MIT</span></td>
            <td>• <strong>Kim Jaechul GSAI</strong>（金在哲AI研究生院）<br/>• <strong>AI Semiconductor GS</strong>（AI半导体研究生院）<br/>• <strong>KAIST–KIST AI Robotics</strong>联合硕博项目<br/>• EE / School of Computing / ME</td>
            <td><strong>方向A全球顶级：</strong>柳会俊(Yoo Hoi-jun)院士领衔AI半导体与PIM/内存计算；<strong>方向B：</strong>HUBO人形机器人团队、2026主办Physical AI Korea、与UIUC联合自治系统研究；<strong>方向C：</strong>GSAI近十年顶会论文量稳居亚洲前五。</td>
            <td><strong>国际生几乎全额免学费+月津贴</strong>（约100-180万韩元/月，覆盖生活）；全英文环境；每年春秋两季招生。<strong>强烈建议提前邮件套磁教授</strong>，南科大英文背景+控制/系统基础极受KAIST EE/GSAI青睐。</td>
          </tr>
          <tr>
            <td><strong>SNU<br/>首尔国立大学</strong><br/><span class="badge b-kr">韩国第一综合</span></td>
            <td>• <strong>IPAI</strong>（人工智能交叉学科研究生项目）<br/>• <strong>AI Semiconductor Engineering</strong>（AI半导体交叉项目）<br/>• ECE / CSE / Mechanical Eng.</td>
            <td><strong>全能顶配：</strong>SNU AI Institute汇聚全韩最强理论与系统师资；ECE系深度绑定SK海力士/三星HBM4与架构研发；机械/ECE机器人方向在双足步态、触觉灵巧手与视觉导航居全韩前列。</td>
            <td>提供GSFS/GKS政府全奖及实验室BK21资助；IPAI与ECE允许英文完成学位与论文，但校园日常融入建议掌握基础韩语；适合冲刺学术顶会或衔接首尔核心AI研究院(Naver/LG AI)。</td>
          </tr>
          <tr>
            <td><strong>POSTECH<br/>浦项工科大学</strong><br/><span class="badge b-kr">韩版Caltech</span></td>
            <td>• <strong>GSAI</strong>（人工智能研究生院）<br/>• Semiconductor Eng. / EE / CSE</td>
            <td>小而极精的精英研究型大学，师生比全韩最优；在计算机视觉、AI系统芯片、材料与智能制造自动化领域产出极高，与POSCO、三星电子保持高密度联合研发。</td>
            <td>对国际硕博生提供近乎100%学费全免+宿舍+高额RA津贴；科研氛围纯粹安静，极适合潜心发表ISCA/CVPR/ICRA顶会后申请美国顶级PhD或教职。</td>
          </tr>
          <tr>
            <td><strong>SKKU<br/>成均馆大学</strong><br/><span class="badge b-kr">三星直通车</span></td>
            <td>• <strong>Dept. of Semiconductor Systems Eng.</strong>（半导体系统工程）<br/>• <strong>Dept. of AI / AI System Eng.</strong></td>
            <td><strong>三星电子深度注资共建！</strong>水原自然科学校区紧邻三星半导体核心基地（华城/平泽/器兴），在HBM封装、DRAM架构、AI加速器与端侧AI系统拥有全韩最直接的产业产线资源。</td>
            <td>三星专项奖学金与实验室RA丰厚；若明确瞄准<strong>AI内存系统与半导体硬件架构</strong>赛道，SKKU是除KAIST外产业转化率最高的跳板之一。</td>
          </tr>
          <tr>
            <td><strong>Yonsei / KU /<br/>UNIST</strong></td>
            <td>• 延世大学 / 高丽大学 国家级AI研究生院 &amp; 系统半导体<br/>• UNIST AI / 半导体研究生院</td>
            <td>延世与高丽均入选韩国MSIT十大国家级AI研究生院，系统半导体分别深度绑定三星与SK海力士；UNIST（蔚山科技院）全英文授课，在机器人与AI半导体上成长极快。</td>
            <td>UNIST全英文+高奖学金覆盖，适合作为KAIST/POSTECH的稳妥梯度选项；延世/高丽地处首尔，对接LG AI、Upstage、SKT实习极为便利。</td>
          </tr>
        </tbody>
      </table>

      <div class="chart-wrap" style="margin-top:2.2mm; margin-bottom:0;">
        {c6}
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 12: CH4 PART 1 - SUSTECH ASYMMETRIC LEVERAGE ====================
    h, f = page_chrome("CHAPTER 04", "南科大自动化“小白”破局战略与杠杆", 12)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 04 // STRATEGIC PLAYBOOK FOR SUSTECH AUTOMATION STUDENTS</span>
          <h1>南科大自动化“小白”破局指南：盘活校内与深圳湾区双重杠杆</h1>
        </div>
        <div class="tag">南科大定制战略</div>
      </div>

      <div class="thesis-box amber">
        <strong>打破“小白自卑”的第一性认知：</strong>在大二觉得自己“什么都不会”是100%正常的——绝大多数本科生此时连完整的Linux工程都没写过。你真正的起跑线优势不在于现在会多少算法，而在于你手握<strong>全国罕见的三重制度与地缘红利</strong>：① <strong>南科大自动化与智能制造学院（AIM，原SDIM）</strong>的新工科系统培养与跨院系选课自由；② <strong>全英文科研环境+本科早进组导师制</strong>；③ <strong>走出校门15分钟即达全球最硬核的深圳南山具身智能与硬件硅谷</strong>。
      </div>

      <h2 class="blue">1. 必须立刻激活的四大“南科大专属不对称杠杆”</h2>
      <div class="grid-2">
        <div class="card card-accent-navy">
          <h3>杠杆一：打破院系墙，打造“自动化+CS/EE”双核课表</h3>
          <p class="small">南科大本科选课自由度极高。在完成AIM（创园1/9/10栋）控制理论、信号、传感器与智能制造核心课的基础上，<strong>大二下至大三务必跨系旁听或辅修计算机系(CSE)与电子系(EEE)核心硬课</strong>：选方向A必补<em>计算机体系结构、操作系统、并行计算</em>；选方向B必补<em>机器人学、强化学习、计算机视觉</em>；选方向C必补<em>深度学习、自然语言处理、分布式系统</em>。不要被“专业名称”框死能力边界！</p>
        </div>
        <div class="card card-accent-us">
          <h3>杠杆二：用“学术导师制”提前18个月进入前沿实验室</h3>
          <p class="small">传统名校本科生往往大三下才进组，而南科大教授普遍有强海外名校背景（MIT/Stanford/CMU/KAIST等）且极欢迎主动的本科生。<strong>行动公式：</strong>大二下开学前，浏览AIM（含段广仁院士全驱控制、智能机器人、模式识别团队）、CSE、MEE及斯发基斯研究院导师主页，挑出3位近两年在ICRA/RSS/NeurIPS/ISCA高产的青年PI（助理/副教授最缺靠谱干活的本科生），带着你复现好的1个GitHub小项目发精准套磁信！</p>
        </div>
        <div class="card card-accent-cn">
          <h3>杠杆三：收割“深圳南山15公里具身与硬科技产业圈”</h3>
          <p class="small">从南科大出发，半小时通勤圈覆盖<strong>大疆（DJI）、华为（2012实验室/昇腾/具身）、腾讯（Robotics X/混元）、优必选、逐际动力（LimX Dynamics）、众擎机器人、乐聚</strong>。其他城市学生只能靠线上投简历，你可以大三期间做<strong>日常科研/工程实习（每周2-3天）</strong>，直接接触百万元级人形真机与昇腾/GPU集群——这种真实物理闭环经历是美韩顶校招生官和大厂面试官眼中的降维打击！</p>
        </div>
        <div class="card card-accent-kr">
          <h3>杠杆四：全英文教学直通美韩顶校，规避国内无效内卷</h3>
          <p class="small">不要陷入无意义的“低质量竞赛刷分”或“背诵式考研内耗”。南科大全英文教材、英文PPT与国际学术氛围，让你具备<strong>直接阅读一手ArXiv论文、给GitHub国际开源社区提PR、以及大三暑期直申美韩顶校暑研</strong>的天然优势。保持GPA 3.7+（冲3.85+）就是最硬的通行证，让你同时手握“保研清北华五/本校直博”与“美韩Top 10全奖”双保险。</p>
        </div>
      </div>

      <h2 style="margin-top:3mm;">2. 三大前沿方向个人禀赋决策矩阵（大二下试错，大二暑期定主攻）</h2>
      <table>
        <thead>
          <tr>
            <th style="width:17%;">决策评估维度</th>
            <th style="width:27%;">选方向A：AI系统与内存架构</th>
            <th style="width:28%;">选方向B：物理AI与世界模型</th>
            <th style="width:28%;">选方向C：前沿大模型与多智能体</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>个人特质画像</strong></td>
            <td>享受啃C++/底层硬件/性能调优，看到吞吐量提升3倍有极致快感；偏理性沉稳。</td>
            <td>喜欢看代码驱动真实机械臂/机器人动起来，不排斥调硬件与仿真，软硬通吃。</td>
            <td>对认知推理、软件工程自动化与产品闭环极敏感，手速快、善于拆解复杂系统。</td>
          </tr>
          <tr>
            <td><strong>与自动化契合度</strong></td>
            <td><strong>★★★★☆</strong>（电路/数字逻辑/系统优化底座强，需重点补OS/体系结构/CUDA）</td>
            <td><strong>★★★★★（天选赛道！）</strong>（自控/动力学/传感器/嵌入式全线复用，护城河最深）</td>
            <td><strong>★★★☆☆</strong>（需补强NLP/分布式工程，但自动化“反馈闭环思维”极利好Agent评测）</td>
          </tr>
          <tr>
            <td><strong>竞争烈度与壁垒</strong></td>
            <td><strong>壁垒极高、内卷度最低</strong>（人才供需比0.15，越老越值钱，抗周期最强）</td>
            <td><strong>壁垒高、爆发力最强</strong>（2026-2032黄金窗口，深圳本地机会全国断层第一）</td>
            <td><strong>顶层天花板最高、底层最卷</strong>（必须直奔Post-Training RL或硬核Agent Infra）</td>
          </tr>
          <tr>
            <td><strong>最佳美韩升学匹配</strong></td>
            <td>UCB / UIUC / MIT / <strong>KAIST AI半导体</strong> / SKKU</td>
            <td><strong>CMU RI</strong> / Stanford / MIT / UCSD / GT / KAIST Robotics</td>
            <td>Stanford / UCB / CMU LTI / SNU IPAI / KAIST GSAI</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 13: CH4 PART 2 - 30-MONTH ROADMAP & CHART 7 ====================
    h, f = page_chrome("CHAPTER 04", "大二至大四30个月作战路线图", 13)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">EXECUTION ROADMAP // 30-MONTH TACTICAL MASTERPLAN (2027–2029)</span>
          <h1>从“自动化小白”到顶级Offer收割机：30个月分阶段作战路线图</h1>
        </div>
        <div class="tag">30个月作战图</div>
      </div>

      <p>宏大目标只有被拆解为<strong>可验收的学期交付物（Deliverables）</strong>才能落地。以下30个月路线图专为南科大自动化大二学生设计，采用<strong>“GPA保底线 + 开源建信用 + 科研冲高度 + 实习验成色”</strong>四线并行作战架构。</p>

      <div class="chart-wrap">
        {c7}
      </div>

      <h2 class="blue">分阶段“硬核交付物清单”（Checklist — 每个阶段必须留下不可磨灭的证据）</h2>
      <div class="grid-2">
        <div class="card card-accent-us" style="margin-bottom:2.5mm;">
          <h3>Phase 1：大二下（2027春）— 破冰打底与锁定导师</h3>
          <ul class="clean small">
            <li><strong>课业防线：</strong>稳住数理与自控核心课，GPA守住3.7+（冲3.85）；旁听1门CS核心课（OS或深度学习）。</li>
            <li><strong>工程破冰：</strong>完成MIT Missing Semester + 手撕1个完整PyTorch项目（如Karpathy nanoGPT 或 LeRobot仿真抓握），规范上传GitHub（写英文README与消融图表）。</li>
            <li><strong>科研进组：</strong>期中前完成南科大校内实验室面试并正式进组，每周投入10-15小时，先从帮师兄跑通Baseline代码和清洗数据做起，建立绝对靠谱的口碑。</li>
          </ul>
        </div>
        <div class="card card-accent-cn" style="margin-bottom:2.5mm;">
          <h3>Phase 2：大二暑期（2027夏）— 方向定型与语言通关</h3>
          <ul class="clean small">
            <li><strong>单点穿透：</strong>从三大方向中正式锁定1个主攻方向+1个辅助方向（推荐组合：<em>物理AI+系统加速</em> 或 <em>AI内存+推理引擎</em>）。</li>
            <li><strong>语言一次性斩断：</strong>集中6-8周考出<strong>托福105+（口语23+）</strong>，避免大三申请季被英语拖垮科研节奏；如需申美校部分项目可顺手解决GRE 325+。</li>
            <li><strong>硬核代码复现：</strong>独立复现2篇2025-2026年顶会核心论文（如FlashAttention简化版 / Diffusion Policy / GRPO训练流程），撰写2篇深度英文技术博客。</li>
          </ul>
        </div>
        <div class="card card-accent-kr">
          <h3>Phase 3：大三全年（2027秋–2028夏）— 决胜跃迁年</h3>
          <ul class="clean small">
            <li><strong>科研出活（核心分水岭）：</strong>在校内课题组主导一个独立创新模块，大三下前冲刺投稿<strong>顶会一作或共同一作</strong>（方向A冲ISCA/MLSys/OSDI；方向B冲ICRA/CoRL/RSS；方向C冲NeurIPS/ICLR/ACL）。</li>
            <li><strong>顶级开源/实习二选一（最好兼得）：</strong>向vLLM/SGLang/IsaacLab/OpenHands等知名开源库提交被合并的PR；并利用深圳地理优势拿下<strong>大疆/华为2012/腾讯Robotics X/逐际动力</strong>日常实习，或大三暑期赴<strong>CMU/UCSD/KAIST/SNU</strong>参加海外暑研！</li>
          </ul>
        </div>
        <div class="card card-accent-navy">
          <h3>Phase 4：大四冲刺（2028秋–2029夏）— 价值变现与收割</h3>
          <ul class="clean small">
            <li><strong>多线稳赢布局：</strong>大四上9月先拿国内保研/直博保底资格（或大厂秋招SP算法/Infra岗）；10-12月集中投递美国（PhD/MSR）与韩国（KAIST/SNU/POSTECH全奖）项目。</li>
            <li><strong>打造“降维打击”个人主页：</strong>用GitHub Pages搭建极简英文个人学术主页（Portfolio），首页置顶：<em>1-2篇顶会论文/ArXiv预印本 + 3个可运行Demo视频/代码库 + 顶企实习成果量化指标（如吞吐+40%、成功率+22%）</em>。</li>
          </ul>
        </div>
      </div>

      <div class="card-dark" style="margin-top:2.8mm;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <div style="font-size:9.2pt; font-weight:700; color:#F59E0B;">★ 高手避坑铁律（绝不把大好青春浪费在三大“伪努力”陷阱上）</div>
          <div class="mono" style="font-size:7.5pt; color:#94A3B8;">ANTI-PATTERNS</div>
        </div>
        <p class="small" style="margin:1.5mm 0 0 0;"><strong>① 收藏夹屯课病：</strong>收藏100G网盘教程却不敲一行代码，记住“看懂=0，跑通+改写=1”；<strong>② 盲目刷水赛/水专利：</strong>顶校教授和大厂架构师一眼识别含金量，1个被合并的vLLM PR或1篇扎实顶会论文完胜10个水奖；<strong>③ 完美主义拖延症：</strong>不要等“学完所有数学再进实验室”，AI时代最快的学习方式是<strong>问题驱动的按需学习（Just-in-Time Learning）</strong>。</p>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 14: CH4 PART 3 - LONG-TERM MOTIVATION & CHART 8 ====================
    h, f = page_chrome("CHAPTER 04", "长期主义工程学：保持前进向上的澎湃动力", 14)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">PSYCHOLOGY AS SYSTEMS ENGINEERING // ANTI-FRAGILE DRIVE</span>
          <h1>长期主义工程学：如何持续保持前进向上的澎湃动力</h1>
        </div>
        <div class="tag">内驱力闭环系统</div>
      </div>

      <p>绝大多数立志冲向AI前沿的本科生，最终并不是败给智商，而是败给<strong>大二大三期间的“剧烈自我怀疑、FOMO信息焦虑、以及漫长无反馈期的动力枯竭”</strong>。作为自动化专业学生，你不该用廉价的鸡汤激励自己，而应该用你最熟悉的<strong>控制论与系统工程思维</strong>，把“个人成长与内驱力”设计成一个<strong>抗干扰、低超调、自激励的闭环系统</strong>。</p>

      <div class="chart-wrap">
        {c8}
      </div>

      <h2 class="blue">构建“永不熄火”个人推进器的五大工程协议（Protocols）</h2>
      <div class="grid-2">
        <div class="card card-accent-us" style="margin-bottom:2.2mm;">
          <h3>协议 01：把宏大目标拆成“微交付（Micro-Shipping）”正反馈</h3>
          <p class="small">大脑是多巴胺驱动的强化学习系统，如果奖励信号要等3年后的“拿到MIT Offer”才到来，你必然在半路Reward Hacking（刷手机逃避）。<strong>解法：</strong>强制设定<strong>“每周五晚可验证交付”</strong>——哪怕只是调通一个CUDA核函数、让仿真机器人多走稳2秒、或写清一篇800字论文拆解笔记。用高频的“我又攻克了一个真实问题”的微小胜利，喂养持续向上的内生多巴胺。</p>
        </div>
        <div class="card card-accent-cn" style="margin-bottom:2.2mm;">
          <h3>协议 02：重塑“误差认知”——把焦虑改写为梯度信号</h3>
          <p class="small">在控制论里，误差 <span class="mono">e(t) = r(t) − y(t)</span> 从来不是用来羞辱系统的，而是驱动系统收敛的唯一信号。当你看到同龄人发了NeurIPS、或者AI又发布了新模型而感到窒息时，立刻提醒自己：<strong>“情绪是噪声，差距是梯度。”</strong>停止横向攀比（和别人比只会激发防御与自卑），只做纵向对比——只要今天的你比两周前的你多理解了一个底层原理、多跑通了一个实验，系统就在稳定收敛！</p>
        </div>
        <div class="card card-accent-kr" style="margin-bottom:2.2mm;">
          <h3>协议 03：建立“低通滤波器”，暴力砍掉FOMO信息噪音</h3>
          <p class="small">2026年每天有上百篇AI新闻和营销号在贩卖“某某技术颠覆一切、不学就淘汰”的焦虑。真正决定十年胜负的底层知识（数学、体系结构、控制论、系统工程）演进极慢。<strong>实操纪律：</strong>取消关注90%的焦虑型自媒体，每周只在周日上午花1.5小时集中浏览一手信源（ArXiv精选、HuggingFace Daily Papers、SemiAnalysis、顶会Best Paper），其余时间进入<strong>“深度构建屏蔽态”</strong>。</p>
        </div>
        <div class="card card-accent-navy" style="margin-bottom:2.2mm;">
          <h3>协议 04：身份跃迁——从“做题家”切换为“系统构建者”</h3>
          <p class="small">高中留下的最大后遗症是“等待标准答案和打分”。一旦进入前沿无人区，没有标准答案，做题家就会陷入迷茫。请从今天起更换底层操作系统：<strong>你不是来“应付课程考试”的，你是来“制造能改变物理或数字世界的硬核系统”的建造者（Builder）</strong>。找2-3位同样硬核、有野心的南科大同学组成“每周代码与论文复盘小组”，环境能量场比个人意志力强大十倍。</p>
        </div>
      </div>

      <div class="card" style="background:#0B132B; color:#FFFFFF; padding:3mm 4mm; margin-top:1mm;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:1.2mm;">
          <span style="font-weight:800; font-size:9.6pt; color:#38BDF8;">协议 05：敬畏“生物硬件底盘”——精力管理决定长期上限</span>
          <span class="mono" style="font-size:7.5pt; color:#FDBA74;">ENERGY BUDGET &gt; TIME MANAGEMENT</span>
        </div>
        <p class="small" style="color:#CBD5E1; margin:0;">熬夜爆肝是极低效的“伪勤奋”，会直接摧毁前额叶皮层的复杂推理与抗压能力。真正走得最远的技术大佬几乎都有铁血的体能习惯：<strong>① 保证每晚7.5小时高质量睡眠</strong>（深度睡眠是大脑固化复杂算法与数学直觉的关键期）；<strong>② 每周3-4次40分钟有氧/力量训练</strong>（南科大校园依山傍水，跑步与健身是最廉价的抗抑郁和脑力扩容剂）；<strong>③ 刻意留白与周期性恢复</strong>（每冲刺6周彻底放空1天，防止系统过热烧毁）。<strong>持久的进取精神，本质是清醒克制的节奏感。</strong></p>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 15: CH5 PART 1 - FUTURE WORLD SHIFTS ====================
    h, f = page_chrome("CHAPTER 05", "2026–2035未来世界五大深刻变革", 15)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CHAPTER 05 // MACRO FORESIGHT 2026–2035 — STRUCTURAL SHIFTS</span>
          <h1>未来世界推演（2026–2035）：正在发生的五大深刻文明级变革</h1>
        </div>
        <div class="tag">十年范式预判</div>
      </div>

      <p>站在2026年末回望，人类已经跨过了“AI能否理解语言”的门槛；展望未来十年（2026–2035），AI将从屏幕里的对话框彻底溢出，成为重构全球生产力、地缘博弈、科研范式与个人命运的<strong>基础物理与数字重力</strong>。以下五大结构性变革正在加速成型：</p>

      <div class="card card-accent-us" style="margin-bottom:2.8mm;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <h3 style="margin:0; color:#1D4ED8;">变革 01 // 智能边际成本趋近于零，Token成为继电力之后的“第二通用能源”</h3>
          <span class="badge b-us">ECONOMICS</span>
        </div>
        <p class="small" style="margin:1.5mm 0 0 0;">正如19世纪电力普及重构了所有工厂布局，随着开源前沿模型与极致推理优化（FP4/稀疏MoE/PD分离）持续压低成本，<strong>“每秒可调用的高质量推理Token量（Tokens/s per Watt）”</strong>将成为衡量国家、企业乃至个人生产力的核心指标。软件开发、法律检索、财报分析、基础翻译等“纯脑力套利型职业”将发生剧烈通缩；价值将疯狂向<strong>“能够驾驭海量Token去解决复杂现实问题”</strong>的顶层设计者集中。</p>
      </div>

      <div class="card card-accent-cn" style="margin-bottom:2.8mm;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <h3 style="margin:0; color:#D95D24;">变革 02 // “硅基劳动力”正式进入GDP主循环：数字世界多智能体 × 物理世界具身机器人</h3>
          <span class="badge b-cn">LABOR SHIFT</span>
        </div>
        <p class="small" style="margin:1.5mm 0 0 0;">过去300年经济增长受制于“人类人口数量×工时”；2026–2035年，<strong>白领端的多智能体军团（Agentic Workforce）</strong>与<strong>蓝领端的人形/特种机器人（Physical AI）</strong>将打破这一铁律。在中、韩、美共同面临老龄化与制造业人力短缺的背景下，未来工厂、物流、养老、矿山与危险作业将大规模涌现“1名人类工程师协同调度50台机器人与200个软件Agent”的新型组织形态，<strong>个人杠杆率将放大100倍</strong>。</p>
      </div>

      <div class="card card-accent-kr" style="margin-bottom:2.8mm;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <h3 style="margin:0; color:#0F766E;">变革 03 // 算力尽头是物理法则：“内存墙、能源墙、热管理墙”决定大国科技天花板</h3>
          <span class="badge b-kr">HARD PHYSICS</span>
        </div>
        <p class="small" style="margin:1.5mm 0 0 0;">算法可以几个月内在全球开源扩散，但<strong>先进封装、HBM4+/存算一体晶圆产线、千兆瓦级清洁电力（核电/SMR/储能）、高压直流供电与两相浸没液冷</strong>无法靠几行代码跨越。未来十年，AI竞争将空前回归“硬物理与硬制造”——电子、微电子、自动化、热能与材料等传统硬工科与AI的交叉领域，将迎来半个世纪以来最大的价值重估！</p>
      </div>

      <div class="card card-accent-navy" style="margin-bottom:2.8mm;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <h3 style="margin:0; color:#0B132B;">变革 04 // 科研范式工业化：从“人类试错”迈向“AI Scientist + 自主湿实验室”闭环</h3>
          <span class="badge b-navy">SCIENCE 2.0</span>
        </div>
        <p class="small" style="margin:1.5mm 0 0 0;">结合长程推理大模型、世界模型物理仿真与高精度机械臂实验台，新材料发现（固态电池、高温超导、新型光刻胶）、生物医药分子筛选与芯片EDA自动设计正进入<strong>7×24小时“假说生成 → 机器人自动做实验 → 传感器反馈修正”</strong>的自我迭代飞轮。未来十年的科学突破速度，可能超过过去五十年的总和。</p>
      </div>

      <div class="card" style="border-top:3px solid #6D28D9; margin-bottom:2.5mm;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <h3 style="margin:0; color:#6D28D9;">变革 05 // 个体护城河重构：“记忆与执行”贬值，“品味、问题定义与系统闭环力”暴涨</h3>
          <span class="badge" style="background:#6D28D9;">HUMAN MOAT</span>
        </div>
        <p class="small" style="margin:1.5mm 0 0 0;">工业时代教育培养的是“高精度标准化执行零件”，而这恰好是AI最先彻底接管的部分。2030年后的超级个体与核心技术领袖，其稀缺价值体现在三点：<strong>① 提出正确且高价值问题的战略品味（Taste &amp; Problem Framing）；② 跨越软件算法、硬件物理与商业约束的全局系统架构力；③ 在充满不确定性的真实世界中承担责任、完成端到端交付的勇气与执行力。</strong></p>
      </div>

      <div class="thesis-box" style="margin-top:1.5mm;">
        <strong>战略启示：</strong>对于2026年正值大二的你来说，最危险的不是“AI抢走工作”，而是<strong>依然用2015年的旧地图（背八股、刷标准化题库、满足于单一螺丝钉技能）去航行2030年的新大陆</strong>。主动站在物理世界与数字智能的交汇点上，时代浪潮将成为你的顺风，而非阻力。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 16: CH5 PART 2 - BLUE OCEANS, CHART 9 & MANIFESTO ====================
    h, f = page_chrome("CHAPTER 05", "未来十年五大高壁垒产业蓝海与结语", 16)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">BLUE OCEAN FORECAST // 2026–2035 HIGH-MOAT OPPORTUNITIES</span>
          <h1>未来十年五大高壁垒产业蓝海预测与战略结语</h1>
        </div>
        <div class="tag">蓝海机会与结语</div>
      </div>

      <div class="chart-wrap" style="margin-top:0;">
        {c9}
      </div>

      <h2 class="blue" style="margin-top:1.5mm;">2026–2035 五大高附加值产业蓝海精要拆解</h2>
      <table>
        <thead>
          <tr>
            <th style="width:19%;">蓝海赛道</th>
            <th style="width:13%;">爆发窗口/TAM</th>
            <th style="width:38%;">核心技术壁垒与高价值痛点</th>
            <th style="width:30%;">自动化/AI交叉人才切入机会</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>① 存算一体与<br/>AI记忆架构</strong></td>
            <td><span class="mono">2027–2029</span><br/><strong>~$350B</strong></td>
            <td>HBM4+/定制Base Die、CXL池化内存网、光子互连，以及软件侧支持千万Token永不遗忘的<strong>分级AI长程语义记忆底座</strong>。</td>
            <td>异构内存调度、KV Cache存储引擎、近存计算架构、底层算子与硬件协同设计。</td>
          </tr>
          <tr>
            <td><strong>② 工业与特种<br/>物理AI闭环</strong></td>
            <td><span class="mono">2028–2032</span><br/><strong>~$600B</strong></td>
            <td>超越“表演型人形”，攻克<strong>高自由度触觉灵巧手、复杂非结构化环境泛化操作、及高保真物理世界模型合成数据工厂</strong>。</td>
            <td><strong>南科大自动化主场！</strong>Sim2Real运控、多模态触觉感知、VLA端侧部署、具身数据闭环系统。</td>
          </tr>
          <tr>
            <td><strong>③ 企业级Agentic OS<br/>与可验证推理</strong></td>
            <td><span class="mono">2026–2028</span><br/><strong>~$480B</strong></td>
            <td>当企业部署数千个Agent时，最大瓶颈不是“生成”而是<strong>安全沙盒、权限审计、形式化验证、多Agent死锁仲裁与成本路由</strong>。</td>
            <td>分布式Agent编排内核、自动化Eval/Verifier框架、高可靠工业/金融流程Agent架构。</td>
          </tr>
          <tr>
            <td><strong>④ AI能源基础设施<br/>与极限热管理</strong></td>
            <td><span class="mono">2027–2031</span><br/><strong>~$420B</strong></td>
            <td>单机柜功耗冲破150kW–1MW，引爆微通道芯片级液冷、800V HVDC供电架构、智能电网动态调度与小型模块化核电(SMR)。</td>
            <td>智能热流体控制、数据中心能源AI预测调度算法、机电液一体化精密温控系统。</td>
          </tr>
          <tr>
            <td><strong>⑤ AI4S自主湿实验室<br/>与生物/材料制造</strong></td>
            <td><span class="mono">2029–2034</span><br/><strong>~$320B</strong></td>
            <td>用“科学大模型+高精度自动化实验机器人”闭环研发下一代半导体光刻材料、固态电解质与合成生物制剂，毛利极高。</td>
            <td>高精度微操作机械臂控制、实验规划贝叶斯优化/RL算法、多传感器闭环实验室系统。</td>
          </tr>
        </tbody>
      </table>

      <div class="card-dark" style="margin-top:3mm; padding:4.2mm 5mm; border-left:4px solid #D95D24;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:2mm;">
          <div style="font-size:11pt; font-weight:900; color:#FFFFFF; letter-spacing:0.02em;">战略结语：写给2026年的南方科技大学自动化青年</div>
          <div class="mono" style="font-size:7.5pt; color:#FDBA74;">BUILD THE FUTURE // STAY RATIONAL &amp; RELENTLESS</div>
        </div>
        <p style="font-family:'Noto Serif CJK SC', serif; font-size:8.8pt; color:#E2E8F0; line-height:1.65; margin:0;">
          每一代工程师都有属于自己的大航海时代。二十年前是互联网，十年前是移动浪潮，而当你站在2026年的深圳南山、手握南方科技大学自动化专业这张入场券时，你正亲历人类历史上最壮阔的<strong>“智能与物理世界大合流”</strong>。不要为当下的“小白起点”而怯懦，所有顶尖学者与硬核架构师都曾从第一行报错的C++代码、第一个发散的PID控制器和第一篇读不懂的英文论文起步。保持绝对的<strong>理性</strong>——看穿泡沫、押注底层硬壁垒；保持冷静的<strong>进取</strong>——用控制论思维管理好每一周的微交付与精力复利。未来十年，世界不需要更多被动的算法消费者，它正在等待能够<strong>驾驭内存墙、赋予机器物理灵魂、编排硅基军团的系统定义者</strong>。去写代码，去进实验室，去触摸真实的机器与芯片——<strong>成为定义下一个时代的那一代人。</strong>
        </p>
      </div>
      {f}
    </section>
    """)

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>AI时代大国竞合与个体跃迁：中美韩前沿产业、顶级深造与南科大自动化成长战略白皮书（2026–2035）</title>
<style>
{CSS}
</style>
</head>
<body>
{''.join(pages)}
</body>
</html>
"""
    return html


def main():
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    html = build_html()
    OUT_HTML.write_text(html, encoding="utf-8")
    print(f"[OK] Wrote HTML ({len(html):,} bytes) -> {OUT_HTML}")

    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path="/usr/bin/google-chrome",
            args=["--no-sandbox", "--disable-gpu", "--font-render-hinting=none"]
        )
        # Viewport sized cleanly to A4 at 96dpi (794 x 1123 px) for crisp preview screenshots
        page = browser.new_page(viewport={"width": 794, "height": 1123}, device_scale_factor=1.5)
        page.goto(f"file://{OUT_HTML}", wait_until="networkidle")
        page.wait_for_timeout(400)

        # Check overflow on every .page element!
        overflow_report = page.evaluate("""() => {
            const pages = Array.from(document.querySelectorAll('.page'));
            return pages.map((el, idx) => ({
                page: idx + 1,
                clientHeight: el.clientHeight,
                scrollHeight: el.scrollHeight,
                overflowPx: el.scrollHeight - el.clientHeight
            }));
        }""")
        print("=== PAGE OVERFLOW AUDIT ===")
        for item in overflow_report:
            status = "OK" if item["overflowPx"] <= 1 else f"OVERFLOW +{item['overflowPx']}px!"
            print(f"  Page {item['page']:02d}: scroll={item['scrollHeight']} / client={item['clientHeight']} -> {status}")

        # Export final A4 PDF
        page.pdf(
            path=str(OUT_PDF),
            format="A4",
            print_background=True,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
            prefer_css_page_size=True,
        )
        print(f"[OK] Generated PDF -> {OUT_PDF} ({OUT_PDF.stat().st_size:,} bytes)")

        # Render per-page PNG screenshots for visual QA
        page_locs = page.locator(".page")
        count = page_locs.count()
        for i in range(count):
            png_path = PREVIEW_DIR / f"page_{i+1:02d}.png"
            page_locs.nth(i).screenshot(path=str(png_path))
        print(f"[OK] Rendered {count} preview PNGs in {PREVIEW_DIR}")

        browser.close()


if __name__ == "__main__":
    main()
