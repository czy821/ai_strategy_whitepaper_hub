# -*- coding: utf-8 -*-
"""
Build script for Path A PDF:
南科大自动化大二成长规划（路径A）：工业与特种物理AI闭环全栈发展与十年职业蓝图（2026–2035）
10-page A4 zero-overflow publication-grade PDF.
"""
from pathlib import Path
from styles import get_css
import charts_common as ch
from pdf_compiler import AUDIT_SCRIPT, compile_html_to_pdf

ROOT = Path(__file__).resolve().parent
OUT_HTML = ROOT / "path_a_industrial.html"
OUT_PDF = Path("/home/antigravity/南科大自动化大二成长规划_路径A_工业与特种物理AI闭环全栈版_2026.pdf")


def chrome(sec: str, name: str, pg: int, total: int = 10) -> tuple[str, str]:
    h = f"""
    <div class="page-header">
      <div class="ph-left">{sec} // {name}</div>
      <div class="ph-right">路径A · 工业与特种物理AI闭环全栈成长规划（南科大AIM大二定制版）</div>
    </div>
    """
    f = f"""
    <div class="page-footer">
      <div>SUSTECH AIM SOPHOMORE PLAYBOOK · PATH A (INDUSTRIAL &amp; SPECIAL PHYSICAL AI) · 2026–2035</div>
      <div class="pf-num">P.{pg:02d} / {total:02d}</div>
    </div>
    """
    return h, f


def build_html() -> str:
    css = get_css("path_a")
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
          <div>PERSONALIZED GROWTH &amp; CAREER BLUEPRINT // PATH A — INDUSTRIAL &amp; SPECIAL PHYSICAL AI</div>
          <div class="cover-pill">路径A · 工业与特种闭环全栈版</div>
        </div>

        <div class="cover-hero">
          <div class="cover-kicker">1kHz FORCE CONTROL · TACTILE DEXTERITY · SIM2REAL · EXTREME AUTONOMY</div>
          <h1 class="cover-title">
            南科大自动化大二小白<br/>
            <span class="hl">工业与特种物理AI闭环</span><br/>
            自我发展计划与十年职业规划
          </h1>
          <p class="cover-subtitle">
            基于《工业与特种物理AI闭环高附加值产业战略白皮书（2026–2035）》深度定制——为处于起步期的南方科技大学自动化（AIM）大二同学，打造从零基础到工业/特种物理AI全栈工程师的科学自学体系、L1→L4阶梯实战项目与2026–2035深造就业路线图。
          </p>

          <div class="cover-persona">
            <div>
              <div class="lbl">TARGET PERSONA // 定制画像</div>
              <div class="val">南方科技大学 自动化与智能制造学院 (AIM) · 本科大二起步期</div>
            </div>
            <div>
              <div class="lbl">CORE IDENTITY // 终极标签</div>
              <div class="val">“1kHz力控机电 × 视触觉WAM × 端侧闭环”全栈建造者</div>
            </div>
          </div>

          <div class="cover-pillars">
            <div class="cover-pillar">
              <div class="num">MODULE 01 // 科学自学体系</div>
              <div class="ttl">从零筑基到全栈闭环</div>
              <div class="desc">严格按“C++/控制→动力学→Isaac Lab→视触觉VLA→端侧部署”防劝退顺序编排，配套每周15小时作息表。</div>
            </div>
            <div class="cover-pillar amber">
              <div class="num">MODULE 02 // L1→L4 实战项目</div>
              <div class="ttl">四个从易到难硬核工程</div>
              <div class="desc">从零硬件1kHz阻抗控制起步，逐级跃升至轮足Sim2Real、力位混合VLA装配与无GPS巡检/失败回流数据工厂。</div>
            </div>
            <div class="cover-pillar teal">
              <div class="num">MODULE 03 // 十年职业蓝图</div>
              <div class="ttl">顶校深造 × 南山15km红利</div>
              <div class="desc">锚定ETH RSL/CMU RI/KAIST与深圳2400亿具身集群（逐际/众擎/大疆/越疆），穿越2026–2035产业周期。</div>
            </div>
          </div>
        </div>

        <div class="cover-bottom">
          <div class="cover-stats">
            <div class="cover-stat"><div class="v">30个月</div><div class="l">大二→大四攻坚周期</div></div>
            <div class="cover-stat"><div class="v">L1→L4</div><div class="l">四阶递进实战项目</div></div>
            <div class="cover-stat"><div class="v">$600B</div><div class="l">2035闭环蓝海TAM</div></div>
            <div class="cover-stat"><div class="v">+45%</div><div class="l">全栈复合薪酬溢价</div></div>
          </div>
          <div class="cover-sign">
            <div><strong style="color:#FFFFFF;">姐妹篇对照：</strong>详见 P.10 路径A vs 路径B 全景对比</div>
            <div>定制基线：2026年11月 · 实证、硬核、零空话</div>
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
          <span class="kicker">DIAGNOSTIC &amp; MASTER TIMELINE // WHY INDUSTRIAL CLOSED-LOOP IS AN UNFAIR ADVANTAGE</span>
          <h1>起步诊断：为什么南科大AIM大二小白选“工业与特种闭环”能降维突围？</h1>
        </div>
        <div class="tag">全局总控路线</div>
      </div>

      <div class="thesis-box amber">
        <strong>给大二小白的第一剂定心丸：</strong>你现在“什么前沿项目都没做过”完全不是劣势，反而是<strong>零历史包袱的最佳起跑点</strong>！2026年物理AI行业正彻底告别“舞台后空翻”，转向汽车/3C/半导体产线考勤与防爆/矿山/核电/深海特种刚需。纯CS学生面对电机发热、非线性摩擦、接触抖动和EtherCAT丢包束手无策；传统机械学生写不出PyTorch与C++并发架构——而南科大AIM恰恰天然卡在<strong>“控制论 + 嵌入式机电 + AI大脑”</strong>的黄金三元交集。
      </div>

      <div class="grid-4" style="margin:1.8mm 0 2mm 0;">
        <div class="kpi-box amber">
          <div class="kpi-val">$600B</div>
          <div class="kpi-lbl">2035 闭环产业蓝海</div>
          <div class="kpi-sub">汽车/3C/半导体AMHS与防爆/核/海六大高毛利赛道。</div>
        </div>
        <div class="kpi-box">
          <div class="kpi-val">20–30%</div>
          <div class="kpi-lbl">灵巧手BOM核心咽喉</div>
          <div class="kpi-sub">视触觉+六维力控是区分“摆拍机”与“产线机”的分水岭。</div>
        </div>
        <div class="kpi-box teal">
          <div class="kpi-val">15 km</div>
          <div class="kpi-lbl">南山具身量产走廊</div>
          <div class="kpi-sub">逐际/众擎/优必选/越疆/大疆环绕，全国最强实习红利。</div>
        </div>
        <div class="kpi-box navy">
          <div class="kpi-val">25–45%</div>
          <div class="kpi-lbl">闭环全栈薪资溢价</div>
          <div class="kpi-sub">懂1kHz力控+Sim2Real+WAM复合人才全球极度稀缺。</div>
        </div>
      </div>

      <div class="chart-wrap">
        {ch.svg_gantt_path_a()}
      </div>

      <h2 class="blue">本成长规划全书导航（10页精要结构）</h2>
      <div class="card" style="padding:1.4mm 3.5mm;">
        <div class="toc-item">
          <div class="toc-num">P.03</div>
          <div><div class="toc-title">南科大AIM专属校内杠杆：跨系选课矩阵、大二下进组攻略与每周15小时作息表</div></div>
          <div class="toc-pg">校内破局</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">P.04–05</div>
          <div><div class="toc-title">科学系统自学资源库：L0→L3 四层技能树、神课教材、GitHub开源栈、必读论文与硬件预算阶梯</div></div>
          <div class="toc-pg">自学圣经</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">P.06–07</div>
          <div><div class="toc-title">值得认真钻研的四大阶梯项目（L1→L4）：从零硬件阻抗控制到视触觉VLA装配与特种巡检/数据工厂</div></div>
          <div class="toc-pg">核心项目</div>
        </div>
        <div class="toc-item">
          <div class="toc-num">P.08–09</div>
          <div><div class="toc-title">2026–2035未来生涯发展规划：ETH/CMU/KAIST深造矩阵、南山求职版图、十年薪酬与六问避坑清单</div></div>
          <div class="toc-pg">生涯蓝图</div>
        </div>
        <div class="toc-item" style="border-bottom:none;">
          <div class="toc-num">P.10</div>
          <div><div class="toc-title">路径A vs 路径B 全景对比（六维雷达图 + 相同点/不同点对照 + 大二共享底座动态分流协议）</div></div>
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
          <span class="kicker">SUSTECH AIM LOCALIZED PLAYBOOK // COURSES, LAB ENTRY &amp; WEEKLY RHYTHM</span>
          <h1>南科大AIM专属校内杠杆：把课程、实验室与15小时/周课外时间拧成一股绳</h1>
        </div>
        <div class="tag">校内杠杆与作息</div>
      </div>

      <h2 class="blue">1. 黄金跨系选课矩阵（保住 GPA ≥ 3.75/4.0 的同时锻造全栈英文成绩单）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:15%;">时间学期</th>
            <th style="width:30%;">AIM 本院必修/核心（筑牢控制底座）</th>
            <th style="width:30%;">CSE / MEE 必抢跨系硬课（补齐短板）</th>
            <th style="width:25%;">本学期核心实战目标</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>大二下<br/>(2027春)</strong></td>
            <td>自动控制原理、信号与系统、传感与检测、电路与嵌入式基础</td>
            <td><strong>CSE</strong> 数据结构/C++程序设计；<strong>MEE</strong> 理论力学/工程制图基础</td>
            <td>吃透PID/状态空间 + 跑通 <strong>L1 阻抗控制闭环</strong> + 敲开实验室大门</td>
          </tr>
          <tr>
            <td><strong>大三上<br/>(2027秋)</strong></td>
            <td>现代控制理论、最优化方法、智能制造系统、工业总线基础</td>
            <td><strong>CSE</strong> 深度学习 / 机器学习；<strong>MEE</strong> 机器人学（运动学/动力学）</td>
            <td>结合<strong>全驱控制思想(段广仁团队)</strong>，完成 <strong>L2 Isaac Lab Sim2Real</strong></td>
          </tr>
          <tr>
            <td><strong>大三下<br/>(2028春)</strong></td>
            <td>非线性/自适应控制、机器视觉与图像处理、综合专业实验</td>
            <td><strong>CSE</strong> 强化学习 / 计算机视觉 / 操作系统(并发与实时线程)</td>
            <td>完成 <strong>L3 视触觉+六维力VLA装配</strong> + 启动南山实习/海外暑研套磁</td>
          </tr>
          <tr>
            <td><strong>大四上下<br/>(2028–29)</strong></td>
            <td>毕业设计（直接做L4特种巡检或产线数据工厂旗舰课题）</td>
            <td>按需旁听嵌入式RTOS/高级机器人专题，专注顶会论文与面试</td>
            <td>产出 <strong>ICRA/IROS/CoRL</strong> 投稿 + 视频Portfolio + 收割Offer</td>
          </tr>
        </tbody>
      </table>

      <h2 class="amber">2. 大二小白“低门槛进组”四步攻略（大二下期中前完成）</h2>
      <div class="grid-2" style="margin-bottom:2mm;">
        <div class="card card-accent-cn">
          <h3>瞄准哪些校内团队？</h3>
          <p class="small">优先锁定AIM学院<strong>ACT Lab（在世界人形机器人运动会、多模态灵巧手抓取、RL控制频获佳绩）</strong>、多智能体与无人系统课题组、以及CSE/MEE具身操作与特种机器人PI。大二下提前进组比大三进组整整多出18个月真机复利！</p>
        </div>
        <div class="card card-accent-us">
          <h3>怎么避免沦为“打杂标注员”？</h3>
          <p class="small">不要空手发邮件！先花4周做出 <strong>L1最小闭环Demo（GitHub仓库+15秒视频）</strong>作为敲门砖。进组前2个月主动承担真机标定、力控底层驱动、ROS2通信或仿真环境搭建，证明“既能焊线调PID又能写C++/PyTorch”后，立刻申请独立负责一个Sim2Real或力控子模块。</p>
        </div>
      </div>

      <h2 class="teal">3. 大二小白“每周15小时课外自学与实战”防挂科作息模板</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:15%;">时间区块</th>
            <th style="width:14%;">每周耗时</th>
            <th style="width:38%;">固定执行内容（严格执行，拒绝碎片化刷视频）</th>
            <th style="width:33%;">每周硬性验收产出（微交付）</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>周二 / 周四晚</strong></td>
            <td class="mono"><strong>4 小时</strong></td>
            <td><strong>硬核理论与公开课：</strong>看1节 MIT 6.8210 或 B站 DR_CAN，手推动力学/LQR/阻抗控制公式并整理Markdown笔记。</td>
            <td>1份带公式推导与物理直觉总结的笔记（存入个人知识库）。</td>
          </tr>
          <tr>
            <td><strong>周三晚</strong></td>
            <td class="mono"><strong>2 小时</strong></td>
            <td><strong>精读论文/读源码：</strong>按阶段精读1篇工业闭环论文或1个开源模块（如Pinocchio/ros2_control/legged_gym核心文件）。</td>
            <td>画出模块数据流框图 + 记录3个关键参数或工程实现细节。</td>
          </tr>
          <tr>
            <td><strong>周六全天</strong></td>
            <td class="mono"><strong>6 小时</strong></td>
            <td><strong>无干扰项目深潜（核心战力）：</strong>集中写C++/Python代码、调MuJoCo/Isaac Lab仿真或实验室真机Debug。</td>
            <td>至少1次完整可运行的 Git Commit + 录制仿真/真机曲线或短视频。</td>
          </tr>
          <tr>
            <td><strong>周日下午</strong></td>
            <td class="mono"><strong>3 小时</strong></td>
            <td><strong>复盘与文档化：</strong>整理本周Bug日志（如发散原因/延迟瓶颈）、更新个人GitHub README并规划下周单点突破。</td>
            <td>执行<strong>“周五/周日微交付协议”</strong>：绝不让一周颗粒无收。</td>
          </tr>
        </tbody>
      </table>

      <div class="thesis-box" style="margin-top:1.5mm;">
        <strong>红线铁律：</strong>大二阶段<strong>GPA是所有升学/保研/顶校PhD的入场券</strong>。若期中/期末周课业压力大，允许暂停课外项目2周保GPA（目标3.75+），绝不为了熬夜调Bug导致核心数学或控制挂科。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 4: SELF-STUDY RESOURCES PART 1 (L0-L1) ====================
    h, f = chrome("PART 03", "科学自学资源库（上）：L0–L1 底座与技能树", 4)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">SELF-STUDY CURRICULUM PART I // FOUNDATIONS: MATH, CONTROL, C++ &amp; REAL-TIME SYSTEMS</span>
          <h1>科学自学资源库（上）：L0–L1 控制动力学、C++实时系统与四层技能树</h1>
        </div>
        <div class="tag">L0–L1 筑基资源</div>
      </div>

      <p>大二小白切入工业与特种物理AI最容易犯的错，是<strong>跳过C++、刚体动力学与实时通信直接去跑大模型</strong>——结果一碰真机就关节震荡、撞机报错。请严格自底向上按以下四层工程技能树逐级打通。</p>

      <div class="chart-wrap">
        {ch.svg_skill_tree_path_a()}
      </div>

      <h2 class="blue">L0 → L1 阶段精选“防劝退”优质自学资源清单（大二寒假 – 大二下，共4–5个月）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:14%;">学习模块</th>
            <th style="width:36%;">精选高质量公开课 / 教材 / 开源仓库</th>
            <th style="width:26%;">小白必攻克的底层硬核概念</th>
            <th style="width:24%;">通关自测标准（验收）</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>L0.1 工具与<br/>双语编程</strong><br/><span class="small">第1–4周</span></td>
            <td>• <strong>MIT Missing Semester</strong> (Linux/Shell/Git/Vim)<br/>• <strong>Cherno C++</strong> (B站/YouTube) + <strong>Eigen3</strong> 官方教程<br/>• <strong>PyTorch 60-Min Blitz</strong> + Docker基础</td>
            <td>双系统Ubuntu环境、CMake编译链接、智能指针/多线程锁、矩阵库Eigen、Git分支管理</td>
            <td>能在Ubuntu下用CMake编译调用Eigen的C++程序，并用Docker封装隔离环境。</td>
          </tr>
          <tr>
            <td><strong>L0.2 控制论<br/>与状态估计</strong><br/><span class="small">第5–10周</span></td>
            <td>• <strong>B站 DR_CAN</strong>（经典控制/现代控制/LQR/卡尔曼滤波/MPC 全系列神课）<br/>• <strong>《Probabilistic Robotics》</strong>(Thrun) 前4章</td>
            <td>状态空间方程、能控能观、LQR权重调节、扩展卡尔曼滤波(EKF)、模型预测控制(MPC)</td>
            <td>用Python/C++从零手写倒立摆LQR与一维/二维卡尔曼滤波，画出收敛曲线。</td>
          </tr>
          <tr>
            <td><strong>L1.1 机器人<br/>动力学建模</strong><br/><span class="small">第11–16周</span></td>
            <td>• <strong>Modern Robotics</strong> (Kevin Lynch 公开课+开源PDF)<br/>• <strong>MIT 6.8210 Underactuated Robotics</strong> (Russ Tedrake)<br/>• <strong>ETH RSL《Robot Dynamics》</strong>讲义 + <span class="mono">stack-of-tasks/pinocchio</span></td>
            <td>SE(3)/SO(3)李群变换、雅可比矩阵、拉格朗日动力学、正逆运动学、重力补偿、接触力映射</td>
            <td>用 <strong>Pinocchio (C++)</strong> 加载6轴机械臂URDF，实时计算雅可比与重力补偿力矩。</td>
          </tr>
          <tr>
            <td><strong>L1.2 实时通信<br/>与总线控制</strong><br/><span class="small">第17–20周</span></td>
            <td>• <strong>古月居 ROS2 21讲</strong> &amp; <strong>FishROS (鱼香ROS)</strong><br/>• <span class="mono">ros-controls/ros2_control</span> 官方架构文档<br/>• Linux <span class="mono">PREEMPT_RT</span> 实时内核与 EtherCAT/CAN-FD 概念</td>
            <td>ROS2 Topic/Service/Action、TF树、硬件抽象接口(Hardware Interface)、1kHz控制环抖动(Jitter)</td>
            <td>搭建ROS2节点实现500Hz–1kHz模拟力矩闭环通信，并测量循环周期抖动分布。</td>
          </tr>
        </tbody>
      </table>

      <div class="thesis-box amber" style="margin-top:1.4mm;">
        <strong>小白避坑提醒：</strong>看 DR_CAN 和 Modern Robotics 时<strong>千万不要只当“电子榨菜”躺着看</strong>！每看完一节，必须亲手把推导出的公式敲成20行Python或C++代码，把位置/力矩响应曲线画出来——只有调过发散的参数，控制论才真正长在你身上。
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 5: SELF-STUDY RESOURCES PART 2 (L2-L3) ====================
    h, f = chrome("PART 03", "科学自学资源库（下）：L2–L3 仿真、触觉WAM与特种SLAM", 5)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">SELF-STUDY CURRICULUM PART II // SIM2REAL, TACTILE VLA, EDGE INFERENCE &amp; SPECIAL SLAM</span>
          <h1>科学自学资源库（下）：L2–L3 GPU仿真、视触觉VLA、特种SLAM与硬件阶梯</h1>
        </div>
        <div class="tag">L2–L3 进阶资源</div>
      </div>

      <h2 class="blue">1. L2 → L3 核心开源仓库与前沿课程矩阵（大二暑期 – 大三下）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:16%;">核心技术域</th>
            <th style="width:42%;">2026 必刷 GitHub 仓库与顶级课程</th>
            <th style="width:42%;">精读与实操核心任务（直指工业/特种闭环）</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>GPU并行仿真<br/>与Sim2Real RL</strong></td>
            <td>• <span class="mono">isaac-sim/IsaacLab</span> &amp; <span class="mono">leggedrobotics/legged_gym</span><br/>• <span class="mono">unitreerobotics/unitree_rl_gym</span> &amp; <span class="mono">google-deepmind/mujoco</span><br/>• <strong>UC Berkeley CS285</strong> (重点刷PPO/SAC/Offline RL章节)</td>
            <td>掌握并行环境封装、奖励函数塑形(Reward Shaping)、摩擦/质心/电机延迟<strong>域随机化(DR)</strong>、以及策略导出ONNX后C++部署接口。</td>
          </tr>
          <tr>
            <td><strong>视触觉灵巧手<br/>与WAM/VLA</strong></td>
            <td>• <span class="mono">huggingface/lerobot</span> &amp; <span class="mono">Physical-Intelligence/openpi</span><br/>• <span class="mono">NVIDIA/Isaac-GR00T</span> &amp; <span class="mono">nvidia-cosmos</span><br/>• 开源视触觉：<strong>GelSight Mini / DIGIT</strong> 图像处理生态</td>
            <td>复现Diffusion Policy / ACT / Flow Matching连续动作块生成；将腕部六维力或指尖触觉特征编码接入策略，并与底层1kHz阻抗环解耦融合。</td>
          </tr>
          <tr>
            <td><strong>端侧实时部署<br/>与安全边界</strong></td>
            <td>• <strong>NVIDIA TensorRT</strong> (FP8/FP4量化) &amp; <strong>Jetson Orin/Thor</strong>文档<br/>• <strong>CBF (Control Barrier Functions)</strong> 工业安全控制教程</td>
            <td>学会用TensorRT将策略推理延迟压至20ms以内，并在C++底层写死关节力矩限幅、工作包络CBF截断与看门狗(Watchdog)急停。</td>
          </tr>
          <tr>
            <td><strong>无GPS特种<br/>SLAM与合规</strong></td>
            <td>• <span class="mono">hku-mars/FAST-LIO2</span> (紧耦合LiDAR-IMU里程计神库)<br/>• 了解 <strong>ATEX/IECEx防爆</strong>、<strong>ISO Class 3–4洁净</strong>、<strong>ISO 10218</strong></td>
            <td>理解退化场景（昏暗走廊/粉尘/地下矿道）中IMU预积分与ikd-Tree建图原理；建立“工业合规左移”与TCO节拍意识。</td>
          </tr>
        </tbody>
      </table>

      <div class="grid-2" style="margin-top:1.8mm; margin-bottom:2mm;">
        <div class="card card-accent-cn">
          <h3>2. 路径A 必读8篇工业与特种里程碑论文（由浅入深）</h3>
          <ul class="clean small">
            <li><strong>入门必读：</strong>① <em>Learning to Walk in Minutes Using Massively Parallel Deep RL</em> (ETH RSL, legged_gym开山)；② <em>FAST-LIO2</em> (港大MaRS Lab, 紧耦合激光惯导SLAM圣经)。</li>
            <li><strong>进阶操作：</strong>③ <em>Diffusion Policy</em> (Chi et al., 连续动作多模态分布)；④ <em>ACT / ALOHA</em> (双臂低成本遥操)；⑤ <em>GelSight</em> 视触觉滑移检测与力控插装系列。</li>
            <li><strong>2026前沿闭环：</strong>⑥ <em>π₀: A Vision-Language-Action Flow Model</em> (PI)；⑦ <em>NVIDIA GR00T 2 / Cosmos</em> 技术报告；⑧ <em>ANYmal Parkour / Perceptive Locomotion</em> (ETH RSL极限地形)。</li>
          </ul>
        </div>
        <div class="card card-accent-kr">
          <h3>3. 小白硬件投入“零浪费”四级阶梯</h3>
          <ul class="clean small">
            <li><strong>第1级（¥0 · 个人笔记本）：</strong>装Ubuntu双系统 + MuJoCo + Pinocchio + ROS2，足够跑完整个L0–L1控制与动力学实验。</li>
            <li><strong>第2级（¥0 · 学校/云端GPU）：</strong>申请南科大超算/实验室RTX 4090节点（或AutoDL按小时租卡），专攻Isaac Lab大规模并行Sim2Real。</li>
            <li><strong>第3级（¥500–1,800 · 桌面级真机）：</strong>自攒千元级 <strong>SO-ARM100</strong> 舵机臂或二手单轴FOC无刷电机套件，亲手体验真实摩擦力、延迟与力矩限幅。</li>
            <li><strong>第4级（¥0 · 实验室/实习真机）：</strong>大二下/大三凭L1/L2作品进组或进南山企业，免费上手数十万元级宇树Go2/G1、协作臂与六维力传感器！</li>
          </ul>
        </div>
      </div>

      <div class="card-dark" style="padding:2.6mm 3.8mm;">
        <div style="font-size:8.6pt; font-weight:700; color:#F59E0B; margin-bottom:1mm;">★ 路径A 专属自学心法：“真假闭环”自检三问</div>
        <p class="small" style="margin:0;">每学完一个算法或做完一个实验，逼自己回答：① <strong>如果不小心把目标物推偏2cm，我的系统能靠力/触/视觉在线纠偏吗？</strong> ② <strong>把网线拔掉，它能在端侧以多少Hz稳定跑？</strong> ③ <strong>如果电机堵转或撞到人，底层C++能在1ms内柔顺退让吗？</strong> 这三问就是你与90%纯调参学生的分水岭。</p>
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
          <span class="kicker">PROGRESSIVE HANDS-ON PROJECTS (PART I) // LEVEL 1 (EASY) &amp; LEVEL 2 (MEDIUM)</span>
          <h1>值得认真钻研的阶梯项目（上）：L1 阻抗力控闭环 &amp; L2 轮足/四足 Sim2Real</h1>
        </div>
        <div class="tag">L1–L2 项目蓝图</div>
      </div>

      <p>工业与特种物理AI绝不能靠“刷LeetCode”或“复现玩具分类器”拿到顶尖Offer。以下四个项目按<strong>“易→中→难→旗舰”</strong>严格递进，前两项帮你大二到大三上建立硬核工程肌肉，直接作为进组与实习的核武器。</p>

      <div class="proj-card" style="border-left:4px solid #0F766E;">
        <div class="proj-head">
          <div class="proj-title">项目 L1（易·入门筑基）：C++ 1kHz 机械臂动力学与柔顺阻抗控制最小闭环</div>
          <div class="proj-meta"><span class="badge b-kr">大二下 · 6–8周</span><span class="badge b-slate">硬件 ¥0–500</span></div>
        </div>
        <div class="grid-2">
          <div>
            <p class="small"><strong>为什么值得钻研？</strong>这是工业物理AI的“Hello World”兼面试必考基本功。传统位置控制(PID)碰到硬物会直接撞碎器件或烧电机；<strong>阻抗/导纳控制</strong>让机械臂像弹簧阻尼器一样柔顺贴合表面，是3C装配与人机协作的底层灵魂。</p>
            <p class="small"><strong>核心技术栈：</strong><span class="mono">C++17 + Eigen + Pinocchio + MuJoCo + ROS2</span>（可选配1个百元级FOC无刷电机或低成本舵机臂真机验证）。</p>
          </div>
          <div>
            <p class="small"><strong>分步攻坚路线：</strong><br/>
            ① Week 1–2：在MuJoCo加载UR5/Franka模型，用Pinocchio算出正逆解与重力补偿项 <span class="mono">g(q)</span>；<br/>
            ② Week 3–4：用C++实现笛卡尔空间 <strong>1kHz 阻抗控制器</strong> <span class="mono">τ = Jᵀ[K(x_d−x)−Dẋ] + g(q)</span>，加入关节力矩硬限幅；<br/>
            ③ Week 5–6：模拟“桌面恒力擦拭”与“突发外力撞击”场景，测试刚度矩阵 <span class="mono">K</span> 与阻尼 <span class="mono">D</span> 的稳定性边界；<br/>
            ④ Week 7–8：整理C++代码为标准ROS2包，输出实时周期抖动与接触力跟踪曲线。</p>
          </div>
        </div>
        <div style="background:#F0FDFA; border:1px solid #99F6E4; border-radius:3px; padding:1.4mm 2.4mm; margin-top:1mm;" class="small">
          <strong>硬性验收标准 &amp; 简历包装：</strong>控制环稳定运行在 <strong>1kHz（抖动 &lt;0.2ms）</strong>；施加10N突发冲击力时末端顺从退让且恢复无超调振荡。<strong>简历话术：</strong>“基于C++/Pinocchio从零构建1kHz笛卡尔柔顺阻抗控制框架，实现接触力误差&lt;0.8N与碰撞安全限幅，可直接作为上层VLA底层安全执行环。”
        </div>
      </div>

      <div class="proj-card" style="border-left:4px solid #1D4ED8; margin-bottom:1.5mm;">
        <div class="proj-head">
          <div class="proj-title">项目 L2（中·进阶实战）：基于 Isaac Lab 的轮足/四足抗扰动盲走与零样本 Sim2Real</div>
          <div class="proj-meta"><span class="badge b-us">大三上 · 8–10周</span><span class="badge b-slate">单卡 RTX 4090</span></div>
        </div>
        <div class="grid-2">
          <div>
            <p class="small"><strong>为什么值得钻研？</strong>逐际动力、云深处、宇树、ETH RSL的看家本领就是<strong>大规模GPU强化学习运控 + 零样本Sim2Real</strong>。完整做完这个项目，你将彻底打通“物理仿真→域随机化→Sim2Sim验证→ONNX部署”全链路，面试国内一线具身独角兽实习几乎降维打击。</p>
            <p class="small"><strong>核心技术栈：</strong><span class="mono">Isaac Lab / unitree_rl_gym + RSL_RL (PPO) + MuJoCo (Sim2Sim) + ONNX/C++</span>。</p>
          </div>
          <div>
            <p class="small"><strong>分步攻坚路线：</strong><br/>
            ① Week 1–2：在单张4090上跑通宇树Go2或轮足模型4096并发环境PPO平地行走，读懂观测空间、动作缩放与奖励项；<br/>
            ② Week 3–5：引入<strong>课程学习地形</strong>（15cm台阶、20°斜坡、碎石）与<strong>大规模域随机化</strong>（地面摩擦0.2–1.2、机身质量±20%、电机PD延迟、随机外推力）；<br/>
            ③ Week 6–8：做严谨的<strong>Sim2Sim零样本迁移评测</strong>（把Isaac Lab策略无微调直接丢进MuJoCo求解器），定位并修复姿态发散问题；<br/>
            ④ Week 9–10：导出ONNX模型，编写C++ 500Hz推理与安全保护节点（若进组有真机则直接上Go2实测）。</p>
          </div>
        </div>
        <div style="background:#EFF6FF; border:1px solid #BFDBFE; border-radius:3px; padding:1.4mm 2.4mm; margin-top:1mm;" class="small">
          <strong>硬性验收标准 &amp; 简历包装：</strong>在MuJoCo Sim2Sim评测中，面对随机摩擦与侧面150N瞬时踹击，连续行走成功率 <strong>≥92%</strong>，并给出各域随机化参数的消融实验表。<strong>简历话术：</strong>“基于Isaac Lab搭建4096并行复杂地形强化学习训练管线，引入电机延迟与负载域随机化，实现Isaac→MuJoCo零样本Sim2Sim 92%+通过率及500Hz C++推理部署。”
        </div>
      </div>

      <div class="thesis-box" style="margin-top:1mm;">
        <strong>阶段检查点：</strong>大三上学期末只要你手里握着 <strong>L1 + L2 两个开源仓库和一镜到底演示视频</strong>，你已经具备了敲开南科大顶级具身实验室、以及冲刺大疆/逐际/众擎日常实习的硬通货实力！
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
          <span class="kicker">PROGRESSIVE HANDS-ON PROJECTS (PART II) // LEVEL 3 (HARD) &amp; LEVEL 4 (CAPSTONE)</span>
          <h1>值得认真钻研的阶梯项目（下）：L3 视触觉VLA装配 &amp; L4 特种/数据工厂旗舰</h1>
        </div>
        <div class="tag">L3–L4 旗舰蓝图</div>
      </div>

      <div class="chart-wrap">
        {ch.svg_project_ladder("path_a")}
      </div>

      <div class="proj-card" style="border-left:4px solid #D95D24;">
        <div class="proj-head">
          <div class="proj-title">项目 L3（难·硬核攻坚）：视触觉+六维力“力-位混合 VLA”柔性精密装配闭环</div>
          <div class="proj-meta"><span class="badge b-cn">大三下 · 10–12周</span><span class="badge b-slate">千元臂/实验室</span></div>
        </div>
        <div class="grid-2">
          <div>
            <p class="small"><strong>工业价值：</strong>直击3C电子与汽车线束最赚钱的痛点（FPC排线、微连接器、异形件插装）。纯视觉在手眼遮挡下极易插歪压碎，唯有<strong>“System 2 (20–50Hz VLA) + System 1 (1kHz力控阻抗)”双速率融合</strong>才能跑通工业闭环。</p>
            <p class="small"><strong>技术栈：</strong><span class="mono">SO-ARM100/实验室臂 + LeRobot / openpi (π₀) + 触觉/力传感器 + 1kHz阻抗内环</span>。</p>
          </div>
          <div>
            <p class="small"><strong>核心步骤：</strong>① 搭建双目相机+低成本触觉/电流力估计采集平台，遥操收集80–120条精密插装/柔性分拣轨迹；② 微调ACT/Diffusion Policy或openpi模型，输入图像+力觉状态输出连续动作块；③ 接入L1编写的<strong>1kHz阻抗安全环</strong>（接触力&gt;15N即柔顺退让）；④ 刻意制造<strong>来料偏移2cm、强逆光、人工拨偏扰动</strong>，实测在线纠偏成功率。</p>
          </div>
        </div>
        <div style="background:#FFF7ED; border:1px solid #FED7AA; border-radius:3px; padding:1.2mm 2.2mm; margin-top:1mm;" class="small">
          <strong>验收标准：</strong>对比“纯视觉开环VLA”与“力-位混合双环VLA”，证明在2cm遮挡扰动下插装成功率从&lt;45%提升至<strong>&gt;85%</strong>，且零器件压损；录成20秒一镜到底不剪辑视频置顶GitHub主页。
        </div>
      </div>

      <div class="proj-card" style="border-left:4px solid #0B132B; margin-bottom:1.2mm;">
        <div class="proj-head">
          <div class="proj-title">项目 L4（旗舰·毕设/顶会级 · 二选一）：无GPS特种巡检原型 OR 产线失败回流数据工厂</div>
          <div class="proj-meta"><span class="badge b-navy">大三暑–大四 · 12–16周</span><span class="badge b-slate">实验室/实习平台</span></div>
        </div>
        <div class="grid-2">
          <div class="card" style="padding:1.8mm 2.4mm; background:#F8FAFC;">
            <h3 style="color:#0F766E;">方向 L4-A（特种极端路线）：无GPS退化环境自主巡检系统</h3>
            <p class="small"><strong>对标：</strong>ETH ANYmal X / 云深处X30。<br/>
            <strong>实战内容：</strong>在校园地下车库/昏暗楼梯/狭窄管廊，基于 <strong>FAST-LIO2 (3D LiDAR+IMU)</strong> 跑通完全脱离GPS与Wi-Fi的实时建图与自主导航；叠加端侧轻量视觉/红外异常检测模型（识别仪表读数或热斑），在Jetson上<strong>拔掉网线</strong>完成端侧全离线巡检与本地缓存回传闭环。</p>
          </div>
          <div class="card" style="padding:1.8mm 2.4mm; background:#F8FAFC;">
            <h3 style="color:#1D4ED8;">方向 L4-B（工业产线路线）：产线失败驱动 Sim2Real 数据工厂</h3>
            <p class="small"><strong>对标：</strong>Figure/Tesla工业数据飞轮。<br/>
            <strong>实战内容：</strong>构建自动化闭环流水线：① 真机抓取滑脱/卡死时触发 <strong>Shadow Buffer</strong> 自动录制前5秒全传感器ROS Bag；② 反演故障物体位姿并自动导入Isaac Lab USD场景；③ GPU批量扩增1,000组摩擦/光照/偏位扰动合成数据；④ 增量微调策略并OTA回传真机，验证长尾失败率下降曲线。</p>
          </div>
        </div>
      </div>

      <div class="thesis-box amber" style="margin-top:0.8mm;">
        <strong>一箭三雕策略：</strong>L4项目既可以作为<strong>南科大本科毕业设计</strong>，也可以直接提炼为 <strong>ICRA / IROS / CoRL 论文投稿</strong>，更是申请 ETH Zürich、CMU RI 或面试深圳头部具身独角兽核心架构岗的终极敲门砖！
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 8: CAREER PLANNING PART 1 - GRADUATE SCHOOL ====================
    h, f = chrome("PART 05", "未来生涯发展规划（上）：全球顶校深造与套磁实战", 8)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CAREER &amp; GRADUATE STRATEGY PART I // GLOBAL TOP LABS FOR CLOSED-LOOP PHYSICAL AI</span>
          <h1>未来生涯发展规划（上）：2028–2031 全球工业与特种物理AI深造矩阵</h1>
        </div>
        <div class="tag">深造与套磁战略</div>
      </div>

      <p>面向工业与特种物理AI闭环，本科毕业后<strong>强烈建议攻读高含金量硕士或全奖PhD</strong>（或进入头部量产企业核心团队后再深造），因为该领域的核心壁垒（复杂非线性控制、多指触觉、特种自治）需要系统化的真机科研沉淀。以下是为路径A精准筛选的五大高ROI深造靶点：</p>

      <table class="compact">
        <thead>
          <tr>
            <th style="width:18%;">靶向院校 / 项目</th>
            <th style="width:24%;">领衔PI与工业/特种王牌方向</th>
            <th style="width:24%;">资助与成本性价比</th>
            <th style="width:34%;">南科大AIM学生精准破冰攻略</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>ETH Zürich</strong><br/>RSL / ASL <span class="badge b-eu">特种圣殿</span></td>
            <td><strong>Marco Hutter</strong> (ANYmal防爆四足)、Roland Siegwart (矿洞/地下自主探索)</td>
            <td>MSc学费仅<strong>~1,500 CHF/年</strong>；PhD全薪全欧最高（极高ROI）</td>
            <td><strong>路径A第一梦校！</strong>极看重刚体动力学、C++/ROS2工程与L2/L4实战录像；大三上11月冲刺暑研。</td>
          </tr>
          <tr>
            <td><strong>CMU RI</strong><br/>MSR / MRSD <span class="badge b-us">工业全能</span></td>
            <td><strong>Guanya Shi</strong> (敏捷全身控制)、Nancy Pollard (触觉灵巧手)、S. Scherer (矿洞/特种)</td>
            <td>PhD全奖；MRSD偏工业量产交付，MS自费约$75K/年但回本极快</td>
            <td>对工科硬核动手背景极其友好；MRSD直通Figure/Tesla/Boston Dynamics，务必展示真机视频。</td>
          </tr>
          <tr>
            <td><strong>MIT / UCSD /<br/>Georgia Tech</strong></td>
            <td>MIT (<strong>Russ Tedrake</strong> 欠驱动)；UCSD (苏昊/王小龙 GR00T合作)；GT IRIM (外骨骼/控制)</td>
            <td>PhD全奖($40K–$52K/年)；GT MS Robotics学费亲民且与AIM课表100%对齐</td>
            <td><strong>黄金中坚梯队！</strong>认可南科大英文教学与早进组经历，UCSD/GT录取性价比极高。</td>
          </tr>
          <tr>
            <td><strong>KAIST / SNU</strong><br/><span class="badge b-kr">亚洲全奖高地</span></td>
            <td>KAIST (HUBO人形、KIST联合、Jemin Hwangbo)；SNU (触觉灵巧手与三星/现代产线)</td>
            <td><strong>近乎100%免学费+月津贴</strong>，全英授课，零家庭经济压力</td>
            <td>直接邮件套磁教授+附Isaac Lab/C++录像；毕业可借现代/BD走廊赴美或携顶会回国。</td>
          </tr>
          <tr>
            <td><strong>南科大AIM直博 /<br/>清北上交保研</strong></td>
            <td>南科大ACT Lab/段广仁全驱控制团队；清华/北大/上交具身与工业智能制造团队</td>
            <td>全公费+深圳/大厂联合培养补助，天然享有最密集产线与真机</td>
            <td>若计划扎根深圳大湾区拿高PPP回报，<strong>校内/清北硕博 + 南山头部企业联培</strong>是极致务实解。</td>
          </tr>
        </tbody>
      </table>

      <h2 class="amber">大二→大四深造与求职关键时间轴（精确到季度）</h2>
      <div class="grid-4" style="margin-bottom:2mm;">
        <div class="card card-accent-navy">
          <div class="mono" style="font-size:7.3pt; color:#0B132B; font-weight:700;">2027 Q1–Q2 (大二下)</div>
          <h3>筑基与进组</h3>
          <p class="small">保GPA ≥ 3.75；做完L1阻抗控制；携带Demo进校内实验室；考出托福/雅思初战成绩。</p>
        </div>
        <div class="card card-accent-us">
          <div class="mono" style="font-size:7.3pt; color:#1D4ED8; font-weight:700;">2027 Q3–Q4 (大三上)</div>
          <h3>仿真与套磁</h3>
          <p class="small">完成L2轮足Sim2Real；11月–次年1月用视频Portfolio广发ETH/CMU/UCSD暑研套磁信。</p>
        </div>
        <div class="card card-accent-cn">
          <div class="mono" style="font-size:7.3pt; color:#D95D24; font-weight:700;">2028 Q1–Q3 (大三下/暑)</div>
          <h3>真机与实战</h3>
          <p class="small">完成L3视触觉VLA；暑期赴海外顶尖组暑研，或在深圳南山（逐际/众擎/大疆）做硬核实习。</p>
        </div>
        <div class="card card-accent-kr">
          <div class="mono" style="font-size:7.3pt; color:#0F766E; font-weight:700;">2028 Q4–2029 Q2 (大四)</div>
          <h3>顶会与收割</h3>
          <p class="small">完成L4旗舰项目并投ICRA/IROS/CoRL；12月递交海外硕博申请，同步收割保研或龙头SP Offer。</p>
        </div>
      </div>

      <div class="card card-accent-cn">
        <h3>路径A专属杀手锏：用“三大一镜到底视频 Portfolio”碾压纯文字简历</h3>
        <p class="small" style="margin:0;">工业与特种导师/VP最厌恶剪辑炫技！在你的 GitHub Pages 首页置顶<strong>3段20秒不剪辑一镜到底视频</strong>：① L2 复杂地形受外力踹击的零样本Sim2Real恢复录像；② L3 人工故意推偏零件后的视触觉+力控柔顺插装闭环；③ L4 拔掉网线后Jetson端侧运行FAST-LIO2或VLA的实时帧率与延迟曲线。附上这3段视频，海外套磁回复率与国内大厂面试通过率将跃升3倍以上。</p>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 9: CAREER PLANNING PART 2 - 10-YEAR ROADMAP & SHENZHEN ====================
    h, f = chrome("PART 05", "未来生涯发展规划（下）：2026–2035 十年职业与南山卡位", 9)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">CAREER STRATEGY PART II // 10-YEAR TRAJECTORY, SHENZHEN CORRIDOR &amp; DUE DILIGENCE</span>
          <h1>未来生涯发展规划（下）：2026–2035 十年职业跃迁、薪酬预期与湾区卡位</h1>
        </div>
        <div class="tag">十年职业与湾区</div>
      </div>

      <div class="chart-wrap">
        {ch.svg_career_comp_trajectory("path_a")}
      </div>

      <h2 class="blue">1. 2026–2035 十年四阶段职业跃迁与核心生态位</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:16%;">人生阶段</th>
            <th style="width:24%;">典型岗位 / 身份</th>
            <th style="width:32%;">必须建立的不可替代壁垒</th>
            <th style="width:28%;">代表标杆雇主（南山15km &amp; 全球）</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>2026–2029<br/>本科筑基期</strong></td>
            <td>南科大AIM本科生 / 实验室主力 / 具身日常实习生</td>
            <td>C++实时控制 + Isaac Lab Sim2Real + 至少1次真实产线/特种硬件联调经验。</td>
            <td><strong>南山15km：</strong>逐际动力、众擎、优必选、越疆、大疆、腾讯Robotics X、固高科技</td>
          </tr>
          <tr>
            <td><strong>2029–2031<br/>硕博/初阶期</strong></td>
            <td>名校硕博 或 运控/Sim2Real/灵巧手研发工程师</td>
            <td>独立主导1个完整物理闭环子系统（如1kHz力控装配或无GPS巡检模块），过MTBF可靠性关。</td>
            <td><strong>国内：</strong>宇树/智元/云深处/华为/比亚迪；<strong>欧美：</strong>Figure/BD/ANYbotics</td>
          </tr>
          <tr>
            <td><strong>2031–2033<br/>资深骨干期</strong></td>
            <td>Senior Physical AI / 具身系统架构师 (CN 50–90万+ / US $28–35万)</td>
            <td>打通“WAM认知 × 底层WBC/力控 × 端侧Thor部署 × 产线MES/合规认证”全栈接口。</td>
            <td>头部量产整机核心架构部、半导体AMHS装备龙头、跨国能源/矿山特种RaaS巨头</td>
          </tr>
          <tr>
            <td><strong>2033–2035<br/>定义者期</strong></td>
            <td>Principal Architect / 技术VP / 硬科技创业合伙人</td>
            <td>掌握客户ROI账本（替人/良率/防停机）、供应链BOM定价权与异构机器人集群调度体系。</td>
            <td>独立主导垂直赛道闭环产品（如触觉灵巧手/半导体CMM/防爆巡检RaaS）</td>
          </tr>
        </tbody>
      </table>

      <h2 class="amber">2. 五大高壁垒细分靶点（大三选定1条深扎三年，避开低维内卷）</h2>
      <div class="grid-3" style="margin-bottom:2mm;">
        <div class="card card-accent-cn">
          <h3>靶点 1：视触觉灵巧手与力控</h3>
          <p class="small">占整机BOM 20–30%，2027–2030爆发窗口；主攻微机电+视触觉滑移+1kHz柔顺插拔。</p>
        </div>
        <div class="card card-accent-us">
          <h3>靶点 2：工业WAM端侧与双环架构</h3>
          <p class="small">软件26–45% CAGR；主攻Flow Matching+TensorRT FP8端侧部署+EtherCAT/CBF安全兜底。</p>
        </div>
        <div class="card card-accent-kr">
          <h3>靶点 3：特种防爆/无GPS与半导体CMM</h3>
          <p class="small">毛利55%+且抗周期；主攻ATEX/ISO洁净合规、FAST-LIO2抗拒止巡检与微振动抑制。</p>
        </div>
      </div>

      <div class="card-dark" style="padding:2.5mm 3.6mm;">
        <div style="font-size:8.5pt; font-weight:700; color:#F59E0B; margin-bottom:0.8mm;">★ 未来求职/选组必带“六问反泡沫尽调清单”（淘汰90% PPT公司）</div>
        <p class="small" style="margin:0;">① 目前有多少台机器在<strong>真实工厂/极端现场连续双班考勤</strong>，MTBF几小时？ ② 末端用刚性夹爪还是带<strong>力/触反馈灵巧手</strong>？ ③ <strong>WAM/VLA推理是否100%运行在端侧</strong>、控制频率几Hz？ ④ 现场失败如何自动回流<strong>Sim2Real微调</strong>？ ⑤ 客户买单算的是替人账、良率账还是避免停机账？ ⑥ 我进组后能否碰<strong>真机硬件与底层C++控制链路</strong>？</p>
      </div>
      {f}
    </section>
    """)

    # ==================== PAGE 10: PATH A vs PATH B COMPARISON ====================
    h, f = chrome("PART 06", "路径A vs 路径B 全景对比与双轨切换决策指南", 10)
    pages.append(f"""
    <section class="page">
      {h}
      <div class="sec-banner">
        <div>
          <span class="kicker">DUAL-TRACK COMPARISON // INDUSTRIAL CLOSED-LOOP (PATH A) VS WORLD MODELS RESEARCH (PATH B)</span>
          <h1>双轨全景对比：路径A与路径B的相同底座、核心分岔与大二最优切换协议</h1>
        </div>
        <div class="tag">双轨战略对比</div>
      </div>

      <div class="chart-wrap">
        {ch.svg_radar_comparison()}
      </div>

      <h2 class="blue">1. 路径A 与 路径B 核心维度深度对照表（相同点 vs 不同点）</h2>
      <table class="compact">
        <thead>
          <tr>
            <th style="width:15%;">对比维度</th>
            <th style="width:27%;">两条路径的【共同底座】（相同之处）</th>
            <th style="width:29%;"><span class="badge b-cn">路径A</span> 工业与特种闭环全栈（不同之处）</th>
            <th style="width:29%;"><span class="badge b-eu">路径B</span> 世界模型与前沿算法（不同之处）</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>底层学科与<br/>工具底座</strong></td>
            <td>均依赖<strong>刚体动力学、控制论(MIT 6.8200/Modern Robotics)、PyTorch、GPU仿真(Isaac Lab/MuJoCo)及LeRobot</strong>。</td>
            <td>强偏向 <strong>C++17/Eigen、Pinocchio、ROS2 Control、PREEMPT_RT/EtherCAT</strong> 与端侧TensorRT量化。</td>
            <td>强偏向 <strong>PyTorch/JAX、隐空间表征(JEPA/DreamerV3/TD-MPC2)、Diffusion/Flow Matching与Cosmos视频生成</strong>。</td>
          </tr>
          <tr>
            <td><strong>核心解决的<br/>第一性问题</strong></td>
            <td>都在打通<strong>Sim2Real数据飞轮</strong>，让AI突破屏幕进入三维物理世界并解决真机数据稀缺。</td>
            <td>解决<strong>“确定性可靠性”</strong>：1kHz力控不压碎、MTBF&gt;2000h、断网无GPS自治、防爆/洁净合规与TCO回本。</td>
            <td>解决<strong>“跨本体通用智能”</strong>：隐空间因果预测、Zero-Shot泛化、样本效率3–5×提升与大规模合成数据引擎。</td>
          </tr>
          <tr>
            <td><strong>项目与简历<br/>核心硬通货</strong></td>
            <td>都极度看重<strong>GitHub开源仓库 + 定量消融实验 + 一镜到底真机/仿真视频</strong>，拒绝调包与PPT。</td>
            <td><strong>硬核系统交付：</strong>1kHz阻抗闭环、Sim2Sim抗踹恢复、力位混合装配、FAST-LIO2端侧离线巡检。</td>
            <td><strong>顶会级科研产出：</strong>CoRL/RSS/NeurIPS/ICLR一作、世界模型样本效率曲线、VLA跨任务泛化与数据引擎。</td>
          </tr>
          <tr>
            <td><strong>深造与雇主<br/>主阵地</strong></td>
            <td>均可申CMU/MIT/KAIST/清北，均可进入Figure/NVIDIA/宇树/智元等具身巨头。</td>
            <td><strong>深造：</strong>ETH RSL、CMU MRSD、GT；<strong>就业：</strong>深圳南山15km量产走廊（逐际/众擎/越疆/大疆）、云深处、ANYbotics。</td>
            <td><strong>深造：</strong>Stanford SAIL、Berkeley BAIR、NYU(LeCun)、MPI-IS；<strong>就业：</strong>PI(π₀)、Skild、World Labs、AMI、银河通用、字节。</td>
          </tr>
          <tr>
            <td><strong>薪酬结构与<br/>风险特征</strong></td>
            <td>均享25–45%跨赛道复合溢价；中国一线PPP留存率已达硅谷71%。</td>
            <td><strong>抗周期极强、现金流稳健：</strong>工业/特种刚需壁垒深，不易受单一模型路线洗牌影响，适合务实工程派。</td>
            <td><strong>估值与股权上限最高：</strong>通用大脑享软件级乘数($35–60万+)，但学术竞争极卷、需对冲技术路线分叉风险。</td>
          </tr>
        </tbody>
      </table>

      <div class="thesis-box amber" style="margin-top:1.5mm;">
        <strong>给南科大AIM大二小白的“最优双轨策略”（零后悔协议）：</strong><br/>
        <strong>① 大二全年（前12个月）完全不必强行二选一！</strong> 两条路径的L0–L1底座重合度高达<strong>75%</strong>（高GPA + 现代控制/动力学 + Linux/Python/C++ + MuJoCo/Isaac Lab + 进组）。<br/>
        <strong>② 大三上末期按“手感”精准分流：</strong>如果你在调真实电机、抠1kHz延迟、解决现场噪声与机械结构时热血沸腾，坚定主攻<strong>路径A</strong>；如果你对推演数学Loss、研究JEPA/世界模型架构、发NeurIPS/CoRL顶会更着迷，果断切入<strong>路径B</strong>——而你大二打下的控制与仿真底座，将成为两条路共同的王牌护城河！
      </div>
      {f}
    </section>
    """)

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>南科大自动化大二成长规划（路径A）：工业与特种物理AI闭环全栈版</title>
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
    compile_html_to_pdf(html, OUT_HTML, OUT_PDF, "path_a")
