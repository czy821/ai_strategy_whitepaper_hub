# -*- coding: utf-8 -*-
"""
Build script for Path B PDF:
南科大自动化大二成长规划（路径B）：物理AI与世界模型前沿算法与十年科研职业蓝图（2026–2035）
10-page A4 zero-overflow publication-grade PDF.
"""
from pathlib import Path
from styles import get_css
import charts_common as ch
from pdf_compiler import AUDIT_SCRIPT, compile_html_to_pdf

ROOT = Path(__file__).resolve().parent
OUT_HTML = ROOT / "path_b_world_models.html"
OUT_PDF = Path("/home/antigravity/南科大自动化大二成长规划_路径B_物理AI与世界模型前沿算法版_2026.pdf")


def chrome(sec: str, name: str, pg: int, total: int = 10) -> tuple[str, str]:
    h = f"""
    <div class="page-header">
      <div class="ph-left">{sec} // {name}</div>
      <div class="ph-right">路径B · 物理AI与世界模型前沿算法成长规划（南科大AIM大二定制版）</div>
    </div>
    """
    f = f"""
    <div class="page-footer">
      <div>SUSTECH AIM SOPHOMORE PLAYBOOK · PATH B (PHYSICAL AI &amp; WORLD MODELS RESEARCH) · 2026–2035</div>
      <div class="pf-num">P.{pg:02d} / {total:02d}</div>
    </div>
    """
    return h, f


def build_html() -> str:
    css = get_css("path_b")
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
          <div>PERSONALIZED GROWTH &amp; CAREER BLUEPRINT // PATH B — PHYSICAL AI &amp; WORLD MODELS</div>
          <div class="cover-pill">路径B · 世界模型与前沿算法版</div>
        </div>

        <div class="cover-hero">
          <div class="cover-kicker">WORLD MODELS (JEPA/COSMOS) · VLA FOUNDATIONS · GPU PHYSICS SIM · ELITE PHD</div>
          <h1 class="cover-title">
            南科大自动化大二小白<br/>
            <span class="hl">物理AI与世界模型前沿算法</span><br/>
            自我发展计划与十年科研职业规划
          </h1>
          <p class="cover-subtitle">
            基于《物理AI与世界模型领域产业、薪资、名校与自学全景白皮书（2026–2035）》深度定制——为处于起步期的南方科技大学自动化（AIM）大二同学，打造从零基础到顶会一作/世界模型核心研究员的系统自学路径、L1→L4阶梯科研项目与全球12大名校/高薪独角兽十年跃迁蓝图。
          </p>

          <div class="cover-persona">
            <div>
              <div class="lbl">TARGET PERSONA // 定制画像</div>
              <div class="val">南方科技大学 自动化与智能制造学院 (AIM) · 本科大二起步期</div>
            </div>
            <div>
              <div class="lbl">CORE IDENTITY // 终极标签</div>
              <div class="val">“控制动力学直觉 × 世界模型(JEPA/WAM) × 可微仿真”科研科学家</div>
            </div>
          </div>

          <div class="cover-pillars">
            <div class="cover-pillar violet">
              <div class="num">MODULE 01 // 科学自学圣经</div>
              <div class="ttl">名校神课 × 顶会论文 × 开源树</div>
              <div class="desc">严格按“MIT 6.8200→NYU DL→CS285/CS224R→DreamerV3/TD-MPC2/VLA”编排，配套“1+1+1”周循环。</div>
            </div>
            <div class="cover-pillar">
              <div class="num">MODULE 02 // L1→L4 科研项目</div>
              <div class="ttl">零真机起步到合成数据引擎</div>
              <div class="desc">从Genesis×MJX Sim2Sim基准出发，逐级跃升至TD-MPC2隐空间规划、SO-ARM100微调与Cosmos数据闭环。</div>
            </div>
            <div class="cover-pillar teal">
              <div class="num">MODULE 03 // 十年科研与薪酬</div>
              <div class="ttl">全球12大实验室 × 通用大脑溢价</div>
              <div class="desc">精准套磁Stanford/Berkeley/CMU/MIT/NYU/ETH/KAIST/清北，瞄准PI/Skild/NVIDIA/银河通用高股权回报。</div>
            </div>
          </div>
        </div>

        <div class="cover-bottom">
          <div class="cover-stats">
            <div class="cover-stat"><div class="v">30个月</div><div class="l">大二→大四科研跃迁</div></div>
            <div class="cover-stat"><div class="v">L1→L4</div><div class="l">四阶顶会级实战梯队</div></div>
            <div class="cover-stat"><div class="v">$20B+</div><div class="l">通用大脑独角兽估值</div></div>
            <div class="cover-stat"><div class="v">12大</div><div class="l">全球顶尖目标实验室</div></div>
          </div>
          <div class="cover-sign">
            <div><strong style="color:#FFFFFF;">姐妹篇对照：</strong>详见 P.10 路径B vs 路径A 全景对比</div>
            <div>定制基线：2026年11月 · 理性、实证、直通顶会</div>
          </div>
        </div>
      </div>
    </section>
    """)

    # ==================== PAGE 2: DIAGNOSTIC & 30-MONTH GANTT ====================
    h, f = chrome("PART 01", "大二小白起步诊断与30个月科研跃迁总控", 2)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">DIAGNOSTIC &amp; MASTER TIMELINE // WHY AUTOMATION + WORLD MODELS BEATS PURE CS</span>
          <h1>起步诊断：为什么南科大AIM大二小白切入“世界模型与物理AI”具备非对称优势？</h1>
        </div>
        <div class="tag">全局科研路线</div>
      </div>

      <div class="thesis-box violet">
        <strong>给大二小白的战略破局视角：</strong>2026年全球AI前沿正从“纯文本大模型”跃迁至<strong>“物理AI与世界模型（s<sub>t+1</sub> = f(s<sub>t</sub>, a<sub>t</sub>)）”</strong>，催生出估值$14B–$39B的通用大脑独角兽（Figure/PI/Skild/World Labs/AMI Labs）。纯CS申请者高度内卷，美国顶尖机器人导师最头疼的是学生“只会调PyTorch却连SE(3)变换、惯量矩阵与PD增益都不会”。而南科大AIM学生只要用自动化控制底座叠加<strong>CS285 + GPU仿真 + 世界模型复现</strong>，在套磁顶校PhD与高薪算法岗时可直接实现降维打击！
      </div>

      <div class="grid-4" style="margin:1.8mm 0 2mm 0;">
        <div class="kpi-box violet">
          <div class="kpi-val">$14B–$39B</div>
          <div class="kpi-lbl">美系大脑独角兽估值</div>
          <div class="kpi-sub">Figure($39B)、PI(冲$20B)、Skild($14B)、AMD拟$8.2B收购World Labs。</div>
        </div>
        <div class="kpi-box">
          <div class="kpi-val">$28–56万</div>
          <div class="kpi-lbl">美系WAM/VLA资深总包</div>
          <div class="kpi-sub">较普通SWE溢价25–45%，头部叠加高倍股权与RSU复利。</div>
        </div>
        <div class="kpi-box amber">
          <div class="kpi-val">25–100万+</div>
          <div class="kpi-lbl">国内具身校招爆发</div>
          <div class="kpi-sub">宇树/智元/银河通用常规硕博25–45万，顶博/领航破百万。</div>
        </div>
        <div class="kpi-box teal">
          <div class="kpi-val">12大名校</div>
          <div class="kpi-lbl">美欧韩中顶尖实验室</div>
          <div class="kpi-sub">Stanford/Berkeley/CMU/MIT/NYU/ETH/MPI/KAIST/清北全覆盖。</div>
        </div>
      </div>

      <div class="chart-wrap">
        {ch.svg_gantt_path_b()}
      </div>

      <h2 class="blue">本成长规划全书导航（10页精要结构）</h2>
      <div class="card" style="padding:1.4mm 3.5mm;">
        <div class="toc-item">
          <div class="toc-num">P.03</div>
          <div><div class="toc-title">南科大AIM专属校内杠杆：黄金跨系成绩单、大二进组科研策略与控制论负反馈自我管理系统</div></div>
          <div class="toc-pg">校内破局</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">P.04–05</div>
          <div><div class="toc-title">科学系统自学圣经：L0→L3算法技能树、全球神课教材、10篇顶会论文、GitHub靶场与避坑清单</div></div>
          <div class="toc-pg">自学圣经</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">P.06–07</div>
          <div><div class="toc-title">值得认真钻研的四大阶梯项目（L1→L4）：从Genesis×MJX零真机起步到TD-MPC2、SO-ARM100与Cosmos数据引擎</div></div>
          <div class="toc-pg">核心项目</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">P.08–09</div>
          <div><div class="toc-title">2026–2035未来生涯发展规划：全球12大名校升学决策树、英文套磁模板、全球薪酬PPP与风险对冲</div></div>
          <div class="toc-pg">生涯蓝图</div>
        </div>
        <div class="toc-item" style="border-bottom:none;">
          <div class="toc-num">P.10</div>
          <div><div class="toc-title">路径B vs 路径A 全景对比（六维雷达图 + 相同点/不同点对照 + 大二共享底座动态分流协议）</div></div>
          <div class="toc-pg">双轨对比</div>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 3: SUSTECH AIM PLAYBOOK & FEEDBACK SYSTEM ====================
    h, f = chrome("PART 02", "南科大AIM黄金课表、进组科研与负反馈管理", 3)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">SUSTECH AIM RESEARCH PLAYBOOK // TRANSCRIPT DESIGN, LAB ENTRY &amp; CYBERNETIC EXECUTION</span>
          <h1>南科大AIM专属科研杠杆：锻造“控制×AI”黄金成绩单与防焦虑执行系统</h1>
        </div>
        <div class="tag">校内杠杆与心法</div>
      </div>

      <h2 class="blue">1. “AIM控制 + CSE算法 + 数学优化”黄金跨系选课表（目标 GPA ≥ 3.80/4.0）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:15%;">时间学期</th>
            <th style="width:29%;">AIM 本院核心（建立物理直觉）</th>
            <th style="width:31%;">CSE / 数学 必抢跨系硬课（直通AI顶会）</th>
            <th style="width:25%;">本学期核心科研交付</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>大二下<br/>(2027春)</strong></td>
            <td>自动控制原理、信号与系统、概率论与数理统计</td>
            <td><strong>CSE</strong> 数据结构与算法、机器学习导论；强化线性代数与矩阵微积分</td>
            <td>学完L0–L1基础 + 跑通 <strong>L1 Genesis×MJX Sim2Sim</strong> + 进校内实验室</td>
          </tr>
          <tr>
            <td><strong>大三上<br/>(2027秋)</strong></td>
            <td>现代控制理论、最优化方法（凸优化核心）、机电建模</td>
            <td><strong>CSE</strong> 深度学习、计算机视觉（3D视觉/表征学习）；<strong>MEE</strong> 机器人学</td>
            <td>刷完CS285作业 + 完成 <strong>L2 TD-MPC2隐空间规划</strong> + 启动海外暑研套磁</td>
          </tr>
          <tr>
            <td><strong>大三下<br/>(2028春)</strong></td>
            <td>非线性控制、智能系统专题、综合实验</td>
            <td><strong>CSE</strong> 深度强化学习、大模型/生成式模型专题</td>
            <td>完成 <strong>L3 SO-ARM100+OpenVLA微调</strong> + 投出第一篇CoRL/ICRA/IROS论文</td>
          </tr>
          <tr>
            <td><strong>大四上下<br/>(2028–29)</strong></td>
            <td>本科毕业设计（直接做L4 Cosmos合成数据或世界模型新架构）</td>
            <td>专注顶会Rebuttal、海外PhD面试与暑研推荐信收尾</td>
            <td>收获 <strong>CoRL/RSS/NeurIPS/ICLR</strong> 一作 + 全球名校全奖PhD/清北直博</td>
          </tr>
        </tbody>
      </table>

      <h2 class="violet">2. 大二下切入校内具身/世界模型课题组的“精准认领”策略</h2>
      <div class="grid-2" style="margin-bottom:2mm;">
        <div class="card card-accent-eu">
          <h3>怎么选组与敲门？</h3>
          <p class="small">跨院扫描南科大 <strong>AIM、CSE、MEE</strong> 中在 CoRL/RSS/CVPR/NeurIPS 活跃发文的年轻PI（聚焦机器人学习、世界模型、3D视觉或灵巧操作）。大二春季带着你跑通的 <strong>L1 Genesis×MJX 消融实验GitHub仓库</strong> 发邮件敲门，回复率远高于空口谈理想。</p>
        </div>
        <div class="card card-accent-us">
          <h3>进组后如何快速拿到“论文署名权”？</h3>
          <p class="small">拒绝长期只当遥操标注员！进组后立刻主动认领高技术含量的独立模块——例如<strong>“搭建Isaac Lab/Genesis并行仿真评测基准”</strong>或<strong>“跑通TD-MPC2/V-JEPA 2对比Baseline与消融实验”</strong>。只要你扛下核心实验表(Table 1/2)，大三下前极易收获顶会共一或一作！</p>
        </div>
      </div>

      <h2 class="teal">3. 自动化人专属：“控制论负反馈闭环”+“1+1+1”防FOMO周循环</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:18%;">执行协议</th>
            <th style="width:44%;">每周固定动作（拒绝社交媒体AI焦虑，稳扎稳打15小时/周）</th>
            <th style="width:38%;">量化验收指标（控制论误差反馈）</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>“1”节名校神课</strong><br/><span class="small">周二/四晚 · 4h</span></td>
            <td>按阶段只盯1门课（MIT 6.8200 → NYU DL → CS285 → CS224R），手推公式并完成配套PyTorch/JAX课后作业。</td>
            <td>绝不贪多同时开5门课；每节课产出1页核心公式与直觉总结。</td>
          </tr>
          <tr>
            <td><strong>“1”篇顶会精读</strong><br/><span class="small">周三晚 · 2.5h</span></td>
            <td>精读1篇里程碑论文（如TD-MPC2/V-JEPA/Diffusion Policy/π₀），重点拆解<strong>损失函数(Loss)、架构图与消融实验</strong>。</td>
            <td>用3句话回答：前人痛点是什么？核心数学改动是什么？在什么边界会失效？</td>
          </tr>
          <tr>
            <td><strong>“1”段可跑代码</strong><br/><span class="small">周六全天 · 6h</span></td>
            <td>在Linux/GPU上写代码跑实验，记录WandB训练曲线；把每次仿真发散或炸机视为梯度误差 <span class="mono">e(t)=r(t)−y(t)</span> 做单变量归因。</td>
            <td>执行<strong>“周五/周日微交付”</strong>：每周至少1个带定量曲线或GIF的Git Commit。</td>
          </tr>
          <tr>
            <td><strong>双周卡尔曼滤波</strong><br/><span class="small">隔周日晚 · 2.5h</span></td>
            <td>剔除小红书/X上99%的“AI颠覆焦虑”高频噪声，仅保留与当前L1–L4项目强相关的1–2个开源新工具或SOTA论文。</td>
            <td>更新个人研究日志，确保GPA ≥ 3.8与项目进度双线不脱轨。</td>
          </tr>
        </tbody>
      </table>
      {f}
    </section>
    """)

    # ==================== PAGE 4: SELF-STUDY PART 1 - COURSES, BOOKS, PAPERS ====================
    h, f = chrome("PART 03", "科学自学圣经（上）：神课、教材、论文与四层技能树", 4)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">SELF-STUDY SYLLABUS PART I // ELITE COURSES, TEXTBOOKS, PAPERS &amp; SKILL TREE</span>
          <h1>科学自学圣经（上）：全球顶尖公开课、必读圣经与10篇里程碑论文地图</h1>
        </div>
        <div class="tag">课程书籍论文地图</div>
      </div>

      <div class="chart-wrap">
        {ch.svg_skill_tree_path_b()}
      </div>

      <h2 class="blue">1. 全球顶级视频公开课（YouTube / B站 / 官方讲义）严格分级路线</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:14%;">学习阶段</th>
            <th style="width:33%;">精选神课与主讲名师</th>
            <th style="width:28%;">核心打通的底层认知</th>
            <th style="width:25%;">配套Lab与通关标准</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>L0 动力学与控制</strong><br/><span class="small">4–6周</span></td>
            <td>• <strong>MIT 6.8200 Underactuated Robotics</strong> (Russ Tedrake)<br/>• <strong>Modern Robotics</strong> (Kevin Lynch)</td>
            <td>拉格朗日动力学、SE(3)变换、LQR、轨迹优化、混合接触动力学与李雅普诺夫稳定性</td>
            <td>装好 <strong>Drake/MuJoCo</strong>，手写倒立摆/四旋翼LQR与轨迹优化控制器</td>
          </tr>
          <tr>
            <td><strong>L1 深度表征与JEPA</strong><br/><span class="small">4–6周</span></td>
            <td>• <strong>NYU Deep Learning</strong> (Yann LeCun &amp; A. Canziani)<br/>• <strong>Stanford CS231n</strong> (空间与视觉骨干)</td>
            <td>能量模型(EBM)、自监督学习(SSL)与<strong>JEPA隐空间世界模型</strong>为何抛弃像素重构的第一性原理</td>
            <td>用PyTorch/JAX实现基础视觉Encoder、对比学习与隐空间预测Loss</td>
          </tr>
          <tr>
            <td><strong>L2 深度RL与决策</strong><br/><span class="small">6–8周</span></td>
            <td>• <strong>UC Berkeley CS285</strong> (Sergey Levine)<br/>• <strong>Stanford CS224R</strong> (Chelsea Finn)</td>
            <td><strong>具身算法必修双壁！</strong>策略梯度、PPO/SAC、Offline RL、模仿学习与Model-Based RL</td>
            <td>独立完成CS285全部5次PyTorch大作业（含MBRL环境模型模块）</td>
          </tr>
          <tr>
            <td><strong>L3 前沿专题与VLA</strong><br/><span class="small">持续精进</span></td>
            <td>• <strong>CMU 16-831 / Stanford CS331B</strong><br/>• <strong>NVIDIA Isaac Lab &amp; HuggingFace LeRobot Workshop</strong></td>
            <td>大规模GPU域随机化、扩散策略(Diffusion Policy)、流匹配VLA与世界模型合成数据训练</td>
            <td>在Isaac Lab/Genesis中训练抗扰动策略并跑通VLA微调管线</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-top:1.4mm;">
        <div class="card card-accent-eu">
          <h3>2. 案头常备四大权威专业教材（英文原版/开源PDF）</h3>
          <ul class="clean small">
            <li><strong>《Underactuated Robotics》</strong>(Russ Tedrake)：全球最优控制与轨迹优化交互教材，代码直连Drake。</li>
            <li><strong>《Modern Robotics》</strong>(Lynch &amp; Park)：螺旋理论、运动学逆解与动力学方程圣经。</li>
            <li><strong>《Reinforcement Learning (2nd Ed)》</strong>(Sutton &amp; Barto)：RL与Dyna规划/世界模型思想源头。</li>
            <li><strong>《Probabilistic Robotics》</strong>(Thrun等)：贝叶斯滤波、状态估计与不确定性量化基石。</li>
          </ul>
        </div>
        <div class="card card-accent-us">
          <h3>3. 顶会雷达与10篇必读里程碑论文精读顺序</h3>
          <ul class="clean small">
            <li><strong>核心顶会：</strong>机器人（<strong>CoRL, RSS, ICRA, IROS</strong>）；AI与世界模型（<strong>NeurIPS, ICLR, ICML, CVPR</strong>）。</li>
            <li><strong>世界模型6篇：</strong><em>World Models</em> (Ha) → <em>DreamerV3</em> (Hafner) → <em>TD-MPC2</em> (Hansen) → <em>I-JEPA / V-JEPA 2</em> (LeCun) → <em>Genie</em> (DeepMind) → <em>NVIDIA Cosmos</em>报告。</li>
            <li><strong>具身VLA 4篇：</strong><em>Diffusion Policy</em> → <em>ACT / ALOHA</em> → <em>OpenVLA</em> → <em>π₀ (Physical Intelligence)</em>。</li>
          </ul>
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 5: SELF-STUDY PART 2 - OPEN SOURCE SANDBOX & ANTI-PATTERNS ====================
    h, f = chrome("PART 03", "科学自学圣经（下）：开源靶场、算力阶梯与避坑清单", 5)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">SELF-STUDY SYLLABUS PART II // OPEN-SOURCE SANDBOX, COMPUTE LADDER &amp; ANTI-PATTERNS</span>
          <h1>科学自学圣经（下）：从笔记本到真机的开源代码靶场与小白避坑清单</h1>
        </div>
        <div class="tag">开源靶场与避坑</div>
      </div>

      <p>大二小白最怕“没钱买高端人形机器人就学不了物理AI”。事实上，2026年的开源生态已经极其成熟——<strong>一台轻薄本/Colab + 学校RTX 4090节点 + 一套¥1,500元级 SO-ARM100 开源机械臂</strong>，就足以完整跑通媲美顶级实验室的“世界模型 × GPU仿真 × VLA真机闭环”全栈实验！</p>

      <h2 class="blue">1. 按硬件门槛分级的 GitHub 核心开源仓库实操表（逐行读源码，拒绝调包侠）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:24%;">GitHub 仓库 / 工具链</th>
            <th style="width:14%;">算力/硬件门槛</th>
            <th style="width:33%;">源码精读与实操核心任务</th>
            <th style="width:29%;">简历/套磁级可交付产出</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="mono">google-deepmind/mujoco</span><br/><span class="mono">mujoco_mjx</span></td>
            <td><strong>零GPU / Colab</strong><br/><span class="small">笔记本起步</span></td>
            <td>读懂MJCF XML建模与接触求解器；用JAX版<strong>MJX</strong>在单卡上实现每秒数十万步并行RL训练</td>
            <td>MJX并行训练脚本 + 超参消融曲线</td>
          </tr>
          <tr>
            <td><span class="mono">Genesis-Embodied-AI/Genesis</span><br/><span class="mono">isaac-sim/IsaacLab</span></td>
            <td><strong>单卡RTX 4070+</strong><br/><span class="small">或学校GPU节点</span></td>
            <td>体验Genesis极速多物理仿真（刚体+软体/布料）；精读Isaac Lab任务封装与域随机化代码</td>
            <td>自定义灵巧抓取/双足环境 + Sim2Sim迁移评测视频</td>
          </tr>
          <tr>
            <td><span class="mono">danijar/dreamerv3</span><br/><span class="mono">nicklashansen/tdmpc2</span><br/><span class="mono">facebookresearch/vjepa2</span></td>
            <td><strong>单卡RTX 4090</strong><br/><span class="small">24GB显存佳</span></td>
            <td><strong>核心必啃！</strong>逐行拆解RSSM/隐空间动力学损失函数、MPC交叉熵规划器；对比Model-Free PPO与TD-MPC2样本效率</td>
            <td>定量样本效率曲线 + “脑内想象轨迹”可视化Demo仓库</td>
          </tr>
          <tr>
            <td><span class="mono">huggingface/lerobot</span><br/><span class="mono">Physical-Intelligence/openpi</span><br/><span class="mono">openvla/openvla</span></td>
            <td><strong>单卡 + 千元臂</strong><br/><span class="small">SO-ARM100 ~$200</span></td>
            <td>用LeRobot采集50–100条桌面遥操数据上传HuggingFace，训练ACT/Diffusion Policy并LoRA微调OpenVLA/OpenPi</td>
            <td>公开HF数据集 + 真机光照/背景扰动泛化测评视频</td>
          </tr>
          <tr>
            <td><span class="mono">nvidia-cosmos</span><br/><span class="mono">RobotLocomotion/drake</span></td>
            <td><strong>实验室卡池</strong><br/><span class="small">大三下–大四</span></td>
            <td>基于仿真渲染深度/分割条件驱动Cosmos-Predict合成极端视觉数据；用Drake验证轨迹优化边界</td>
            <td>World Model合成数据增强评测报告（直击大厂痛点）</td>
          </tr>
        </tbody>
      </table>

      <h2 class="violet" style="margin-top:2mm;">2. 小白切入物理AI与世界模型最易踩中的四大低ROI陷阱</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:23%;">高频低ROI误区</th>
            <th style="width:37%;">为什么会浪费宝贵的大学时光？</th>
            <th style="width:40%;">高杠杆正确替代方案</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>调GPT API做“语音控制机械臂”</strong></td>
            <td>把LLM接入音箱/机械臂零物理AI壁垒，套磁顶校或面试算法岗一问底层原理立刻露馅。</td>
            <td>老老实实攻克<strong>刚体动力学、CS285 RL、隐空间世界模型与Sim2Real闭环</strong>。</td>
          </tr>
          <tr>
            <td><strong>完全忽视经典控制与状态估计</strong></td>
            <td>纯端到端VLA一旦高频抖动或发生碰撞保护，不懂LQR/MPC/滤波器根本无法定位原因。</td>
            <td>精通<strong>MIT 6.8200 + Drake/MuJoCo</strong>，掌握“上层世界模型/VLA + 下层高频控制”分层架构。</td>
          </tr>
          <tr>
            <td><strong>无基准地盲目采集垃圾遥操数据</strong></td>
            <td>手收几千条轨迹却不做数据分布与失败归因分析，模型泛化毫无提升还白白消耗数周。</td>
            <td>用<strong>LeRobot标准化评测脚本</strong>先定Success Rate基线，再针对性做世界模型数据增强。</td>
          </tr>
          <tr>
            <td><strong>未跑通仿真就高价买复杂硬件</strong></td>
            <td>没掌握仿真验证与力矩限幅就上昂贵真机，极易炸机烧电机且迭代速度慢100倍。</td>
            <td>严格遵循<strong>“MJX/Genesis纯仿真 → SO-ARM100千元真机 → 实验室/企业整机”</strong>三步验证。</td>
          </tr>
        </tbody>
      </table>

      <div class="thesis-box violet" style="margin-top:1.5mm;">
        <strong>顶会与面试包装铁律：</strong>顶尖PI最想看到的不是“我调通了某开源仓库”，而是<strong>“我在什么物理遮挡/摩擦边界下评测了模型、暴露了什么Sim2Real失效模式、用什么隐空间世界模型或数据方法将成功率从X%提升到Y%”</strong>——附带15秒一镜到底视频与定量消融图！
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 6: PROJECTS L1 & L2 ====================
    h, f = chrome("PART 04", "从易到难四大科研项目（上）：L1 入门 & L2 世界模型核心", 6)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">PROGRESSIVE RESEARCH PROJECTS (PART I) // LEVEL 1 (EASY) &amp; LEVEL 2 (MEDIUM)</span>
          <h1>值得认真钻研的阶梯项目（上）：L1 Sim2Sim基准 &amp; L2 TD-MPC2世界模型</h1>
        </div>
        <div class="tag">L1–L2 项目蓝图</div>
      </div>

      <p>面向顶校全奖PhD与前沿算法岗，项目不能停留在“跑通Demo”，必须具备<strong>严谨的定量对比（Baseline vs Ours）、消融实验（Ablation）与物理失败归因</strong>。以下L1、L2两项完全无需昂贵硬件，大二到大三上即可独立打穿！</p>

      <div class="proj-card" style="border-left:4px solid #0F766E;">
        <div class="proj-head">
          <div class="proj-title">项目 L1（易·零真机起步）：Genesis × MuJoCo MJX 接触动力学 Sim2Sim 基准评测</div>
          <div class="proj-meta"><span class="badge b-kr">大二下 · 6–8周</span><span class="badge b-slate">零硬件 · Colab/单卡</span></div>
        </div>
        <div class="grid-2">
          <div>
            <p class="small"><strong>为什么值得钻研？</strong>“Sim2Real Gap”是物理AI永恒的痛点。不同物理引擎（Genesis vs MuJoCo）的接触求解器差异本身就是极佳的“免费Sim2Real试验场”。做完本项目，你将彻底理解GPU并行仿真与域随机化的数学敏感度。</p>
            <p class="small"><strong>核心技术栈：</strong><span class="mono">Genesis + MuJoCo MJX + JAX/PyTorch (PPO/SAC) + WandB</span>。</p>
          </div>
          <div>
            <p class="small"><strong>分步攻坚路线：</strong><br/>
            ① Week 1–2：在Genesis中搭建带可变形物体或复杂摩擦地形的机械臂抓取/四足行走任务，跑通PPO收敛；<br/>
            ② Week 3–4：将<strong>完全未微调</strong>的策略权重直接导入高精度MuJoCo求解器中，实测Zero-Shot Sim2Sim成功率衰减（通常暴跌40%+）；<br/>
            ③ Week 5–6：系统设计<strong>域随机化(DR)消融实验</strong>（分别测试摩擦系数、接触刚度、关节阻尼与观测噪声对迁移率的贡献）；<br/>
            ④ Week 7–8：绘制DR参数敏感度热力图与训练收敛曲线，整理成规范开源Benchmark仓库。</p>
          </div>
        </div>
        <div style="background:#F0FDFA; border:1px solid #99F6E4; border-radius:3px; padding:1.4mm 2.4mm; margin-top:1mm;" class="small">
          <strong>硬性验收标准 &amp; 套磁包装：</strong>将Zero-Shot Sim2Sim衰减率从&gt;40%压缩至<strong>&lt;12%</strong>，输出清晰消融热力图与高清对比视频。<strong>套磁话术：</strong>“基于Genesis与MJX构建接触动力学Sim2Sim评测基准，量化摩擦与阻尼域随机化边界，将跨求解器零样本迁移成功率提升31%。”
        </div>
      </div>

      <div class="proj-card" style="border-left:4px solid #1D4ED8; margin-bottom:1.5mm;">
        <div class="proj-head">
          <div class="proj-title">项目 L2（中·世界模型核心）：TD-MPC2 隐空间操作规划与不确定性安全惩罚</div>
          <div class="proj-meta"><span class="badge b-us">大三上 · 8–10周</span><span class="badge b-slate">单卡 RTX 4090</span></div>
        </div>
        <div class="grid-2">
          <div>
            <p class="small"><strong>为什么值得钻研？</strong>这是你真正迈入“世界模型研究员”门槛的分水岭！与纯Model-Free PPO死磕千万步试错不同，<strong>TD-MPC2 / DreamerV3</strong>在隐空间学习状态转移 <span class="mono">z<sub>t+1</sub>=d(z<sub>t</sub>,a<sub>t</sub>)</span> 并在“脑内推演规划”，完美呼应LeCun JEPA与MIT/CMU前沿路线。</p>
            <p class="small"><strong>核心技术栈：</strong><span class="mono">PyTorch + nicklashansen/tdmpc2 (或 dreamerv3) + ManiSkill 仿真基准</span>。</p>
          </div>
          <div>
            <p class="small"><strong>分步攻坚路线：</strong><br/>
            ① Week 1–2：逐行精读TD-MPC2核心源码（Encoder、Latent Dynamics、Reward/Q头与MPPI规划器），跑通官方基准；<br/>
            ② Week 3–5：在ManiSkill中构造<strong>高难度物理扰动任务</strong>（视觉局部遮挡 + 目标物体质量/质心突变的多步抓取放置）；<br/>
            ③ Week 6–8：公平对比Model-Free SAC/PPO与TD-MPC2的样本效率曲线；进一步在规划器中引入<strong>Ensemble方差不确定性惩罚项</strong>，主动规避高风险碰撞轨迹；<br/>
            ④ Week 9–10：利用解码器可视化世界模型的<strong>“脑内想象未来轨迹”</strong>，制作直观对比动画。</p>
          </div>
        </div>
        <div style="background:#EFF6FF; border:1px solid #BFDBFE; border-radius:3px; padding:1.4mm 2.4mm; margin-top:1mm;" class="small">
          <strong>硬性验收标准 &amp; 套磁包装：</strong>在相同交互步数下实证展示TD-MPC2样本效率较PPO提升 <strong>3–5×</strong>，且引入不确定性惩罚后碰撞率下降 <strong>≥25%</strong>。本项目直接对口 <strong>MIT / CMU / NYU / Stanford / UCSD</strong> 暑研套磁！
        </div>
      </div>

      <div class="thesis-box violet" style="margin-top:1mm;">
        <strong>阶段里程碑：</strong>大三上学期末只要完成 <strong>L1 + L2 并上线整洁的英文GitHub主页</strong>，你对世界模型与物理仿真的实操深度已经超过85%的纯跟风转码申请者，可以直接启动海外顶尖组暑研套磁！
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 7: PROJECTS L3 & L4 + RAMP CHART ====================
    h, f = chrome("PART 04", "从易到难四大科研项目（下）：L3 真机微调 & L4 WAM旗舰", 7)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">PROGRESSIVE RESEARCH PROJECTS (PART II) // LEVEL 3 (HARD) &amp; LEVEL 4 (CAPSTONE)</span>
          <h1>值得认真钻研的阶梯项目（下）：L3 千元真机VLA微调 &amp; L4 视频世界模型引擎</h1>
        </div>
        <div class="tag">L3–L4 顶会级蓝图</div>
      </div>

      <div class="chart-wrap">
        {ch.svg_project_ladder("path_b")}
      </div>

      <div class="proj-card" style="border-left:4px solid #6D28D9;">
        <div class="proj-head">
          <div class="proj-title">项目 L3（难·千元真机闭环）：LeRobot + SO-ARM100 泛化微调与策略横评</div>
          <div class="proj-meta"><span class="badge b-eu">大三下 · 8–10周</span><span class="badge b-slate">SO-ARM100 ~¥1,500</span></div>
        </div>
        <div class="grid-2">
          <div>
            <p class="small"><strong>科研与就业价值：</strong>仅靠纯仿真发顶会或面PI/银河通用/智元往往会被质疑“没碰过真实相机畸变与物理噪声”。用仅¥1,500的开源 <strong>SO-ARM100</strong> 跑通完整LeRobot数据→微调→真机泛化评测，是全网ROI最高的真机入场券。</p>
            <p class="small"><strong>技术栈：</strong><span class="mono">SO-ARM100 + 双目Webcam + huggingface/lerobot + ACT/Diffusion Policy + OpenVLA/openpi</span>。</p>
          </div>
          <div>
            <p class="small"><strong>核心步骤：</strong>① 组装并标定主从双臂，采集80–100条高质量柔性物体操作（叠毛巾/分拣零件）遥操轨迹，按标准格式开源上传至 <strong>HuggingFace Hub</strong>；② 分别训练从零开始的ACT/Diffusion Policy，与基于预训练VLM的 <strong>OpenVLA / openpi (LoRA微调)</strong>；③ 系统设计<strong>OOD泛化测试集</strong>（更换桌面桌布、改变光照色温、引入新干扰物体），量化记录成功率与端侧推理帧率。</p>
          </div>
        </div>
        <div style="background:#F5F3FF; border:1px solid #DDD6FE; border-radius:3px; padding:1.2mm 2.2mm; margin-top:1mm;" class="small">
          <strong>验收标准：</strong>开源数据集被社区复用 + 产出清晰对比表证明预训练VLA在未见背景/光照下泛化率显著优于小模型（如提升30%+）+ 20秒一镜到底真机视频。
        </div>
      </div>

      <div class="proj-card" style="border-left:4px solid #0B132B; margin-bottom:1.2mm;">
        <div class="proj-head">
          <div class="proj-title">项目 L4（旗舰·顶会一作杀手锏）：视频世界模型（Cosmos）合成数据增强闭环</div>
          <div class="proj-meta"><span class="badge b-navy">大三暑–大四 · 12–16周</span><span class="badge b-slate">实验室/暑研集群</span></div>
        </div>
        <div class="grid-2">
          <div>
            <p class="small"><strong>直击2026全球最核心科研痛点：</strong>真机采集1万条数据太慢，纯仿真渲染又存在视觉Domain Gap。利用<strong>视频世界模型（NVIDIA Cosmos-Predict / 开源Video Diffusion）</strong>充当“World Model Data Engine”，正成为NVIDIA、Wayve、银河通用、Stanford/Berkeley的兵家必争之地！</p>
            <p class="small"><strong>技术栈：</strong><span class="mono">Isaac Lab (深度/分割条件渲染) + Cosmos-Predict / ControlNet-Video + VLA策略后训练</span>。</p>
          </div>
          <div>
            <p class="small"><strong>核心步骤：</strong>① 在Isaac Lab中批量生成1,000条物理精确但纹理简陋的操作轨迹，同步导出深度图、语义分割图与边缘图；② 将其作为物理几何条件输入世界生成模型，批量合成<strong>反光金属、杂乱桌面、极端阴影与不同材质</strong>的高保真视频数据；③ 设计物理一致性过滤器剔除“违背守恒的幻觉帧”；④ 用“少量真机数据 + 大量世界模型合成数据”联合训练VLA，在真实机械臂上验证Zero-Shot鲁棒性跃升。</p>
          </div>
        </div>
        <div style="background:#F8FAFC; border:1px solid #CBD5E1; border-radius:3px; padding:1.2mm 2.2mm; margin-top:1mm;" class="small">
          <strong>终极目标：</strong>直接打磨为 <strong>CoRL / RSS / NeurIPS / ICLR 一作投稿</strong> 或南科大优秀毕业设计，凭借对“World Model Data Engine”的实战穿透力，直通美欧顶校全奖PhD与头部大脑独角兽！
        </div>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 8: CAREER PLANNING PART 1 - TOP 12 LABS & COLD EMAIL ====================
    h, f = chrome("PART 05", "未来生涯发展规划（上）：全球12大实验室深造与套磁模板", 8)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CAREER &amp; GRADUATE STRATEGY PART I // GLOBAL TOP 12 LABS &amp; COLD-EMAIL BLUEPRINT</span>
          <h1>未来生涯发展规划（上）：全球12大世界模型/物理AI名校决策树与套磁模板</h1>
        </div>
        <div class="tag">顶校申博与套磁</div>
      </div>

      <h2 class="blue">1. 面向南科大AIM本科生的四大深造路径 ROI 决策矩阵（2028–2032）</h2>
      <table class="compact" style="margin-bottom:1.8mm;">
        <thead>
          <tr>
            <th style="width:17%;">深造路径</th>
            <th style="width:22%;">核心目标院校与导师组</th>
            <th style="width:21%;">硬通货门槛</th>
            <th style="width:20%;">经济成本与资助</th>
            <th style="width:20%;">毕业5年职业天花板</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>路径1：美国Top15<br/>全奖PhD / 强研MS</strong></td>
            <td><strong>冲刺：</strong>Stanford(Finn/Fei-Fei)、Berkeley(Levine)、CMU(Pathak/Gupta)、MIT(Agrawal/Tedrake)、NYU(LeCun/Pinto)<br/><strong>主力：</strong>UCSD/GT/UT Austin/UW</td>
            <td>GPA ≥ 3.8 + 1篇CoRL/RSS/NeurIPS一作或海外顶尖组暑研强推</td>
            <td>PhD全免学费 + 年津贴<strong>$40K–$52K</strong>；MS自费约$65K–$95K/年</td>
            <td>硅谷/波士顿世界模型科学家或架构师（总包<strong>$35万–$60万+</strong>）</td>
          </tr>
          <tr>
            <td><strong>路径2：ETH Zürich /<br/>MPI-IS 欧陆全奖</strong></td>
            <td>ETH (Hutter/Pollefeys)、MPI-IS Tübingen (Schölkopf/Martius 因果世界模型)、剑桥/UCL</td>
            <td>GPA ≥ 3.75 + 扎实数学控制/RL + 高质量GitHub作品</td>
            <td>ETH MSc仅~1,500 CHF/年；PhD年薪5–8万CHF（全欧最高）</td>
            <td>DeepMind(伦敦)/Wayve/AMI Labs(巴黎)骨干或回国高层次引才</td>
          </tr>
          <tr>
            <td><strong>路径3：KAIST / SNU<br/>全奖硕博</strong></td>
            <td>KAIST (Jemin Hwangbo足式RL / Jinwoo Shin世界模型)、SNU</td>
            <td>GPA ≥ 3.5 + Isaac Lab/TD-MPC2仿真视频 + 流畅英文面试</td>
            <td><strong>全免学费+月津贴全覆盖</strong>，零家庭财务负担，1小时时差</td>
            <td>借现代Boston Dynamics通道赴美，或携顶会回国进头部独角兽</td>
          </tr>
          <tr>
            <td><strong>路径4：清北上交保研<br/>/ 南科大直博</strong></td>
            <td>清华(陈建宇/赵行/许华哲)、北大(王鹤·银河通用)、上交(卢策吾)、南科大AIM/CSE</td>
            <td>专业前10%保研，或大三在银河通用/智元/大疆有硬核实习</td>
            <td>全公费+联培补助，享有海量宇树/灵巧手真机与千卡集群</td>
            <td>国内具身大脑龙头Algorithm Lead（<strong>60–150万+RMB</strong>，高PPP）</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-bottom:2mm;">
        <div class="card card-accent-eu">
          <h3>2. 套磁顶级PI的“3秒Hook法则”与时间窗口</h3>
          <ul class="clean small">
            <li><strong>用视频和定量结果说话：</strong>纯文字“我对世界模型很感兴趣”等于秒删！正文直接放<strong>10秒GIF/视频链接（L2 TD-MPC2想象轨迹或L3 SO-ARM100真机泛化）</strong>，导师3秒即可评估你的科研成色。</li>
            <li><strong>精准锚定近6个月开源仓库：</strong>联系前先Clone导师组最新的Repo，测试一个摩擦/遮挡失效边界并附1段定量分析。</li>
            <li><strong>卡准黄金窗口：</strong>海外暑研套磁在<strong>大三上11月–次年1月</strong>；直申PhD套磁在<strong>大三下5月–9月</strong>。</li>
          </ul>
        </div>
        <div class="card card-accent-navy">
          <h3>3. 高回复率英文套磁信标准模板（直接替换方括号）</h3>
          <div style="background:#FFFFFF;border:1px solid #CBD5E1;border-radius:3px;padding:1.8mm 2.3mm;font-family:'Noto Sans Mono CJK SC','Consolas',monospace;font-size:6.65pt;line-height:1.36;color:#0F172A;">
            <strong>Subject:</strong> Summer Research / PhD Inquiry: Extending [TD-MPC2 / V-JEPA] for Contact-Rich Sim2Real (SUSTech)<br/><br/>
            Dear Prof. [Last Name],<br/>
            I am a junior in Automation (AIM) at SUSTech (English-medium, GPA X.XX/4.0). Following your [CoRL'25/RSS'26] work "[Paper Title]", I reproduced [Module] in [Genesis/ManiSkill] and observed [1 concrete finding, e.g., 3.5x sample efficiency gain under occlusion via latent rollout].<br/><br/>
            Video demo &amp; code: [GitHub/Video Link]. I would be honored to contribute to your lab's work on [World Models / VLA]. Attached are my CV and a 1-page research note.<br/><br/>
            Best regards, [Your Name]
          </div>
        </div>
      </div>

      <div class="card-dark" style="padding:2.4mm 3.6mm;">
        <div style="font-size:8.5pt; font-weight:700; color:#38BDF8; margin-bottom:0.8mm;">★ 美研申校组合建议（冲刺—稳健—保底）</div>
        <p class="small" style="margin:0;">冲刺档瞄准 <strong>Stanford / UC Berkeley / CMU RI / MIT / NYU</strong>；高性价比主力强推 <strong>UCSD / Georgia Tech / UT Austin / UW</strong>（全奖PhD名额充沛且物理仿真/世界模型产出极稳）；欧亚全奖组合搭配 <strong>ETH Zürich / MPI-IS / KAIST</strong>，彻底消除单点落榜风险。</p>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 9: CAREER PLANNING PART 2 - 10-YEAR COMP & RISK HEDGE ====================
    h, f = chrome("PART 05", "未来生涯发展规划（下）：2026–2035 十年薪酬、雇主与周期对冲", 9)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CAREER STRATEGY PART II // 10-YEAR COMPENSATION, BENCHMARK EMPLOYERS &amp; RISK HEDGING</span>
          <h1>未来生涯发展规划（下）：2026–2035 全球薪酬PPP、八大标杆雇主与周期对冲</h1>
        </div>
        <div class="tag">十年财富与对冲</div>
      </div>

      <div class="chart-wrap">
        {ch.svg_career_comp_trajectory("path_b")}
      </div>

      <h2 class="blue">1. 2026–2035 全球物理AI与世界模型八大标杆雇主切入地图</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:21%;">标杆雇主</th>
            <th style="width:25%;">核心岗位与2026实证总包</th>
            <th style="width:27%;">核心技术栈偏好</th>
            <th style="width:27%;">南科大AIM学生最优切入路径</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><span class="badge b-us">US</span> <strong>Physical Intelligence / Skild AI</strong></td>
            <td>Robot Foundation Model / WAM Researcher · <strong>$260K–$600K+</strong></td>
            <td>跨本体VLA(π₀)、大规模流匹配、非结构化泛化与合成数据</td>
            <td>美校Top10 PhD + CoRL/RSS/ICLR一作，主攻跨本体泛化与数据管线</td>
          </tr>
          <tr>
            <td><span class="badge b-eu">EU/US</span> <strong>AMI Labs / World Labs / Wayve</strong></td>
            <td>World Model / Spatial AI Scientist · <strong>$250K–$500K+</strong></td>
            <td>JEPA隐空间表征、3D高斯/空间生成(Marble)、GAIA驾驶世界模型</td>
            <td>NYU/Stanford/ETH/MPI-IS PhD，深耕自监督表征与3D物理生成</td>
          </tr>
          <tr>
            <td><span class="badge b-us">US</span> <strong>NVIDIA / Figure AI / Tesla Optimus</strong></td>
            <td>Cosmos World Model / Helix VLA · <strong>$250K–$480K+</strong> (强RSU/股权)</td>
            <td>Cosmos/Isaac Lab/GR00T内核、端到端VLA部署与大规模RL</td>
            <td>美校MS/PhD + 顶级开源贡献（Isaac Lab/LeRobot PR）或暑期实习转正</td>
          </tr>
          <tr>
            <td><span class="badge b-cn">CN</span> <strong>银河通用 / 智元 / 宇树 / 字节华为</strong></td>
            <td>具身大模型/世界模型校招 <strong>25–45万</strong>；顶博/领航 <strong>50–120万+ RMB</strong></td>
            <td>合成仿真数据闭环(AstraBrain)、GR系列世界模型、Sim2Real泛化</td>
            <td>大三提前进南山/京沪具身组科研实习，或清北/南科大直博+顶会直通</td>
          </tr>
        </tbody>
      </table>

      <h2 class="violet">2. 穿越2026–2035产业周期的三大风险对冲护城河</h2>
      <div class="grid-3" style="margin-bottom:1.8mm;">
        <div class="card card-accent-eu">
          <h3>对冲 1：一级市场洗牌风险</h3>
          <p class="small">腰部纯PPT创业公司将加速出清。择业优先锚定<strong>平台底座型巨头（NVIDIA/大厂/已上市宇树）</strong>、头部大脑独角兽或先读顶校PhD储备高壁垒。</p>
        </div>
        <div class="card card-accent-us">
          <h3>对冲 2：VLA vs JEPA 路线分叉</h3>
          <p class="small">死背单一框架API极易过时。牢牢锚定<strong>第一性原理（最优控制、状态空间模型、可微物理、Sim2Real）</strong>，无论下一代统一WAM怎么变都能秒速迁移。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>对冲 3：黑盒安全与硬件瓶颈</h3>
          <p class="small">纯端到端网络直接驱动电机存在安全红线。南科大AIM兼具<strong>“上层世界模型 + 下层CBF/MPC安全约束”</strong>双栖能力，永远处于最稀缺生态位。</p>
        </div>
      </div>

      <div class="thesis-box violet" style="margin-top:0.8mm;">
        <strong>个人长期财富资产公式：</strong>净资产增速 = <strong>跨栈稀缺度（物理动力学 × 世界模型 × GPU仿真）× 股权平台乘数（已上市RSU / 头部大脑期权）× 区域税后PPP留存率（深圳/上海已达硅谷71%，韩国路径最优解为KAIST全奖→赴美BD或回国）</strong>。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 10: PATH B vs PATH A COMPARISON ====================
    h, f = chrome("PART 06", "路径B vs 路径A 全景对比与双轨切换决策指南", 10)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">DUAL-TRACK COMPARISON // WORLD MODELS RESEARCH (PATH B) VS INDUSTRIAL CLOSED-LOOP (PATH A)</span>
          <h1>双轨全景对比：路径B与路径A的相同底座、核心分岔与大二最优切换协议</h1>
        </div>
        <div class="tag">双轨战略对比</div>
      </div>

      <div class="chart-wrap">
        {ch.svg_radar_comparison()}
      </div>

      <h2 class="blue">1. 路径B 与 路径A 核心维度深度对照表（相同点 vs 不同点）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:15%;">对比维度</th>
            <th style="width:27%;">两条路径的【共同底座】（相同之处）</th>
            <th style="width:29%;"><span class="badge b-eu">路径B</span> 世界模型与前沿算法（不同之处）</th>
            <th style="width:29%;"><span class="badge b-cn">路径A</span> 工业与特种闭环全栈（不同之处）</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>底层学科与<br/>工具底座</strong></td>
            <td>均依赖<strong>刚体动力学、控制论(MIT 6.8200/Modern Robotics)、PyTorch、GPU仿真(Isaac Lab/MuJoCo)及LeRobot</strong>。</td>
            <td>强偏向 <strong>PyTorch/JAX、隐空间表征(JEPA/DreamerV3/TD-MPC2)、Diffusion/Flow Matching与Cosmos视频生成</strong>。</td>
            <td>强偏向 <strong>C++17/Eigen、Pinocchio、ROS2 Control、PREEMPT_RT/EtherCAT</strong> 与端侧TensorRT量化。</td>
          </tr>
          <tr>
            <td><strong>核心解决的<br/>第一性问题</strong></td>
            <td>都在打通<strong>Sim2Real数据飞轮</strong>，让AI突破屏幕进入三维物理世界并解决真机数据稀缺。</td>
            <td>解决<strong>“跨本体通用智能”</strong>：隐空间因果预测、Zero-Shot泛化、样本效率3–5×提升与大规模合成数据引擎。</td>
            <td>解决<strong>“确定性可靠性”</strong>：1kHz力控不压碎、MTBF&gt;2000h、断网无GPS自治、防爆/洁净合规与TCO回本。</td>
          </tr>
          <tr>
            <td><strong>项目与简历<br/>核心硬通货</strong></td>
            <td>都极度看重<strong>GitHub开源仓库 + 定量消融实验 + 一镜到底真机/仿真视频</strong>，拒绝调包与PPT。</td>
            <td><strong>顶会级科研产出：</strong>CoRL/RSS/NeurIPS/ICLR一作、世界模型样本效率曲线、VLA跨任务泛化与数据引擎。</td>
            <td><strong>硬核系统交付：</strong>1kHz阻抗闭环、Sim2Sim抗踹恢复、力位混合装配、FAST-LIO2端侧离线巡检。</td>
          </tr>
          <tr>
            <td><strong>深造与雇主<br/>主阵地</strong></td>
            <td>均可申CMU/MIT/KAIST/清北，均可进入Figure/NVIDIA/宇树/智元等具身巨头。</td>
            <td><strong>深造：</strong>Stanford SAIL、Berkeley BAIR、NYU(LeCun)、MPI-IS；<strong>就业：</strong>PI(π₀)、Skild、World Labs、AMI、银河通用、字节。</td>
            <td><strong>深造：</strong>ETH RSL、CMU MRSD、GT；<strong>就业：</strong>深圳南山15km量产走廊（逐际/众擎/越疆/大疆）、云深处、ANYbotics。</td>
          </tr>
          <tr>
            <td><strong>薪酬结构与<br/>风险特征</strong></td>
            <td>均享25–45%跨赛道复合溢价；中国一线PPP留存率已达硅谷71%。</td>
            <td><strong>估值与股权上限最高：</strong>通用大脑享软件级乘数($35–60万+)，但学术竞争极卷、需对冲技术路线分叉风险。</td>
            <td><strong>抗周期极强、现金流稳健：</strong>工业/特种刚需壁垒深，不易受单一模型路线洗牌影响，适合务实工程派。</td>
          </tr>
        </tbody>
      </table>

      <div class="thesis-box violet" style="margin-top:1.5mm;">
        <strong>给南科大AIM大二小白的“最优双轨策略”（零后悔协议）：</strong><br/>
        <strong>① 大二全年（前12个月）完全不必强行二选一！</strong> 两条路径的L0–L1底座重合度高达<strong>75%</strong>（高GPA + 现代控制/动力学 + Linux/Python/C++ + MuJoCo/Isaac Lab + 进组）。<br/>
        <strong>② 大三上末期按“手感”精准分流：</strong>如果你对推演数学Loss、研究JEPA/世界模型架构、发NeurIPS/CoRL顶会与冲刺美欧全奖PhD更着迷，坚定主攻<strong>路径B</strong>；如果你在调真实电机、抠1kHz延迟、解决工业产线与特种硬件闭环时热血沸腾，果断切入<strong>路径A</strong>——大二打下的控制与仿真底座，将成为两条路共同的王牌护城河！
      </div>
      {f}
    </section>
    """)

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>南科大自动化大二成长规划（路径B）：物理AI与世界模型前沿算法版</title>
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
    compile_html_to_pdf(html, OUT_HTML, OUT_PDF, "path_b")
