# -*- coding: utf-8 -*-
"""
16-Page HTML Assembler, Zero-Overflow Auditor & Playwright PDF Compiler
for "AI时代大国竞合与个体跃迁：中美韩前沿产业、顶级深造与南科大自动化成长战略白皮书 (2026–2035)"
Enhanced Edition: Deep-Dive into KAIST Industry-Aligned Graduate Programs, Flagship Labs & Scholarships.
"""

import os
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
from styles import get_css
import charts


HUB_DIR = Path("/home/antigravity/ai_strategy_whitepaper_hub")
SCRIPTS_DIR = HUB_DIR / "scripts"
PREVIEW_DIR = SCRIPTS_DIR / "preview_pages"
HTML_OUT = SCRIPTS_DIR / "whitepaper_2026_kaist.html"
PDF_OUT_MAIN = Path("/home/antigravity/AI前沿产业调研与南科大自动化成长战略白皮书_2026.pdf")
PDF_OUT_HUB = HUB_DIR / "AI前沿产业调研与南科大自动化成长战略白皮书_2026.pdf"


def page_header(chapter_tag: str, title: str, right_meta: str = "SUSTech Automation × Global AI & KAIST Strategy (2026–2035)") -> str:
    return f"""
    <div class="page-header">
      <div class="header-left">
        <span class="chapter-tag">{chapter_tag}</span>
        <div class="page-title">{title}</div>
      </div>
      <div class="header-right">{right_meta}<br/>Obsidian Titanium Executive Edition · 2026.11</div>
    </div>
    """


def page_footer(page_num: int, section_summary: str) -> str:
    return f"""
    <div class="page-footer">
      <span>AI时代大国竞合与个体跃迁：中美韩前沿产业、KAIST顶级深造与南科大自动化成长战略白皮书</span>
      <span>{section_summary}</span>
      <span class="page-num">PAGE {page_num:02d} / 16</span>
    </div>
    """


def build_html() -> str:
    css = get_css()

    # =========================================================================
    # PAGE 01: COVER PAGE & EXECUTIVE DASHBOARD
    # =========================================================================
    p01 = f"""
    <section class="page cover-page" id="page-01">
      <div>
        <div class="cover-top-bar">
          <div>
            <span class="cover-badge">SUSTech AUTOMATION STRATEGIC INTELLIGENCE · 2026–2035</span>
            <span class="cover-badge" style="margin-left:6px; border-color:#38BDF8; color:#7DD3FC; background:rgba(56,189,248,0.15);">KAIST 顶级研究生项目深度专版</span>
          </div>
          <div style="font-size:7.8pt; color:#94A3B8; font-weight:600;">Version 2026.11 · Zero-Overflow A4 Executive Report</div>
        </div>

        <div class="cover-hero">
          <div class="cover-eyebrow">US · CHINA · SOUTH KOREA AI TRI-POLAR COMPETITION &amp; INDIVIDUAL LEAPFROG</div>
          <h1 class="cover-title">AI时代大国竞合与个体跃迁：<br/><span class="amber-hl">中美韩前沿产业、KAIST顶级深造与南科大自动化成长战略白皮书</span></h1>
          <div class="cover-subtitle">
            从 HBM4E/CXL 算力底座、Physical AI 具身机器人到多智能体系统 —— 深度拆解韩国科学技术院 (KAIST) 与三大产业深度绑定的顶级研究生院、旗舰实验室、奖学金体系及南科大自动化本科四年全栈跃迁路径
          </div>
        </div>

        <!-- 4 Core KPI Highlight Cards on Cover -->
        <div class="grid-4" style="margin-bottom:12px;">
          <div class="card dark-card" style="border-color:#334155; background:rgba(30,41,59,0.75);">
            <div class="kpi-num" style="color:#FBBF24;">81.0%</div>
            <div class="kpi-label" style="color:#CBD5E1;">2026 韩国双雄全球 HBM 份额</div>
            <div style="font-size:6.8pt; color:#94A3B8; margin-top:3px;">SK Hynix (54%) + Samsung (27%) 垄断 AI 内存墙命脉，KAIST 领衔 HBM5/HBF 与 CXL 4.0</div>
          </div>
          <div class="card dark-card" style="border-color:#334155; background:rgba(30,41,59,0.75);">
            <div class="kpi-num" style="color:#38BDF8;">$300M</div>
            <div class="kpi-label" style="color:#CBD5E1;">NVIDIA-KAIST 联合实验室</div>
            <div style="font-size:6.8pt; color:#94A3B8; margin-top:3px;">2026.07 落地金在哲 AI 大学院，亚洲首个英伟达高校联合实验室，5年每年$50M算力直通</div>
          </div>
          <div class="card dark-card" style="border-color:#334155; background:rgba(30,41,59,0.75);">
            <div class="kpi-num" style="color:#34D399;">42.195km</div>
            <div class="kpi-label" style="color:#CBD5E1;">KAIST RAIBO2 全球首创全马</div>
            <div style="font-size:6.8pt; color:#94A3B8; margin-top:3px;">机械系 RaiLab 四足机器人完成全马登上 2026.09《Nature》正刊；DRCD 电驱人形达 3.25m/s</div>
          </div>
          <div class="card dark-card" style="border-color:#334155; background:rgba(30,41,59,0.75);">
            <div class="kpi-num" style="color:#F43F5E;">94.0%</div>
            <div class="kpi-label" style="color:#CBD5E1;">KAIST 国际硕博全奖覆盖率</div>
            <div style="font-size:6.8pt; color:#94A3B8; margin-top:3px;">免除 955.9万韩元/学期学费 + 每月 100万~250万+ 韩元津贴，95% 英文授课，零地缘签证风险</div>
          </div>
        </div>

        <!-- Executive Structural Overview Box -->
        <div class="card dark-card" style="background:rgba(15,23,42,0.88); border:1px solid rgba(245,158,11,0.4); padding:10px 12px; margin-bottom:10px;">
          <div class="card-title" style="font-size:9.8pt; color:#FBBF24; margin-bottom:6px;">
            <span>核心战略判断：为什么“南科大自动化 + KAIST 顶级硕博”是 2026–2035 极具非对称优势的黄金跳板？</span>
            <span class="pill pill-amber">EXECUTIVE THESIS</span>
          </div>
          <div class="grid-3" style="gap:10px;">
            <div>
              <div style="font-size:8pt; font-weight:800; color:#38BDF8; margin-bottom:3px;">① 产业卡位：直击全球算力与具身双咽喉</div>
              <p style="font-size:7.3pt; color:#CBD5E1; line-height:1.38;">
                在 AI 时代，算力瓶颈已从单纯 GPU FLOPS 转移至<strong>高带宽存储 (HBM4E/HBF) 与 CXL 内存池化</strong>；而具身智能瓶颈在于<strong>高动态电机本体与接触隐式 MPC/强化学习融合控制</strong>。KAIST 正是这两大硬核赛道全球产学研转化率最高的学术中枢（孵化出三星控股的 Rainbow Robotics 与 CXL 独角兽 Panmnesia）。
              </p>
            </div>
            <div>
              <div style="font-size:8pt; font-weight:800; color:#FBBF24; margin-bottom:3px;">② 学科耦合：南科大自动化数理与硬件降维打击</div>
              <p style="font-size:7.3pt; color:#CBD5E1; line-height:1.38;">
                相比纯 CS 背景申请者在连续时间动力学、李雅普诺夫稳定性和硬件微架构上的短板，南科大自动化学生掌握状态空间控制 <span class="formula-inline" style="background:#1E293B; color:#FDE68A;">ẋ = Ax + Bu</span>、凸优化二次规划与 STM32/FPGA 底层驱动，高度契合 KAIST <strong>RaiLab、DRCD、CAMEL、TERA</strong> 等顶级实验室的招收偏好。
              </p>
            </div>
            <div>
              <div style="font-size:8pt; font-weight:800; color:#34D399; margin-bottom:3px;">③ 进退自如：零地缘阻碍的全球职业期权池</div>
              <p style="font-size:7.3pt; color:#CBD5E1; line-height:1.38;">
                攻读 KAIST 硕士即可获得全免学费与丰厚 RA 薪资（无需像美硕自费百万人民币或面临敏感专业签证拒签）。毕业后拥有三条高确定性通路：<strong>赴美顶尖名校博后/入职硅谷 NVIDIA &amp; Meta</strong>、<strong>回深圳大湾区领衔具身独角兽研发</strong>、或<strong>留韩进入 SK Hynix/三星拿高额利润分红</strong>。
              </p>
            </div>
          </div>
        </div>

        <!-- 16-Page Directory Table on Cover -->
        <div class="card dark-card" style="background:rgba(15,23,42,0.92); border:1px solid #334155; padding:8px 10px;">
          <div style="font-size:8.4pt; font-weight:800; color:#38BDF8; margin-bottom:5px;">白皮书 16 页全栈架构导览 (Table of Contents &amp; Analytical Blueprint)</div>
          <div class="grid-2" style="gap:10px; font-size:7.3pt; color:#E2E8F0;">
            <div>
              <div style="margin-bottom:2.5px;"><strong style="color:#FBBF24;">P01–P02 | 宏观战略篇：</strong>美中韩 AI 三极分工演进与五维能力雷达评估</div>
              <div style="margin-bottom:2.5px;"><strong style="color:#FBBF24;">P03–P05 | 三大产业篇：</strong>① HBM4E/CXL 半导体 ② Physical AI 机器人 ③ Agentic 大模型</div>
              <div style="margin-bottom:2.5px;"><strong style="color:#FBBF24;">P06–P07 | 薪酬与深造坐标：</strong>美中韩 Tier-1 薪资购买力 (PPP) 与全球名校深造 ROI 矩阵</div>
              <div style="margin-bottom:2.5px;"><strong style="color:#38BDF8;">P08 | KAIST 专章 (一)：</strong>AI 半导体大学院与 EE 旗舰项目 (TERA / CAMEL / PIM / CASYS)</div>
            </div>
            <div>
              <div style="margin-bottom:2.5px;"><strong style="color:#38BDF8;">P09 | KAIST 专章 (二)：</strong>机械系与跨学科 Robotics 项目 (RaiLab / DRCD / USR / 清华双硕士)</div>
              <div style="margin-bottom:2.5px;"><strong style="color:#38BDF8;">P10 | KAIST 专章 (三)：</strong>金在哲 AI 大学院 ($300M NVIDIA Lab) 与四大全额奖学金/申请时间轴</div>
              <div style="margin-bottom:2.5px;"><strong style="color:#34D399;">P11–P13 | 南科大实战篇：</strong>自动化课程精准映射、Y1–Y4 甘特图、RaiSim/qpSWIFT 开源必刷栈</div>
              <div style="margin-bottom:2.5px;"><strong style="color:#34D399;">P14–P16 | 跃迁与执行篇：</strong>KAIST 陶瓷信与面试指南、2026–2035 十年路径模拟与年度打分卡</div>
            </div>
          </div>
        </div>
      </div>

      <div class="page-footer" style="border-top-color:#334155; color:#94A3B8;">
        <span>Prepared for SUSTech School of Automation and Intelligent Manufacturing</span>
        <span>Persistent Skill Hub: /home/antigravity/ai_strategy_whitepaper_hub/</span>
        <span class="page-num" style="background:#F59E0B; color:#0F172A;">PAGE 01 / 16</span>
      </div>
    </section>
    """

    # =========================================================================
    # PAGE 02: MACRO TRI-POLAR AI LANDSCAPE (US - CHINA - SOUTH KOREA)
    # =========================================================================
    p02 = f"""
    <section class="page" id="page-02">
      {page_header("CHAPTER 01 · MACRO GEOPOLITICS & TRI-POLAR DIVISION OF LABOR", "第一章：2026–2035 美·中·韩 AI 三极产业竞合与结构性错位红利")}
      <div class="page-body">
        <div class="svg-box">
          {charts.chart_01_tri_polar_radar()}
        </div>

        <div class="grid-3">
          <div class="card" style="border-top:3px solid #0284C7;">
            <div class="card-title"><span>美国 (US)：算法原生与算力架构霸权</span><span class="pill pill-blue">Frontier Brain</span></div>
            <ul class="tight-list">
              <li><strong>前沿推理与多智能体协议定义者：</strong>OpenAI (o3/GPT-5)、Anthropic (Claude 4.5/MCP协议)、Google DeepMind 垄断顶层认知范式与全球企业级 SaaS 溢价。</li>
              <li><strong>具身世界模型与通用 VLA 标准：</strong>NVIDIA Cosmos + Isaac GR00T N2 与 Physical Intelligence (<span class="formula-inline">π<sub>0</sub> / π<sub>0.5</sub></span>) 构建跨本体视觉-语言-动作底座。</li>
              <li><strong>结构性短板：</strong>本土机电执行器制造昂贵、HBM 高带宽存储高度依赖韩国双雄（SK Hynix / Samsung），对中国籍理工研究生的签证审查持续收紧。</li>
            </ul>
          </div>

          <div class="card" style="border-top:3px solid #D97706;">
            <div class="card-title"><span>中国 (CN)：具身硬件全栈与高性价比开源</span><span class="pill pill-amber">Physical Body</span></div>
            <ul class="tight-list">
              <li><strong>全球具身机器人量产工厂：</strong>宇树 (Unitree G1/H1-2)、智元 (Agibot)、银河通用、优必选依托珠三角/长三角无框力矩电机、谐波减速器与激光雷达供应链，将人形 BOM 成本压至欧美 1/4。</li>
              <li><strong>高效率开源大模型统治力：</strong>DeepSeek 与阿里 Qwen 系列以极致 MoE 架构与强化蒸馏改写全球开源生态，赋能端侧与行业私有化部署。</li>
              <li><strong>结构性短板：</strong>先进制程与 HBM4/EUV 设备受限，国内大厂研发岗内卷剧烈，亟需兼具国际顶会视野与底层硬科技能力的复合型领军人才。</li>
            </ul>
          </div>

          <div class="card kaist-card">
            <div class="card-title"><span>韩国 (KR)：AI 存储咽喉与高动态机器人重镇</span><span class="pill pill-blue">Memory &amp; Mechatronics</span></div>
            <ul class="tight-list">
              <li><strong>全球 AI 算力底座“收税人”：</strong>没有韩国 HBM4/HBM4E 与 CXL 内存池化，硅谷万卡集群即刻停摆。SK Hynix 与三星在 2026 年狂揽创纪录超额利润，重金反哺高校芯片与架构实验室。</li>
              <li><strong>从 KAIST Hubo 到全球具身标准平台：</strong>KAIST 孵化的 Rainbow Robotics (已被三星控股并表) 推出的 RB-Y1 双臂平台成为 MIT/Berkeley/PI 训练 VLA 的全球标配硬件。</li>
              <li><strong>人才虹吸与跨国枢纽：</strong>韩国政府与财阀联合出资，NVIDIA 斥资 3 亿美元在 KAIST 设立亚洲首个联合实验室，向国际英才敞开全奖免学费大门。</li>
            </ul>
          </div>
        </div>

        <table class="exec-table">
          <thead>
            <tr>
              <th style="width:15%;">对比维度</th>
              <th style="width:28%;">美国 (硅谷 / 波士顿 / 西雅图)</th>
              <th style="width:28%;">中国 (深圳 / 杭州 / 北京 / 上海)</th>
              <th class="kaist-th" style="width:29%;">韩国 (大田 KAIST / 板桥 / 利川 / 首尔)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>核心垄断护城河</strong></td>
              <td>前沿闭源 Foundation Models、CUDA 生态、EDA 工具链、顶级风险投资</td>
              <td>具身机电全产业链响应速度 (深圳2小时硬件圈)、海量工业与消费应用场景</td>
              <td><strong>HBM4/HBM4E/CXL 3.2 存储芯片 (>81%份额)</strong>、特种双足/四足动态控制算法</td>
            </tr>
            <tr>
              <td><strong>代表企业与学术极点</strong></td>
              <td>NVIDIA, OpenAI, PI, Tesla | MIT, Stanford, CMU, UC Berkeley</td>
              <td>华为, 字节, 宇树, 智元, 大疆 | 清华, 南科大 (SUSTech), 浙大, 港科大</td>
              <td>SK Hynix, Samsung, NAVER, Rainbow Robotics, Panmnesia | <strong>KAIST (绝对核心)</strong>, SNU</td>
            </tr>
            <tr>
              <td><strong>对南科大自动化学生的战略价值</strong></td>
              <td>博士后或博士终极学术殿堂；但本科直申全奖 PhD 极卷，自费 MS 性价比走低</td>
              <td>大二至大四本土科研、大疆/科创竞赛与具身硬件打样大本营；毕业创业首选地</td>
              <td><strong>本科毕业攻读全奖 MS / PhD 的最高性价比跳板</strong>：全英文、高津贴、直连美韩顶级实验室</td>
            </tr>
          </tbody>
        </table>
      </div>
      {page_footer(2, "第一章：美中韩三极 AI 产业竞合格局与结构性人才套利空间")}
    </section>
    """

    # =========================================================================
    # PAGE 03: TRACK I - AI SEMICONDUCTOR, HBM4E/HBF & CXL MEMORY WALL
    # =========================================================================
    p03 = f"""
    <section class="page" id="page-03">
      {page_header("CHAPTER 02 · AI SEMICONDUCTOR, HBM4E/HBF & CXL MEMORY REVOLUTION", "第二章：赛道一 —— AI 半导体、HBM4E/HBF 三维存储与 CXL 内存池化革命")}
      <div class="page-body">
        <div class="svg-box">
          {charts.chart_02_hbm_bandwidth_and_share()}
        </div>

        <div class="grid-2">
          <div class="card">
            <div class="card-title"><span>1. 为什么“内存墙”决定了 2026–2030 大模型与具身推理上限？</span><span class="pill pill-amber">Memory Wall Physics</span></div>
            <ul class="tight-list">
              <li><strong>算力与带宽剪刀差：</strong>過去五年 GPU 张量算力 (FLOPS) 增长逾 100 倍，但片外 DRAM 带宽仅增长约 12 倍。在万亿参数 MoE 推理、长上下文 KV-Cache 与多智能体并发调用中，<strong>超过 70% 的能耗与延迟发生在数据搬运而非矩阵乘法</strong>。</li>
              <li><strong>HBM4 / HBM4E 架构剧变 (2025–2026)：</strong>堆栈层数从 12-Hi 跃升至 <strong>16-Hi</strong>，总线位宽翻倍至 <strong>2048-bit</strong>，单堆栈带宽突破 <strong>1.65–2.45 TB/s</strong>。更重要的是，HBM4 底层 Base Die 首次采用先进逻辑工艺 (TSMC N3P / Samsung 4nm)，允许客户嵌入自定义控制逻辑与近似计算单元。</li>
              <li><strong>从 HBM 到 3D HBF (High-Bandwidth Flash)：</strong>面对数 TB 级参数与海量检索记忆需求，KAIST 金正浩教授 (TERA Lab) 于 2026 年 2 月系统提出 <strong>HBF 高带宽闪存与 HBM 混合封装路线图</strong>，打破容量与带宽不可兼得的物理极限。</li>
            </ul>
          </div>

          <div class="card kaist-card">
            <div class="card-title"><span>2. CXL 3.2/4.0 内存解耦与 PIM 存算一体：KAIST 的全球统治力</span><span class="pill pill-blue">KAIST Hardware Edge</span></div>
            <ul class="tight-list">
              <li><strong>CXL (Compute Express Link) 打破整机内存孤岛：</strong>传统服务器为扩容显存不得不购买冗余 GPU。KAIST 郑明秀教授 (CAMEL Lab) 创立的 <strong>Panmnesia</strong> 研发出全球首款<strong>双位数纳秒延迟 CXL 3.2/4.0 控制器 IP 与端口路由交换芯片 (Port-Based Routing Fabric Switch)</strong>，支持 64+ 节点像单芯片一样共享 TB 级内存池，2026 年与 Meta 联名发表《Nature Reviews EE》并在 ISCA 2026 工业界专场轰动全场。</li>
              <li><strong>PIM (Processing-in-Memory) 与端侧机器人 NPU：</strong>在人形机器人与无人机机载端，功耗被严格限制在 15W–50W。KAIST AI 半导体大学院院长柳会俊 (Hoi-Jun Yoo) 团队将注意力算子直接嵌入 SRAM/DRAM 阵列内部，实现毫瓦级 VLA 视觉语言动作实时推理。</li>
            </ul>
          </div>
        </div>

        <table class="exec-table">
          <thead>
            <tr>
              <th style="width:18%;">核心技术分支</th>
              <th style="width:24%;">2026 国际工业界最新进展</th>
              <th class="kaist-th" style="width:30%;">KAIST 对应旗舰实验室与突破</th>
              <th style="width:28%;">南科大自动化学生切入技能栈</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>HBM4E / HBF 先进封装与信号完整性</strong></td>
              <td>SK Hynix HBM4 批量交付；三星于 2026.05 全球首发 HBM4E 采样；玻璃基板导入</td>
              <td><strong>TERA Lab (金正浩教授)</strong>：HBM 硅通孔 TSV 电磁建模、AI 驱动自动电源完整性 (PI/SI) 优化</td>
              <td>高频电磁场仿真、信号与系统、强化学习自动布线优化、PCB/封装热力学控制</td>
            </tr>
            <tr>
              <td><strong>CXL 3.2/4.0 内存池化与Scale-Up互联</strong></td>
              <td>Meta Vistara 与三星 CMM-D 规模部署；PCIe 6.4/7.0 + UALink 异构互联标准</td>
              <td><strong>CAMEL Lab (郑明秀教授 / Panmnesia)</strong>：CXL 交换芯片、ExPAND 智能预取器 (性能提升 9.0×–14.7×)</td>
              <td>Verilog/SystemVerilog、FPGA 原型验证 (Xilinx Ultrascale+)、Linux 内核内存管理</td>
            </tr>
            <tr>
              <td><strong>存算一体 (PIM) 与低功耗端侧 AI SoC</strong></td>
              <td>SK Hynix AiMX / 三星 HBM-PIM；韩国 K-Cloud 国家级 AI 半导体专项全面落地</td>
              <td><strong>PIM Center (柳会俊院长) &amp; CASYS Lab (朴钟世教授)</strong>：片上大模型推理芯片 + LLMServingSim 2.0</td>
              <td>数字集成电路设计、嵌入式软硬件协同加速、TVM/MLIR 编译器与模型量化裁剪</td>
            </tr>
          </tbody>
        </table>
      </div>
      {page_footer(3, "第二章：AI 半导体、HBM4E/HBF 与 CXL 内存池化架构深度解析")}
    </section>
    """

    # =========================================================================
    # PAGE 04: TRACK II - PHYSICAL AI, HUMANOIDS & LEGGED ROBOTICS
    # =========================================================================
    p04 = f"""
    <section class="page" id="page-04">
      {page_header("CHAPTER 03 · PHYSICAL AI, HUMANOID MASS PRODUCTION & LEGGED CONTROL", "第三章：赛道二 —— Physical AI、人形机器人量产竞速与高动态运动控制")}
      <div class="page-body">
        <div class="svg-box">
          {charts.chart_03_physical_ai_matrix()}
        </div>

        <div class="grid-2">
          <div class="card">
            <div class="card-title"><span>1. 2026 Physical AI 范式跃迁：从“脚本演示”到“通用 VLA + 极限动力学”</span><span class="pill pill-teal">Control × Learning</span></div>
            <ul class="tight-list">
              <li><strong>上肢灵巧操作：流匹配 VLA 模型统一感知与动作：</strong>以 Physical Intelligence <span class="formula-inline">π<sub>0</sub> / π<sub>0.5</sub></span> 为代表，将预训练视觉语言模型 (VLM) 与连续动作流匹配 (Flow Matching) 结合，以 50Hz 高频直接输出 14–20 自由度双臂关节力矩/位置指令，实现跨场景叠衣、装配与柔顺力控。</li>
              <li><strong>下肢与全身运动：深度强化学习 (RL) 与模型预测控制 (MPC) 深度耦合：</strong>纯端到端 RL 在极限负重、打滑与离散落脚点地形容易发生仿真到真实 (Sim-to-Real) 崩溃。2026 顶级范式采用<strong>接触隐式 MPC (Contact-Implicit MPC) 结合自研高速物理引擎 RL 策略</strong>，兼顾物理可解释稳定裕度与强鲁棒抗扰能力。</li>
            </ul>
          </div>

          <div class="card kaist-card">
            <div class="card-title"><span>2. 韩国与 KAIST 在全球具身智能版图中的“隐形冠军”地位</span><span class="pill pill-blue">KAIST Robotics Miracle</span></div>
            <ul class="tight-list">
              <li><strong>Nature 2026 封面级突破 —— RAIBO2 四足全程马拉松：</strong>KAIST 机械系黄宝济民教授 (RaiLab) 团队研发的 RAIBO2 在真实城市起伏赛道一次性跑完 <strong>42.195 公里全程马拉松</strong>（2026年9月发表于《Nature》），彻底解决了高动态接触冲击下的电机热损耗与步态能效全局最优难题。</li>
              <li><strong>三星并表 Rainbow Robotics 与新一代 KAIST 电驱人形：</strong>源自 KAIST Hubo 实验室的 Rainbow Robotics 成为三星电子机器人旗舰主体，其 <strong>RB-Y1 双臂移动平台</strong>风靡全球顶校；朴海元教授 (DRCD Lab) 2025–2026 发布的自研电驱人形下肢实现 <strong>3.25 m/s 高速奔跑、30cm 跨障与太空步</strong>。</li>
            </ul>
          </div>
        </div>

        <table class="exec-table">
          <thead>
            <tr>
              <th style="width:16%;">国家/阵营</th>
              <th style="width:24%;">代表本体与旗舰平台 (2026)</th>
              <th style="width:32%;">核心控制与具身算法架构</th>
              <th style="width:28%;">商业化落地场景与产业优势</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>美国 (US)</strong></td>
              <td>Tesla Optimus Gen-3、Figure 03、Boston Dynamics Electric Atlas</td>
              <td>Helix VLA / NVIDIA GR00T N2 世界模型 + 全身力控；强调跨任务零样本泛化与自然语言交互</td>
              <td>北美汽车总装厂、亚马逊物流仓储；资本与算力极强，但单机硬件成本仍在 $30k–$60k 区间</td>
            </tr>
            <tr>
              <td><strong>中国 (CN)</strong></td>
              <td>宇树 Unitree G1 / H1-2、智元远征 A2、银河通用 G1、优必选 Walker S2</td>
              <td>强化学习高动态步态 (Isaac Gym/Lab) + 开源具身数据集 (AgiBot World / GraspVLA)</td>
              <td><strong>全球量产交付冠军</strong>：科研/教育市场占有率超 70%，比亚迪/吉利等车企产线规模化实训</td>
            </tr>
            <tr>
              <td><strong>韩国 (KR / KAIST)</strong></td>
              <td><strong>Rainbow Robotics RB-Y1</strong>、<strong>KAIST RAIBO2</strong>、<strong>KAIST 新一代电驱人形</strong>、PIBOT</td>
              <td><strong>RaiSim 超高速多体动力学引擎</strong> + <strong>qpSWIFT 实时稀疏 QP 求解器</strong> + 接触隐式 MPC</td>
              <td>三星半导体无尘晶圆厂巡检、现代汽车高危装配、国防特种作业（飞行员/舰载机器人）</td>
            </tr>
          </tbody>
        </table>
      </div>
      {page_footer(4, "第三章：Physical AI、人形机器人量产格局与 KAIST 极限运动控制突破")}
    </section>
    """

    # =========================================================================
    # PAGE 05: TRACK III - AGENTIC AI, WORLD MODELS & SOVEREIGN LLM
    # =========================================================================
    p05 = f"""
    <section class="page" id="page-05">
      {page_header("CHAPTER 04 · AGENTIC AI, WORLD FOUNDATION MODELS & SOVEREIGN COMPUTE", "第四章：赛道三 —— Agentic AI 多智能体协同、世界模型与主权大模型")}
      <div class="page-body">
        <div class="svg-box">
          {charts.chart_04_agentic_ai_stack()}
        </div>

        <div class="grid-2">
          <div class="card">
            <div class="card-title"><span>1. 从单体 Chat LLM 到分布式多智能体系统 (Multi-Agent Systems)</span><span class="pill pill-amber">Agentic Shift</span></div>
            <ul class="tight-list">
              <li><strong>推理时计算扩展 (Test-Time Compute Scaling)：</strong>2026 年大模型竞争焦点已从盲目堆叠预训练参数转向后训练强化学习 (RLVR)、长程思维链树搜索与多智能体博弈协同。</li>
              <li><strong>标准化交互底座 (MCP + A2A)：</strong>通过统一上下文协议连接代码沙箱、CAD/EDA 工业软件、ROS2 机器人节点与数据库。对自动化学生而言，<strong>多智能体协同控制 (Consensus &amp; Distributed Optimization) 的经典图论数学框架正与 LLM Agent 编排深度合流</strong>。</li>
              <li><strong>4D 物理世界基础模型 (World Foundation Models)：</strong>纯文本模型缺乏三维几何与牛顿力学先验。结合 3D Gaussian Splatting 与扩散变换器 (DiT) 的世界模型，可预测动作执行后的物理状态演化，成为自动驾驶与具身规划的虚拟沙盘。</li>
            </ul>
          </div>

          <div class="card kaist-card">
            <div class="card-title"><span>2. NVIDIA-KAIST 3亿美元联合实验室与韩国主权 AI 突围</span><span class="pill pill-blue">$300M NVIDIA Lab</span></div>
            <ul class="tight-list">
              <li><strong>亚洲首个英伟达高校联合 AI 实验室 (2026.07 重磅落地)：</strong>NVIDIA 与 KAIST 在首尔/大田金在哲 AI 大学院共建 <strong>Agentic AI Research Lab</strong>，总投资达 <strong>3 亿美元</strong>（前五年每年提供高达 5000 万美元 NVIDIA 最新 GPU 算力资源），由前 NVIDIA 核心学者 <strong>Hyunwoo Kim (金贤宇教授，2026.08 入职 KAIST)</strong> 领衔，每年选拔优秀研究生提供全额资助与 NVIDIA 总部实习/全职录用直通车。</li>
              <li><strong>顶会统治力与产学研矩阵：</strong>KAIST 金在哲 AI 大学院在 ICML/NeurIPS/ICLR/CVPR 论文发表量高居亚洲前三、全球前十；与 NAVER Cloud、三星、LG AI Research (EXAONE) 建立了带薪联培产学硕士项目。</li>
            </ul>
          </div>
        </div>

        <table class="exec-table">
          <thead>
            <tr>
              <th style="width:19%;">研究子方向</th>
              <th style="width:27%;">核心科学问题与算法架构</th>
              <th class="kaist-th" style="width:29%;">KAIST 金在哲 AI 大学院 / SoC 代表团队</th>
              <th style="width:25%;">自动化专业交叉切入优势</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Agentic AI 与多智能体自主规划</strong></td>
              <td>长周期任务分解、工具调用验证、多智能体通信拓扑优化与安全对齐 (Constrained DPO)</td>
              <td><strong>NVIDIA-KAIST Agentic AI Lab (金贤宇教授)</strong> &amp; <strong>OSI Lab (ICML MAS 主办方)</strong></td>
              <td>多智能体一致性控制、博弈论、马尔可夫决策过程 (MDP) 与鲁棒反馈验证</td>
            </tr>
            <tr>
              <td><strong>3D/4D 视觉与物理世界模型</strong></td>
              <td>动态场景重建、开放词汇分割 (CAT-Seg)、视频生成中的刚体碰撞与光流物理一致性</td>
              <td><strong>CVLAB (金承龙 Seungryong Kim 副教授)</strong>：2024–2026 CVPR/ECCV 顶会超高产团队</td>
              <td>机器人视觉 SLAM、多传感器融合 (LiDAR+Camera+IMU)、状态估计与卡尔曼滤波</td>
            </tr>
            <tr>
              <td><strong>生成式模型加速与强化学习理论</strong></td>
              <td>扩散变换器表征对齐 (REPA 提速 17.5×)、分布外检测 (OOD) 与离线强化学习泛化边界</td>
              <td><strong>MLILab (申珍雨 Jinwoo Shin 讲席教授)</strong>：MIT 数学博士，韩国 AI 引用率最高学者之一</td>
              <td>李雅普诺夫随机稳定性分析、随机最优控制、凸优化与高维概率统计</td>
            </tr>
          </tbody>
        </table>
      </div>
      {page_footer(5, "第四章：Agentic AI 多智能体、世界基础模型与 NVIDIA-KAIST 3亿美元联合实验室")}
    </section>
    """

    # =========================================================================
    # PAGE 06: COMPENSATION, PPP & BONUS BENCHMARKS
    # =========================================================================
    p06 = f"""
    <section class="page" id="page-06">
      {page_header("CHAPTER 05 · GLOBAL AI & SEMICONDUCTOR COMPENSATION & PPP BENCHMARKS", "第五章：2026 美·中·韩 AI 与半导体/机器人研发薪酬、分红与购买力拆解")}
      <div class="page-body">
        <div class="svg-box">
          {charts.chart_05_compensation_ppp()}
        </div>

        <div class="grid-2">
          <div class="card">
            <div class="card-title"><span>1. 深度解码韩国半导体与 AI 巨头薪酬机制：超额利润分红 (PS/OPI)</span><span class="pill pill-blue">Korea Comp Secrets</span></div>
            <ul class="tight-list">
              <li><strong>SK Hynix 与三星电子的“超级周期奖金池”：</strong>韩国大企业研发岗薪酬由“基本年薪 + 绩效奖金 (PS / OPI) + 福利补贴”构成。在 HBM4 供不应求的超级周期下，SK Hynix 多次发放高达基本年薪 <strong>50%–100%+ 的利润分享奖金及特别激励股</strong>，使得入职 3–5 年的博士研发人员总包轻松突破 2.5亿–3.8亿韩元（约合 135万–205万人民币）。</li>
              <li><strong>极高的净储蓄率与福利兜底：</strong>韩国半导体园区（利川、水原、龙仁）与板桥科技谷提供免费三餐、通勤巴士、低息购房贷款、子女教育补贴与完备医疗保险；大田 KAIST 周边生活成本仅为硅谷的 1/4、香港的 1/3。</li>
            </ul>
          </div>

          <div class="card amber-card">
            <div class="card-title"><span>2. 美·中·韩三地职业回报的真实购买力 (PPP) 与税后净结余对比</span><span class="pill pill-amber">Net Wealth Accumulation</span></div>
            <ul class="tight-list">
              <li><strong>美国硅谷：上限最高但高税率+高房租+身份锁死：</strong>名义总包 $300k–$680k 冠绝全球，但联邦税+加州州税扣除约 38%–45%，湾区内一居室月租高达 $3,500+，且 H-1B 抽签与排期期内换工作受限。</li>
              <li><strong>中国深圳/杭州：硬件创业期权爆发力与政府人才补贴：</strong>华为“天才少年”、字节跳动 Seed、宇树与智元对顶会博士开出 130万–200万+ RMB 年薪，叠加深圳鹏城孔雀计划与低生活成本，实际购买力直追硅谷。</li>
              <li><strong>KAIST 学历的跨国溢价：</strong>持 KAIST 硕博学位+英文顶会一作，无论在韩国本土免试进入三星/SK Hynix 核心研究院，还是回国认证海外世界百强名校拿深圳人才引进补贴，均处于顶格档位。</li>
            </ul>
          </div>
        </div>

        <table class="exec-table">
          <thead>
            <tr>
              <th style="width:16%;">地区与岗位层级</th>
              <th style="width:20%;">名义年总包 (USD / RMB)</th>
              <th style="width:18%;">综合有效税率估算</th>
              <th style="width:22%;">核心生活与住房成本 (年)</th>
              <th style="width:24%;">预计每年税后净储蓄 (RMB)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>美国硅谷 PhD 应届</strong><br/>(NVIDIA / OpenAI / Meta)</td>
              <td>$420k – $480k<br/>(~300万 – 345万 RMB)</td>
              <td>38% – 43%<br/>(联邦 + 加州州税 + FICA)</td>
              <td>$48k – $60k<br/>(房租 $3.5k/月 + 车险餐饮)</td>
              <td><strong>约 135万 – 160万 RMB/年</strong><br/>(高度依赖 RSU 股价变现)</td>
            </tr>
            <tr>
              <td><strong>中国深圳/杭州 PhD 应届</strong><br/>(华为天才少年 / 宇树 / 字节)</td>
              <td>$180k – $260k<br/>(~130万 – 185万 RMB)</td>
              <td>22% – 28%<br/>(含大湾区紧缺人才个税补贴)</td>
              <td>$18k – $25k<br/>(人才房/租房补贴后极低)</td>
              <td><strong>约 85万 – 125万 RMB/年</strong><br/>(现金流极稳 + 早期独角兽期权)</td>
            </tr>
            <tr>
              <td><strong>韩国板桥/利川 PhD 应届</strong><br/>(SK Hynix / Samsung / NAVER)</td>
              <td>$165k – $210k<br/>(2.3亿–2.9亿 KRW / ~125万 RMB)</td>
              <td>19% – 24%<br/>(外国高科技专家享所得税减免)</td>
              <td>$14k – $18k<br/>(公司提供单身公寓/免费三餐)</td>
              <td><strong>约 80万 – 105万 RMB/年</strong><br/>(外籍顶尖人才前5年个税减半优惠)</td>
            </tr>
            <tr>
              <td><strong>KAIST 在读硕博研究生</strong><br/>(大田主校区全奖 RA)</td>
              <td>$12k – $24k (免税津贴)<br/>(外加免除 $14k/年学费)</td>
              <td>0% – 3.3%<br/>(奖学金免税，RA极低扣税)</td>
              <td>$3.5k – $5k<br/>(校内宿舍仅 ~$120/月 + 食堂)</td>
              <td><strong>读书期间每年净攒 4万–10万 RMB</strong><br/>(实现零家庭负担高质量留学)</td>
            </tr>
          </tbody>
        </table>
      </div>
      {page_footer(6, "第五章：美中韩研发薪酬、SK Hynix/三星利润分红机制与税后净结余测算")}
    </section>
    """

    # =========================================================================
    # PAGE 07: GLOBAL GRADUATE SCHOOL MATRIX & WHY KAIST
    # =========================================================================
    p07 = f"""
    <section class="page" id="page-07">
      {page_header("CHAPTER 06 · GLOBAL GRADUATE SCHOOL MATRIX & KAIST STRATEGIC POSITIONING", "第六章：全球顶级理工深造坐标对比与 KAIST 的非对称战略价值")}
      <div class="page-body">
        <div class="svg-box">
          {charts.chart_06_global_grad_roi()}
        </div>

        <div class="grid-3">
          <div class="card kaist-card">
            <div class="card-title"><span>1. 学术硬实力：亚洲麻省理工 (MIT of Asia)</span><span class="pill pill-blue">QS Eng #24</span></div>
            <ul class="tight-list">
              <li><strong>美式精英科研体制：</strong>1971 年由美国援助并由斯坦福副校长 Frederick Terman (硅谷之父) 主持设计教学科研大纲，全校采用美式 Tenure-Track 制度、全英文教材与英文授课。</li>
              <li><strong>顶级师资清一色欧美名校海归：</strong>KAIST 在电子工程 (EE)、机械工程 (ME) 与计算机 (SoC/AI) 的教授超 85% 毕业于 MIT、Stanford、UC Berkeley、CMU、ETH Zurich，学术人脉网直接连通欧美顶会 Area Chair 与名校实验室。</li>
            </ul>
          </div>

          <div class="card kaist-card">
            <div class="card-title"><span>2. 财务与确定性：破解“美硕百万自费”困局</span><span class="pill pill-teal">94% Funded</span></div>
            <ul class="tight-list">
              <li><strong>硕士即享博士级全奖待遇：</strong>美国 Top 20 高校的 M.S. 项目绝大多数为纯自费 Cash Cow（两年学费+生活费高达 80万–110万 RMB），且极难进核心课题组发一作顶会；而在 KAIST，<strong>硕士生与博士生一样直接进入导师课题组担任 RA</strong>，94% 国际生免全额学费并按月领薪。</li>
              <li><strong>签证 100% 顺畅：</strong>无美国 10043 禁令或漫长行政审查 (Check)，距离深圳/香港仅 3.5 小时航程，时差仅 1 小时。</li>
            </ul>
          </div>

          <div class="card kaist-card">
            <div class="card-title"><span>3. 二次跃迁力：进可攻美欧 PhD，退可掌产业</span><span class="pill pill-amber">Global Springboard</span></div>
            <ul class="tight-list">
              <li><strong>赴美攻博/博后的黄金跳板：</strong>在 KAIST 读 2 年全奖硕士，发表 1–2 篇 ICRA/IROS/ISCA/NeurIPS 一作论文，凭借 MIT/Stanford 毕业的 KAIST 导师强推信，申请美国 Top 10 全奖 PhD 或赴硅谷 NVIDIA/Meta 实习的成功率远高于国内本科直申。</li>
              <li><strong>2026.11 清华-KAIST 双硕士历史性机遇：</strong>两校刚签署机械与机器人领域双硕士协议（2027秋起每年互派），中韩顶尖工科壁垒全面打通。</li>
            </ul>
          </div>
        </div>

        <table class="exec-table">
          <thead>
            <tr>
              <th style="width:17%;">评估指标</th>
              <th class="kaist-th" style="width:28%;">韩国 KAIST (大田主校区 / 首尔校区)</th>
              <th style="width:27%;">美国 Top 15 (MIT/Stanford/CMU/UCB/Gatech)</th>
              <th style="width:28%;">瑞士 ETH Zurich / 德国 TUM / 新加坡 NUS</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>硕士 (M.S.) 培养定位</strong></td>
              <td><strong>纯研究型学位 (Thesis M.S.)</strong>，直接参与国家重大专项与三星/NVIDIA/SK Hynix 核心课题，人均顶会产出极高</td>
              <td>多为授课型 (Course-based M.S./M.Eng.)，班级规模大，找导师做 RA 极难，主要面向刷题找工</td>
              <td>ETH/TUM 课程硬核且免学费，但无固定月薪津贴，苏黎世/新加坡租房生活成本极高</td>
            </tr>
            <tr>
              <td><strong>录取核心决定权</strong></td>
              <td><strong>导师强委员会制 (Professor-Driven)</strong>：只要在网申前陶瓷打动 Advising Professor，委员会基本放行</td>
              <td>PhD 为导师+委员会双重严审；MS 为招生办按三维硬指标 (GPA 3.9+ / TOEFL 108+ / GRE) 批量筛选</td>
              <td>严格卡本科课程匹配度 (ECTS 学分转换表)，跨专业或自由选课背景极易被机械拒信</td>
            </tr>
            <tr>
              <td><strong>与南科大自动化的适配度</strong></td>
              <td><strong>极高 (★★★★★)</strong>：高度认可南科大英文授课背景、RoboMaster/机器人控制实战与扎实的数理编程功底</td>
              <td>高 (★★★★☆)：南科大声誉良好，但受中美地缘影响，自动化/机器人敏感方向签证不确定性上升</td>
              <td>中高 (★★★★☆)：ETH RSC 项目对控制与数学极度友好，是除 KAIST 外的另一顶级选择</td>
            </tr>
          </tbody>
        </table>
      </div>
      {page_footer(7, "第六章：全球顶级深造坐标对比与 KAIST 研究生院战略地位总览")}
    </section>
    """

    # =========================================================================
    # PAGE 08: KAIST SPECIAL CHAPTER I - OVERVIEW & AI SEMICONDUCTOR PROGRAMS
    # =========================================================================
    p08 = f"""
    <section class="page" id="page-08">
      {page_header("CHAPTER 07 · KAIST INDUSTRY-ALIGNED GRADUATE PROGRAMS (PART I: AI SEMICONDUCTOR)", "第七章 (KAIST 专章一)：与产业深度绑定的顶级研究生院全景及 AI 半导体旗舰")}
      <div class="page-body">
        <div class="svg-box">
          {charts.chart_07_kaist_industry_program_map()}
        </div>

        <div class="card kaist-card" style="padding:6px 9px;">
          <div class="card-title" style="margin-bottom:3px;">
            <span>赛道 I 深度介绍：KAIST AI 半导体大学院 (Graduate School of AI Semiconductor) &amp; 电气与电子工程学部 (School of EE)</span>
            <span class="pill pill-blue">SK Hynix · Samsung · Meta 联合资助</span>
          </div>
          <p style="font-size:7.5pt; color:#1E293B; line-height:1.34;">
            为巩固韩国在全球 HBM4/HBM4E、CXL 3.2/4.0 与低功耗 PIM/NPU 芯片领域的统治地位，韩国政府与三星电子、SK Hynix 在 KAIST 联合设立了<strong>AI 半导体大学院 (由 ISSCC 传奇学者柳会俊教授任院长)</strong>，并与规模庞大的<strong>电气与电子工程学部 (School of EE)</strong> 及<strong>系统架构研究生院</strong>实现导师双聘。该体系不仅拥有大学级无尘室流片资源与 MPW 专项经费，更直接承担韩国 K-Cloud 国家级智算中心芯片与系统软件攻关。
          </p>
        </div>

        <div class="grid-2">
          <div class="card" style="border-left:3.5px solid #004191;">
            <div class="card-title"><span>① TERA Lab — 金正浩教授 (Prof. Joungho Kim, “HBM 之父”)</span><span class="pill pill-amber">HBM4E / 3D HBF</span></div>
            <ul class="tight-list">
              <li><strong>学术与产业地位：</strong>过去二十年主导了从 HBM1 到 HBM4 的硅通孔 (TSV) 信号完整性 (SI)、电源完整性 (PI) 与热电磁耦合架构设计，是 SK Hynix 与三星 HBM 核心技术总顾问。</li>
              <li><strong>2026 前沿课题：</strong><strong>HBM4E/HBM5 16-Hi/20-Hi 封装架构</strong>、2026 年 2 月全球首发的 <strong>HBF (High-Bandwidth Flash) 混合三维存储路线图</strong>、玻璃基板高频互连，以及利用深度强化学习自动设计芯片供电网络 (RL-based PDN Optimization)。</li>
              <li><strong>南科大自动化契合点：</strong>极具吸引力的跨界方向！金教授团队大量招收<strong>用强化学习/图神经网络/控制优化解决三维芯片电磁与热控制难题</strong>的研究生，自动化学生无需纯微电子出身即可无缝切入。</li>
            </ul>
          </div>

          <div class="card" style="border-left:3.5px solid #004191;">
            <div class="card-title"><span>② CAMEL Lab — 郑明秀讲座教授 (Prof. Myoungsoo Jung)</span><span class="pill pill-blue">CXL 3.2/4.0 / ISCA名人堂</span></div>
            <ul class="tight-list">
              <li><strong>学术与产业地位：</strong>2026 年首届“韩国科学技术人奖”得主，ISCA/MICRO/ASPLOS/OSDI 顶会发表逾 130 篇，创立 KAIST 独角兽 <strong>Panmnesia</strong>（连续两年获 CES 创新大奖）。</li>
              <li><strong>2026 前沿课题：</strong>全球首创<strong>双位数纳秒延迟 CXL 3.2/4.0 控制器 IP 与 Port-Based Routing 交换芯片</strong>；与 <strong>Meta</strong> 联合在《Nature Reviews EE》(2026.09) 提出“One-Chip-Like Datacenter”机柜级内存解耦架构；研发 ExPAND 机器学习驱动 CXL-SSD 智能预取器（性能暴增 9.0×–14.7×）。</li>
              <li><strong>南科大自动化契合点：</strong>适合精通 <strong>FPGA (Verilog/SystemVerilog)、嵌入式 Linux 底层驱动、PCIe 总线协议与硬件加速</strong>的硬核自动化同学。</li>
            </ul>
          </div>
        </div>

        <div class="grid-2">
          <div class="card" style="border-left:3.5px solid #0F766E;">
            <div class="card-title"><span>③ PIM Semiconductor Center — 柳会俊院长 (Prof. Hoi-Jun Yoo)</span><span class="pill pill-teal">存算一体 / 机器人SoC</span></div>
            <ul class="tight-list">
              <li><strong>研究重心：</strong>片上大语言模型/VLA 低功耗推理芯片、DRAM/SRAM 存内计算 (PIM)、面向移动机器人与 AR/VR 的毫瓦级三维空间感知神经拟态芯片 (ISSCC 录用率全球领先)。</li>
              <li><strong>南科大自动化契合点：</strong>适合希望将<strong>端侧机器人 SLAM / VLA 算法直接硬化为定制 ASIC/FPGA 芯片</strong>的同学。</li>
            </ul>
          </div>

          <div class="card" style="border-left:3.5px solid #D97706;">
            <div class="card-title"><span>④ CASYS Lab — 朴钟世副教授 (Prof. Jongse Park, SoC/AI Semi双聘)</span><span class="pill pill-amber">IISWC &amp; ISPASS '26 最佳论文</span></div>
            <ul class="tight-list">
              <li><strong>研究重心：</strong>2026 年与 SK Hynix 合作斩获 IISWC 2026 最佳论文与最佳构件双冠、ISPASS 2026 最佳论文 (<strong>LLMServingSim 2.0</strong>) 及 HPCA'27 (<strong>Simthesizer</strong>)；聚焦 NPU+PIM 异构大模型分布式推理系统软件。</li>
              <li><strong>南科大自动化契合点：</strong>适合编程功底扎实 (C++/CUDA/Python)、向往 <strong>AI Infra 与大模型推理系统架构师</strong>高薪岗位的学生。</li>
            </ul>
          </div>
        </div>
      </div>
      {page_footer(8, "第七章 (KAIST 专章一)：AI 半导体大学院、HBM4E/HBF、CXL 3.2/4.0 与旗舰实验室拆解")}
    </section>
    """

    # =========================================================================
    # PAGE 09: KAIST SPECIAL CHAPTER II - ROBOTICS & PHYSICAL AI PROGRAMS
    # =========================================================================
    p09 = f"""
    <section class="page" id="page-09">
      {page_header("CHAPTER 08 · KAIST INDUSTRY-ALIGNED GRADUATE PROGRAMS (PART II: ROBOTICS & PHYSICAL AI)", "第八章 (KAIST 专章二)：机械工程系、跨学科机器人项目 (RP) 与 Physical AI 旗舰实验室")}
      <div class="page-body">
        <div class="card kaist-card" style="padding:7px 10px;">
          <div class="card-title" style="margin-bottom:3px;">
            <span>赛道 II 深度介绍：机械工程系 (Dept. of ME) · 机器人学跨学科项目 (Robotics Program) · 清华-KAIST 双硕士项目</span>
            <span class="pill pill-amber">南科大自动化最核心对口深造阵地</span>
          </div>
          <p style="font-size:7.5pt; color:#1E293B; line-height:1.35;">
            KAIST 是亚洲乃至全球足式与人形机器人的圣地之一（2015 年 DARPA 机器人挑战赛全球总冠军 Hubo 诞生地）。对于南科大自动化与智能制造学院本科生，有两条最佳申请通道：① <strong>Interdisciplinary Robotics Program (RP，机器人学跨学科硕士/博士，需修满 33 学分)</strong>，汇聚了 ME、EE、SoC 三院系近 40 位顶尖机器人导师；② <strong>Department of Mechanical Engineering (ME，机械工程系)</strong>，旗下拥有全球足式强化学习与动态控制最强的 RaiLab 与 DRCD Lab。此外，<strong>2026年11月17日 KAIST 与清华大学正式签署机械工程（含机器人与智能制造）双硕士学位协议</strong>，2027 秋季起每年选拔互派，毕业获两校双硕士学位！
          </p>
        </div>

        <div class="grid-2">
          <div class="card" style="border-top:3px solid #004191;">
            <div class="card-title"><span>① RaiLab (Robotics &amp; AI Lab) — 黄宝济民副教授 (Prof. Jemin Hwangbo)</span><span class="pill pill-blue">Nature 2026 / RaiSim</span></div>
            <ul class="tight-list">
              <li><strong>导师背景：</strong>ETH Zurich 机器人系统实验室 (RSL, Marco Hutter 团队) 2019 年博士，2019 年在《Science Robotics》开创深度强化学习控制四足机器人 ANYmal 的先河。</li>
              <li><strong>核心技术壁垒：</strong>独立自主研发全球速度最快的刚体接触物理仿真器之一 <strong>RaiSim</strong>（比传统引擎快数个数量级），实现高保真电机执行器网络建模与零样本 Sim-to-Real 迁移。</li>
              <li><strong>2026 巅峰成果：</strong>自研四足机器人 <strong>RAIBO2</strong> 在非结构化沙地、楼梯与城市陡坡上跑出世界级高能效，并<strong>完成全球首次 42.195km 全程马拉松机器人挑战，成果于 2026 年 9 月 23 日发表于《Nature》正刊</strong>！</li>
              <li><strong>南科大自动化匹配度 (★★★★★)：</strong>极看重申请者的 <strong>C++ 工程实现能力、刚体动力学推导 (拉格朗日/牛顿-欧拉方程)、强化学习 PPO/SAC 训练经验以及电机底层力矩环控制</strong>。</li>
            </ul>
          </div>

          <div class="card" style="border-top:3px solid #D97706;">
            <div class="card-title"><span>② DRCD Lab (动态机器人控制与设计) — 朴海元副教授 (Prof. Hae-Won Park)</span><span class="pill pill-amber">MIT Cheetah / qpSWIFT</span></div>
            <ul class="tight-list">
              <li><strong>导师背景：</strong>密歇根大学博士 (Grizzle 团队双足 MABEL 核心控制者)，前 MIT 仿生机器人实验室博士后（主导 MIT Cheetah 2 高速奔跑与自主跳障控制架构）。</li>
              <li><strong>核心技术壁垒：</strong>提出无表征模型预测控制 (Representation-Free MPC)、<strong>接触隐式模型预测控制 (Contact-Implicit MPC)</strong>，并开源了专为实时机载嵌入式控制打造的超轻量级稀疏二次规划求解器 <strong>qpSWIFT</strong>；其四足机器人 <strong>Hound</strong> 创下百米冲刺吉尼斯世界纪录。</li>
              <li><strong>2025–2026 巅峰成果：</strong>自研 165cm/75kg 全尺寸高动态电驱人形机器人下肢，平地奔跑速度达 <strong>3.25 m/s (冲击 4.0 m/s)</strong>，可跨越 30cm 障碍并完成拟人“太空步”(CoRL 2025 / Humanoids 2025 / Physical AI Korea 2026 现场轰动)。</li>
              <li><strong>南科大自动化匹配度 (★★★★★)：</strong>南科大《现代控制理论》《凸优化》《最优控制与 MPC》高分学生的梦中情组！</li>
            </ul>
          </div>
        </div>

        <div class="grid-2">
          <div class="card" style="border-top:3px solid #0F766E;">
            <div class="card-title"><span>③ USR Group (无人系统实验室, EE/RP) — 沈炫彻教授 (Prof. David Hyunchul Shim)</span><span class="pill pill-teal">PIBOT 飞行员机器人</span></div>
            <ul class="tight-list">
              <li><strong>研究重心：</strong>UC Berkeley 博士，前 KAIST 机器人研究院院长。研发全球首款<strong>能阅读自然语言飞行手册、操作真实飞机驾驶舱拨杆并自主核查的 LLM 赋能人形飞行员机器人 PIBOT</strong>（2026 年斩获国际顶会最佳论文奖）；同时领跑全尺寸无人驾驶方程式赛车与无人机集群对抗。</li>
              <li><strong>南科大契合点：</strong>适合飞行器控制、无人车自动驾驶规划控制 (PnC) 与大模型具身指令执行方向的学生。</li>
            </ul>
          </div>

          <div class="card" style="border-top:3px solid #0284C7;">
            <div class="card-title"><span>④ Hubo Lab / 5D AI Robotics Initiative &amp; Rainbow Robotics 产学闭环</span><span class="pill pill-blue">RB-Y1 VLA 本体</span></div>
            <ul class="tight-list">
              <li><strong>研究重心：</strong>依托吴俊镐院士创立的 Hubo 体系与三星电子控股的 Rainbow Robotics，聚焦<strong>高扭矩密度空心杯/无框电机、双臂灵巧协同作业 (RB-Y1) 与 5D 机器人 AI</strong>，实验室毕业生可直接进入三星机器人研究院或现代汽车波士顿动力联合中心。</li>
              <li><strong>南科大契合点：</strong>适合在 RoboMaster 或机电一体化设计中有丰富机械结构、行星/谐波关节制造与 EtherCAT/CAN 总线通信经验的同学。</li>
            </ul>
          </div>
        </div>

        <table class="exec-table">
          <thead>
            <tr>
              <th style="width:18%;">KAIST 旗舰机器人实验室</th>
              <th style="width:28%;">核心数学与控制/学习工具链</th>
              <th style="width:27%;">代表硬件平台与开源资产</th>
              <th style="width:27%;">陶瓷前必做的“投名状”准备</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>RaiLab (黄宝济民)</strong></td>
              <td>深度强化学习 (PPO/Actor-Critic)、接触力学解析梯度、执行器神经网络建模</td>
              <td><strong>RAIBO / RAIBO2</strong> 四足、<strong>RaiSim</strong> 物理引擎 (<code>raisimLib</code> / <code>raisimGymTorch</code>)</td>
              <td>在 Ubuntu 下编译跑通 <code>raisimGymTorch</code>，训练自建四足或双足崎岖地形策略并录制对比视频</td>
            </tr>
            <tr>
              <td><strong>DRCD Lab (朴海元)</strong></td>
              <td>接触隐式 MPC、混合零动力学 (HZD)、李群/李代数状态估计 (<span class="formula-inline">SO(3) / SE(3)</span>)、实时 QP</td>
              <td><strong>Hound</strong> 四足、<strong>KAIST Next-Gen Humanoid</strong>、<strong>qpSWIFT</strong> 求解器</td>
              <td>在 C++ 中调用 <code>qpSWIFT</code> 实现三维质心动力学全身平衡控制或跳跃轨迹在线优化</td>
            </tr>
            <tr>
              <td><strong>USR Group (沈炫彻)</strong></td>
              <td>非线性模型预测控制 (NMPC)、多传感器 SLAM、VLM/LLM 具身动作状态机</td>
              <td><strong>PIBOT</strong> 人形飞行员、高速自主无人赛车、多旋翼无人机集群</td>
              <td>展示 ROS2 + PX4/Autoware 实机飞行或无人车高速避障完整代码库与实验日志</td>
            </tr>
          </tbody>
        </table>
      </div>
      {page_footer(9, "第八章 (KAIST 专章二)：机械工程系、Robotics 跨学科项目与 RaiLab / DRCD / USR 实验室详解")}
    </section>
    """

    # =========================================================================
    # PAGE 10: KAIST SPECIAL CHAPTER III - KIM JAECHUL AI SCHOOL & SCHOLARSHIPS
    # =========================================================================
    p10 = f"""
    <section class="page" id="page-10">
      {page_header("CHAPTER 09 · KAIST KIM JAECHUL AI SCHOOL, SCHOLARSHIPS & ADMISSION TIMELINE", "第九章 (KAIST 专章三)：金在哲 AI 大学院、四大全额奖学金矩阵与网申全攻略")}
      <div class="page-body">
        <div class="svg-box">
          {charts.chart_08_kaist_admission_scholarship()}
        </div>

        <div class="grid-2">
          <div class="card kaist-card">
            <div class="card-title"><span>1. 金在哲 AI 大学院 (Kim Jaechul Graduate School of AI) &amp; 计算机学院 (SoC)</span><span class="pill pill-blue">顶会全球前十</span></div>
            <ul class="tight-list">
              <li><strong>学院配置与双校区协同：</strong>由韩国远洋渔业巨擘东远集团创始人金在哲先生重金捐建并获韩国科技信息通信部 (MSIT) 国家级长期拨款。在<strong>首尔洪陵校区</strong>与<strong>大田主校区</strong>同步运作，汇聚逾 50 位全职与双聘顶尖 AI 学者。</li>
              <li><strong>四大核心导师集群（适合自动化转 AI / 具身大模型）：</strong>
                <br/>① <strong>金贤宇 (Hyunwoo Kim, NVIDIA-KAIST 3亿美元联合实验室主任)</strong>：聚焦 Agentic AI、长上下文推理与 Nemotron 开源生态，每年至少资助 10 名核心研究生赴 NVIDIA 实习与就业。
                <br/>② <strong>金承龙 (Seungryong Kim, CVLAB)</strong>：3D/4D 动态计算机视觉、多模态感知与<strong>物理世界基础模型 (World Models)</strong>，2024–2026 年顶会产出呈井喷态势。
                <br/>③ <strong>申珍雨 (Jinwoo Shin, MLILab 讲席教授)</strong>：生成式扩散模型训练加速 (REPA)、OOD 鲁棒检测与强化学习算法理论，适合数学尖子。
                <br/>④ <strong>黄智英 (Joyce Jiyoung Whang, BDI Lab) &amp; OSI Lab</strong>：知识图谱推理、图神经网络 (GNN) 与多智能体基础模型协同。
              </li>
            </ul>
          </div>

          <div class="card teal-card">
            <div class="card-title"><span>2. KAIST 国际研究生录取机制与四大全额奖学金实操要点</span><span class="pill pill-teal">Zero Tuition Burden</span></div>
            <ul class="tight-list">
              <li><strong>“导师绑定 (Advising Professor)”是拿到 KAIST 全奖的唯一核心钥匙：</strong>网申系统中需填写最多 3 位意向导师。<strong>在提交网申前 2–4 个月通过邮件联系教授并通过课题组内部技术面试 (Lab Interview)</strong>，一旦教授同意勾选接收 (Accept with KAIST Scholarship)，研究生院基本 100% 发放全奖 Offer。</li>
              <li><strong>课程与毕业学分要求（以 M.S. 为例）：</strong>通常为 2 年（4 个正规学期），修满 <strong>33–36 学分</strong>（含约 3–4 门专业核心课、跨学科选修课及 Thesis Research 论文研究学分），完成英文硕士学位论文答辩（部分实验室要求投稿或发表 1 篇国际会议/期刊论文）。</li>
              <li><strong>语言成绩极简友好：</strong>只需提交 <strong>TOEFL iBT ≥ 83</strong> 或 <strong>IELTS ≥ 6.5</strong> 或 <strong>TOEIC ≥ 720</strong>；<strong>不强制要求 GRE，完全不需要韩语 TOPIK 成绩</strong>（校园生活与实验室组会全英文通行）。</li>
            </ul>
          </div>
        </div>

        <table class="exec-table">
          <thead>
            <tr>
              <th class="kaist-th" style="width:23%;">奖学金项目名称</th>
              <th class="kaist-th" style="width:18%;">学费减免力度</th>
              <th class="kaist-th" style="width:27%;">每月生活津贴与额外福利</th>
              <th class="kaist-th" style="width:32%;">申请方式与南科大学子获批策略</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>1. KAIST International Graduate Scholarship</strong><br/>(最主流，94% 国际生获批)</td>
              <td><strong>100% 全免</strong><br/>(免除 9,559,000 KRW/学期学费)</td>
              <td>硕士保底 + 导师课题 RA 津贴合计约 <strong>100万–180万 KRW/月</strong>；博士合计约 <strong>180万–300万+ KRW/月</strong> + 国民医疗保险</td>
              <td>网申 Statement of Financial Resources 直接勾选“KAIST Scholarship”；提前陶瓷获得导师 RA 资金承诺即可稳拿</td>
            </tr>
            <tr>
              <td><strong>2. KAIST Global Presidential Scholarship (GPS)</strong><br/>(国际硕士顶尖荣誉)</td>
              <td><strong>100% 全免</strong><br/>(保障 4 个正规硕士学期)</td>
              <td>校方直接按月发放 <strong>1,000,000 KRW/月 (~$745)</strong>，此外导师仍可叠加发放课题组绩效津贴</td>
              <td>无需单独网申，由各系招生委员会从当季录取的前 5%–10% 顶尖国际硕士新生中直接提名授予（GPA 3.7+ 极有希望）</td>
            </tr>
            <tr>
              <td><strong>3. KAIST CoE PhD Fellowship / Prestige Scholarship</strong><br/>(工学院直博/普博旗舰)</td>
              <td><strong>100% 全免</strong><br/>(保障 8 个正规博士学期)</td>
              <td>CoE PhD Fellowship 高达 <strong>2,500,000 KRW/月 (~$1,850/月，约 1.35万 RMB/月)</strong>；Prestige 额外叠加 30万 KRW/月</td>
              <td>针对申请机械系 (ME)、电子系 (EE)、AI 半导体等工学院博士/硕博连读的顶尖申请人，有顶会或高水平本科科研者优先</td>
            </tr>
            <tr>
              <td><strong>4. Global Korea Scholarship (GKS-G 韩国政府奖学金)</strong><br/>(University / Embassy Track)</td>
              <td><strong>100% 全免</strong><br/>(NIIED 与 KAIST 共同全额豁免)</td>
              <td>学位期约 <strong>1,380,000 KRW/月</strong> (年总计 1,656万 KRW) + <strong>往返国际机票 + 安家费 + 医疗保险</strong></td>
              <td>每年 2–3 月通过 KAIST (University Track) 或大使馆申报；注意无 TOPIK 5级者需先读 1 年免费韩语预科，赶时间者首选前三种校内全奖</td>
            </tr>
          </tbody>
        </table>
      </div>
      {page_footer(10, "第九章 (KAIST 专章三)：金在哲 AI 大学院、四大全额奖学金矩阵与申请时间轴")}
    </section>
    """

    # =========================================================================
    # PAGE 11: SUSTECH AUTOMATION CURRICULUM MAPPING TO KAIST & 3 TRACKS
    # =========================================================================
    p11 = f"""
    <section class="page" id="page-11">
      {page_header("CHAPTER 10 · SUSTECH AUTOMATION CURRICULUM SYNERGY WITH KAIST LABS", "第十章：南科大自动化课程体系与三大前沿赛道及 KAIST 实验室精准映射")}
      <div class="page-body">
        <div class="card teal-card" style="padding:7px 10px;">
          <div class="card-title" style="margin-bottom:3px;">
            <span>为什么南科大自动化与智能制造学院本科生的知识结构在申请 KAIST 时具有显著比较优势？</span>
            <span class="pill pill-teal">SUSTech × KAIST Synergy</span>
          </div>
          <p style="font-size:7.5pt; color:#134E4A; line-height:1.35;">
            南科大采用全英文原版教材与大一/大二通识理工筑基、早进课题组的培养模式。自动化专业横跨<strong>“控制科学数学内核 + 机电与嵌入式硬件底座 + 人工智能算法”</strong>三大维度。当纯计算机系申请者在面对四足机器人动力学雅可比矩阵或芯片电源环路传递函数时束手无策，而纯机械系申请者在面对 PyTorch 分布式强化学习或 Verilog 状态机时代码薄弱，<strong>南科大自动化学生恰好处于 KAIST 教授最渴求的“软硬兼修、数理扎实”黄金交叉点</strong>。
          </p>
        </div>

        <table class="exec-table">
          <thead>
            <tr>
              <th style="width:19%;">南科大自动化核心课程群</th>
              <th style="width:27%;">核心数学方程与工程方法论</th>
              <th class="kaist-th" style="width:27%;">无缝衔接的 KAIST 顶级学院与实验室</th>
              <th style="width:27%;">建议在课程大作业中延伸的科研升级点</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>1. 自动控制原理 &amp; 现代控制理论</strong></td>
              <td>反馈误差 <span class="formula-inline">e(t) = r(t) − y(t)</span>、状态空间方程 <span class="formula-inline">ẋ = Ax + Bu</span>、李雅普诺夫函数 <span class="formula-inline">V(x) &gt; 0, V̇(x) ≤ 0</span>、卡尔曼滤波 (EKF/UKF)</td>
              <td><strong>KAIST ME / Robotics Program</strong>：<br/>DRCD Lab (朴海元)、USR Group (沈炫彻)</td>
              <td>不要止步于 MATLAB 倒立摆仿真！将 LQR 与扩展卡尔曼滤波移植到 C++ 并在 MuJoCo/RaiSim 中控制双轮足平衡机器人</td>
            </tr>
            <tr>
              <td><strong>2. 最优控制、凸优化 &amp; 模型预测控制 (MPC)</strong></td>
              <td>滚动时域性能指标 <span class="formula-inline">J = ∑ (x<sub>k</sub><sup>T</sup>Qx<sub>k</sub> + u<sub>k</sub><sup>T</sup>Ru<sub>k</sub>)</span>、稀疏二次规划 (Sparse QP)、摩擦锥与接触力约束</td>
              <td><strong>KAIST DRCD Lab (朴海元)</strong> &amp; <strong>RaiLab (黄宝济民)</strong></td>
              <td>直接使用朴海元教授开源的 <strong>qpSWIFT</strong> 求解器替代通用 OSQP，实现四足机器人腾空对角小跑 (Trotting) 实时 MPC 控制器</td>
            </tr>
            <tr>
              <td><strong>3. 机器人学导论 &amp; 机电传动控制</strong></td>
              <td>正逆运动学、空间向量代数、拉格朗日动力学 <span class="formula-inline">M(q)q̈ + C(q,q̇)q̇ + g(q) = τ + J<sup>T</sup>F<sub>ext</sub></span>、FOC 磁场定向矢量控制</td>
              <td><strong>KAIST Hubo Lab / 5D AI-RI</strong> &amp; <strong>RaiLab (RAIBO2 硬件组)</strong></td>
              <td>自己动手设计或改装一个行星减速准直驱关节 (QDD Actuator)，测绘扭矩-转速效率云图（直接对标 RAIBO2 Nature 论文方法）</td>
            </tr>
            <tr>
              <td><strong>4. 数字电路、微机原理、嵌入式系统 &amp; FPGA</strong></td>
              <td>Verilog 状态机、AXI 总线协议、STM32 实时中断、CAN-FD / EtherCAT 工业实时总线、低延迟 DMA 传输</td>
              <td><strong>KAIST AI 半导体大学院 / EE</strong>：<br/>CAMEL Lab (郑明秀 CXL)、PIM Center (柳会俊)</td>
              <td>在 Xilinx Zynq/Ultrascale+ FPGA 开发板上实现一个带硬件预取缓存的矩阵乘法加速器，或低延迟传感器硬件时间同步模块</td>
            </tr>
            <tr>
              <td><strong>5. 机器学习、深度学习、计算机视觉 &amp; 强化学习</strong></td>
              <td>马尔可夫决策过程 (MDP)、策略梯度 PPO、3D 视觉点云配准、扩散变换器 (DiT) 与流匹配 VLA</td>
              <td><strong>KAIST 金在哲 AI 大学院 / SoC</strong>：<br/>NVIDIA-KAIST Lab、CVLAB (金承龙)、MLILab</td>
              <td>结合南科大自动化场景，在 Isaac Lab 或 RaiSim 中训练“RL 底层运动策略 + VLM 高层导航指令”分层具身智能体</td>
            </tr>
            <tr>
              <td><strong>6. 信号与系统、数字信号处理 &amp; 电磁场基础</strong></td>
              <td>频域波特图、拉普拉斯/傅里叶变换、S 参数阻抗匹配、高频传输线串扰抑制</td>
              <td><strong>KAIST EE TERA Lab (金正浩 HBM/HBF)</strong></td>
              <td>用深度强化学习或贝叶斯优化自动搜索多层高速电路去耦电容排布，最小化电源阻抗峰值（完美匹配 TERA Lab 课题）</td>
            </tr>
          </tbody>
        </table>

        <div class="grid-3">
          <div class="card amber-card">
            <div class="card-title"><span>数学底蕴包装法则</span><span class="pill pill-amber">Math Edge</span></div>
            <p style="font-size:7.3pt; color:#78350F; line-height:1.35;">
              在撰写 KAIST 个人陈述 (SOP) 与简历时，务必突出你在<strong>《线性代数》《矩阵分析》《凸优化》《现代控制》中的满绩或 A+ 成绩</strong>。韩国顶尖工科教授极度推崇能手推动力学梯度与稳定性证明的学生。
            </p>
          </div>
          <div class="card kaist-card">
            <div class="card-title"><span>C++ 与 Linux 硬性门槛</span><span class="pill pill-blue">Code Standard</span></div>
            <p style="font-size:7.3pt; color:#1E3A8A; line-height:1.35;">
              无论是 RaiLab 的 <code>RaiSim</code>、DRCD 的 <code>qpSWIFT</code>，还是 CAMEL Lab 的 CXL 模拟器与 CASYS 的 <code>LLMServingSim</code>，<strong>现代 C++ (C++17/20) + Eigen + CMake + Linux 是绝对通用语言</strong>。大二务必摆脱纯 MATLAB 依赖。
            </p>
          </div>
          <div class="card teal-card">
            <div class="card-title"><span>深圳供应链地利赋能</span><span class="pill pill-teal">Shenzhen Advantage</span></div>
            <p style="font-size:7.3pt; color:#134E4A; line-height:1.35;">
              利用南科大地处深圳南山区的独特优势，本科期间通过科创竞赛或本研一体项目完成<strong>至少 1 台真实物理样机（四足/双臂/无人机/FPGA 板卡）</strong>。KAIST 教授对有实机调试经验的本科生青睐有加。
            </p>
          </div>
        </div>
      </div>
      {page_footer(11, "第十章：南科大自动化核心课程体系与 KAIST 顶级实验室课题精准映射")}
    </section>
    """

    # =========================================================================
    # PAGE 12: SUSTECH Y1-Y4 FOUR-YEAR GROWTH ROADMAP & GANTT
    # =========================================================================
    p12 = f"""
    <section class="page" id="page-12">
      {page_header("CHAPTER 11 · SUSTECH AUTOMATION Y1–Y4 FOUR-YEAR EXECUTION ROADMAP", "第十一章：南科大自动化大一至大四 (Y1–Y4) 全周期成长与深造冲击路线图")}
      <div class="page-body">
        <div class="svg-box">
          {charts.chart_09_sustech_4yr_gantt()}
        </div>

        <div class="grid-2">
          <div class="card">
            <div class="card-title"><span>大一 (Year 1)：数理满分筑基与 Linux/C++ 工具链觉醒</span><span class="pill pill-dark">Phase 1 · Foundation</span></div>
            <ul class="tight-list">
              <li><strong>GPA 生命线 (目标 ≥ 3.75/4.0)：</strong>全力死磕《高等数学A》《线性代数A》《大学物理》与《C/C++程序设计》。南科大通识年成绩直接决定大二选专业优先级与未来 KAIST GPS 校长奖学金提名资格。</li>
              <li><strong>工程工具链破冰：</strong>安装双系统 Ubuntu 22.04/24.04，熟练掌握 Git、CMake、现代 C++ (<code>Eigen</code> 矩阵库) 与 PyTorch；大一暑假参加学校机器人队 (RoboMaster 南科大师兄团队) 或电子设计竞赛夏令营，掌握 STM32 + FreeRTOS + CAN 总线控制无刷电机。</li>
              <li><strong>英语早鸟计划：</strong>趁大一词汇量巅峰，大一暑假或大二上一次性考出 <strong>IELTS ≥ 7.0 (小分 ≥ 6.0) 或 TOEFL ≥ 98</strong>，彻底解放后续两年的科研时间。</li>
            </ul>
          </div>

          <div class="card">
            <div class="card-title"><span>大二 (Year 2)：进组科研立项与 KAIST 开源栈首次复现</span><span class="pill pill-teal">Phase 2 · Lab Immersion</span></div>
            <ul class="tight-list">
              <li><strong>精准进入南科大导师课题组：</strong>大二上主动联系自动化与智能制造学院、机器人研究院或电子系教授（聚焦足式/灵巧手控制、无人系统 SLAM、或 FPGA/智能芯片方向），开启“本科生科研 (UROP/大创)”。</li>
              <li><strong>复现 KAIST 核心开源工具：</strong>
                <br/>• 选机器人方向者：下载编译 <strong>KAIST RaiSim</strong> 与 <strong>qpSWIFT</strong>，把《自动控制原理》《现代控制》课上的理论变成三维四足机器人仿真Demo。
                <br/>• 选半导体/AI Infra 方向者：学习 Verilog 与计算机体系结构，跑通 <strong>CASYS LLMServingSim</strong> 或 CXL 内存扩展仿真实验。
              </li>
              <li><strong>竞赛淬炼：</strong>作为核心算法或硬件主力参加全国大学生机器人大赛 (RoboMaster/ROBOCON)、全国电子设计竞赛或 ICRA 机器人挑战赛。</li>
            </ul>
          </div>
        </div>

        <div class="grid-2">
          <div class="card kaist-card">
            <div class="card-title"><span>大三 (Year 3)：一作顶会冲刺、海外暑研与陶瓷锁定</span><span class="pill pill-blue">Phase 3 · Paper &amp; Outreach</span></div>
            <ul class="tight-list">
              <li><strong>顶会论文产出 (核心胜负手)：</strong>
                <br/>• <strong>机器人/具身赛道：</strong>瞄准大三寒假 <strong>IROS</strong> (通常 3 月截稿)、<strong>CoRL</strong> (6 月截稿) 或大四初 <strong>ICRA</strong> (9 月截稿)，哪怕是 Workshop 一作或正刊共一，在申请 KAIST 时都具备碾压级优势。
                <br/>• <strong>AI 半导体/系统赛道：</strong>瞄准 <strong>DAC / DATE / ICCAD / IISWC / ISPASS</strong> 或 IEEE CAL 短文。
                <br/>• <strong>AI 大模型赛道：</strong>瞄准 <strong>NeurIPS / ICML / ICLR / CVPR / AAAI</strong>。
              </li>
              <li><strong>大三暑假 (Y3 Summer) 科研跃迁：</strong>积极申请 KAIST 暑期本科生国际研习项目或提前以远程/访问科研实习生身份介入意向导师课题；搭建个人英文学术主页 (<code>github.io</code>)。</li>
            </ul>
          </div>

          <div class="card amber-card">
            <div class="card-title"><span>大四 (Year 4)：Early Track 全奖收割与毕设无缝衔接</span><span class="pill pill-amber">Phase 4 · Harvest &amp; Transition</span></div>
            <ul class="tight-list">
              <li><strong>9月–11月：黄金精准套磁 (Pre-Contact)：</strong>向 KAIST 目标列表中的 3–5 位教授发送定制化陶瓷邮件（附 CV、成绩单、一页式 Technical Pitch Slide 及复现视频链接），完成 Zoom 技术面试并拿到口头接收承诺。</li>
              <li><strong>12月–1月：提交 KAIST Fall Early Track 网申：</strong>强烈建议走 <strong>Early Track (12月开放)</strong>，此时实验室全奖名额与 GPS 校长奖学金名额最充裕；次年 3 月即可拿到全额奖学金录取通知书！</li>
              <li><strong>大四下 (3月–6月)：</strong>可同时评估是否申报<strong>清华-KAIST 机械双硕士项目</strong>或欧美名校 Offer 对比，利用本科毕业设计提前开展 KAIST 硕士课题预研。</li>
            </ul>
          </div>
        </div>
      </div>
      {page_footer(12, "第十一章：南科大自动化本科四年 (Y1–Y4) 全周期课程、科研、论文与申请路线图")}
    </section>
    """

    # =========================================================================
    # PAGE 13: HIGH-VALUE OPEN SOURCE PROJECTS, SIMULATORS & COMPETITIONS
    # =========================================================================
    p13 = f"""
    <section class="page" id="page-13">
      {page_header("CHAPTER 12 · OPEN-SOURCE TECH STACK, SIMULATORS & COMPETITION PLAYBOOK", "第十二章：三大赛道必刷高含金量开源项目、仿真器与硬核竞赛实战清单")}
      <div class="page-body">
        <div class="card dark-card" style="padding:7px 10px;">
          <div class="card-title" style="margin-bottom:2px;">
            <span>实战准则：用“可运行的代码库 + 120秒硬核演示视频”替代空洞的简历形容词</span>
            <span class="pill pill-amber">SHOW, DON'T JUST TELL</span>
          </div>
          <p style="font-size:7.4pt; color:#CBD5E1; line-height:1.34;">
            KAIST 教授每年收到数百封陶瓷信。平庸的申请者只会在邮件里写“我对贵组很感兴趣”；而顶级申请者会写：<strong>“我已用贵组开源的 RaiSim / qpSWIFT / LLMServingSim 复现了您 2025/2026 论文中的基线，并在南科大四足样机/FPGA 上测试了改进算法，这是我的 GitHub 仓库与 YouTube/Bilibili 演示链接。”</strong>以下为三大赛道必刷开源核武器清单：
          </p>
        </div>

        <table class="exec-table">
          <thead>
            <tr>
              <th style="width:15%;">所属前沿赛道</th>
              <th class="kaist-th" style="width:23%;">必刷开源框架 / 仿真器名称</th>
              <th style="width:32%;">技术内核与关联 KAIST 实验室</th>
              <th style="width:30%;">南科大本科生高含金量练手项目 (Portfolio Project)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td rowspan="3"><strong>赛道 II：<br/>Physical AI 与<br/>足式/人形控制</strong></td>
              <td><strong>1. RaiSim &amp; raisimGymTorch</strong><br/>(<code>raisim.com</code>)</td>
              <td><strong>KAIST RaiLab (黄宝济民教授) 官方自研物理引擎</strong>。学术界凭 <code>.edu.cn</code> 邮箱即可免费申请 Academic License，C++ 底层极速并行采样。</td>
              <td>在 <code>raisimGymTorch</code> 中导入自定义 URDF 四足或双轮足模型，加入电机反电动势与延迟建模，训练爬楼梯与抗侧向冲击 RL 策略。</td>
            </tr>
            <tr>
              <td><strong>2. qpSWIFT 稀疏 QP 求解器</strong><br/>(<code>github.com/qpSWIFT</code>)</td>
              <td><strong>KAIST DRCD Lab (朴海元教授) 官方开源</strong>。专为嵌入式机器人控制设计的超高速稀疏二次规划 C/C++ 求解器，已被 PX4 等广泛集成。</td>
              <td>用 C++ 编写单刚体动力学 (SRBD) 四足 MPC 控制器，调用 <code>qpSWIFT</code> 实时求解地面反作用力，对比其与 OSQP 在 ARM 处理器上的耗时。</td>
            </tr>
            <tr>
              <td><strong>3. NVIDIA Isaac Lab &amp; LeRobot / π<sub>0</sub> (OpenPi)</strong></td>
              <td>NVIDIA GPU 并行具身强化学习标准栈 + HuggingFace/Physical Intelligence 开源 VLA 双臂具身策略框架。</td>
              <td>在仿真或低成本 SO-100 / RB-Y1 模型上微调流匹配 VLA 策略，实现基于视觉与语言指令的动态抓取与抗干扰纠错。</td>
            </tr>
            <tr>
              <td rowspan="2"><strong>赛道 I：<br/>AI 半导体、<br/>HBM/CXL 与架构</strong></td>
              <td><strong>4. LLMServingSim 2.0 &amp; Simthesizer</strong></td>
              <td><strong>KAIST CASYS Lab (朴钟世教授) 官方开源</strong> (ISPASS 2026 最佳论文 / HPCA 2027)。面向异构 NPU+PIM+HBM 的大模型推理系统级仿真器。</td>
              <td>模拟不同 HBM4 带宽与 CXL 内存池延迟配置下 DeepSeek-MoE / Llama 长上下文推理的 TTFT 与 TPOT 瓶颈，撰写架构优化报告。</td>
            </tr>
            <tr>
              <td><strong>5. Gem5 / Ramulator 2.0 &amp; CXLMemSim</strong></td>
              <td>体系结构与 DRAM/HBM/CXL 内存系统周期精确级标准模拟器，CAMEL Lab 与 TERA Lab 论文实验基石。</td>
              <td>在 Ramulator 2.0 中实现一种针对图神经网络或 KV-Cache 访问模式的自适应硬件预取策略，统计 Cache Hit Rate 与带宽利用率提升。</td>
            </tr>
            <tr>
              <td rowspan="2"><strong>赛道 III：<br/>Agentic AI 与<br/>4D 世界模型</strong></td>
              <td><strong>6. NVIDIA Nemotron / LangGraph / MCP SDK</strong></td>
              <td><strong>NVIDIA-KAIST Agentic AI 联合实验室</strong>核心软件底座；支持工具调用、代码自验证与多智能体状态图编排。</td>
              <td>开发一个“自动化控制系统设计 Multi-Agent”：一个 Agent 负责识别系统传递函数，一个编写 MPC 代码，一个在仿真器中验证稳定裕度。</td>
            </tr>
            <tr>
              <td><strong>7. 3D Gaussian Splatting &amp; CAT-Seg / REPA</strong></td>
              <td><strong>KAIST CVLAB (金承龙) &amp; MLILab (申珍雨)</strong> 代表开源工作，连接三维动态场景实时重建与扩散生成加速。</td>
              <td>将实时 3DGS 语义地图与移动机器人局部避障规划器结合，实现开放词汇导航（如“绕过红色椅子去拧开阀门”）。</td>
            </tr>
          </tbody>
        </table>

        <div class="grid-3">
          <div class="card kaist-card">
            <div class="card-title"><span>顶级竞赛推荐 I：机器人组</span><span class="pill pill-blue">Robotics Comp</span></div>
            <ul class="tight-list">
              <li><strong>ICRA / IROS 四足与灵巧操作国际挑战赛</strong>（直接在顶会现场与 KAIST 师生同台竞技）</li>
              <li><strong>RoboMaster 机甲大师超级对抗赛</strong>（重点沉淀底层电控、状态估计与视觉自瞄 C++ 代码质量）</li>
            </ul>
          </div>
          <div class="card amber-card">
            <div class="card-title"><span>顶级竞赛推荐 II：芯片与嵌入式组</span><span class="pill pill-amber">Silicon Comp</span></div>
            <ul class="tight-list">
              <li><strong>全国大学生集成电路创新创业大赛 / FPGA 创新设计竞赛</strong>（Xilinx/AMD 赛道硬件加速）</li>
              <li><strong>ACM/IEEE ICCAD CAD Contest</strong>（EDA 与芯片物理设计算法国际顶级赛事，TERA Lab 极度认可）</li>
            </ul>
          </div>
          <div class="card teal-card">
            <div class="card-title"><span>顶级竞赛推荐 III：AI 与控制数学组</span><span class="pill pill-teal">AI &amp; Math Comp</span></div>
            <ul class="tight-list">
              <li><strong>NeurIPS / CVPR 国际算法挑战赛</strong>（具身导航、3D 视觉分割或强化学习赛道）</li>
              <li><strong>美国大学生数学建模竞赛 (MCM/ICM) O奖/F奖</strong>（验证英文科技论文写作与快速建模能力）</li>
            </ul>
          </div>
        </div>
      </div>
      {page_footer(13, "第十二章：三大赛道必刷开源框架 (RaiSim/qpSWIFT/LLMServingSim) 与硬核竞赛实战指南")}
    </section>
    """

    # =========================================================================
    # PAGE 14: KAIST PROFESSOR OUTREACH (COLD EMAIL), TECHNICAL PITCH & INTERVIEW
    # =========================================================================
    p14 = f"""
    <section class="page" id="page-14">
      {page_header("CHAPTER 13 · KAIST PROFESSOR OUTREACH, TECHNICAL PITCH & INTERVIEW PLAYBOOK", "第十三章：KAIST 教授精准套磁信模板、Technical Pitch 与实验室面试必胜指南")}
      <div class="page-body">
        <div class="grid-2">
          <div class="card kaist-card">
            <div class="card-title"><span>1. 韩国顶级实验室学术文化与教授选人潜规则</span><span class="pill pill-blue">KAIST Lab Culture</span></div>
            <ul class="tight-list">
              <li><strong>极高的科研专注度与产学交付力：</strong>KAIST 实验室经费极其充裕（兼有国家 NRF/IITP 大项目与三星/SK Hynix/现代/NVIDIA 横向课题），教授最看重学生<strong>① 能否立即上手写高质量 C++/CUDA/Verilog/PyTorch 代码；② 数学与控制物理直觉是否扎实；③ 性格是否踏实坚韧、团队协作良好</strong>。</li>
              <li><strong>陶瓷黄金时间窗口：</strong>
                <br/>• 申请 <strong>秋季入学 (Fall Early/Regular)</strong>：最佳陶瓷期为大三暑假末至大四上 <strong>9月1日 – 11月15日</strong>。
                <br/>• 申请 <strong>春季入学 (Spring Intake)</strong>：最佳陶瓷期为 <strong>5月15日 – 7月25日</strong>。
              </li>
              <li><strong>避坑铁律：</strong>严禁群发千篇一律的模板信！邮件标题必须点明具体方向与你的硬核标签，正文控制在 250 词以内，并附带 <strong>1 页或 3–5 页精炼的 Research Pitch Slides (PDF)</strong>。</li>
            </ul>
          </div>

          <div class="card amber-card">
            <div class="card-title"><span>2. KAIST 课题组面试 (Lab Interview) 三轮通关法则</span><span class="pill pill-amber">Interview Mastery</span></div>
            <ul class="tight-list">
              <li><strong>第一关：博士生/博后预审 (Senior PhD Screening)：</strong>部分热门组（如 RaiLab、DRCD、CAMEL、CVLAB）会先安排组内高年级博士生对你的代码或发给你的小测试题 (Coding/Paper Reading Assignment) 进行评估，务必认真对待每一行代码注释与实验曲线。</li>
              <li><strong>第二关：15分钟英文 Technical Presentation：</strong>教授通常会让你讲 10–12 分钟你本科做过最深入的 1 个项目，再加上 3 分钟对他们组近期 1 篇顶会论文的改进构想 (Future Work Idea)。</li>
              <li><strong>第三关：基础理论追问：</strong>
                <br/>• 机器人组常问：刚体转动惯量张量变换、LQR 与 MPC 的区别、PPO Clip 机制、接触摩擦锥线性化。
                <br/>• 半导体/架构组常问：Cache 一致性协议、HBM TSV 寄生电容效应、Roofline 模型算数强度计算。
              </li>
            </ul>
          </div>
        </div>

        <!-- High-Conversion Cold Email Template Box -->
        <div class="card" style="background:#0F172A; color:#F8FAFC; border:1.5px solid #004191; padding:8px 11px;">
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:5px; border-bottom:1px solid #334155; padding-bottom:4px;">
            <span style="font-size:8.8pt; font-weight:800; color:#FBBF24;">★ 针对 KAIST 顶级导师的高回复率英文套磁信黄金模板 (High-Conversion Pre-Contact Email Template)</span>
            <span class="pill pill-blue">可直接改写使用</span>
          </div>
          <div style="font-family:'Courier New', monospace; font-size:7.2pt; line-height:1.36; color:#E2E8F0;">
            <strong style="color:#38BDF8;">Subject:</strong> Prospective M.S./Ph.D. Applicant (Fall 2027) – SUSTech Automation (GPA 3.85/4.0) – Built MPC/RL Quadruped with [RaiSim / qpSWIFT / CXL Sim]<br/><br/>
            <strong style="color:#38BDF8;">Dear Professor [Last Name, e.g., Hwangbo / Park / Jung / Kim],</strong><br/>
            I am a senior undergraduate in <strong>Automation and Intelligent Manufacturing at Southern University of Science and Technology (SUSTech)</strong>, Shenzhen (Rank: Top 5%, GPA: 3.85/4.0, TOEFL: 102). I am writing to express my strong interest in joining <strong>[Lab Name, e.g., RaiLab / DRCD Lab / CAMEL Lab]</strong> as a thesis M.S. (or M.S.-Ph.D.) student starting in Fall 2027 under the KAIST Scholarship.<br/><br/>
            Motivated by your recent landmark work on <em>"[Insert 2025/2026 Paper Title, e.g., RAIBO2 marathon locomotion in Nature '26 / Contact-Implicit MPC / CXL 3.2 Scale-Up Fabric]"</em>, I reproduced the core baseline using your open-source <strong>[RaiSim / qpSWIFT / LLMServingSim]</strong> in C++ and tested an actuator-aware extension on our 12-DoF quadruped prototype at SUSTech:<br/>
            • <strong style="color:#FBBF24;">Code &amp; 90-sec Demo Video:</strong> [https://github.com/yourname/project-link] (Achieved 18% lower torque saturation on uneven stairs)<br/>
            • <strong style="color:#FBBF24;">Relevant Background:</strong> A+ in Modern Control Theory, Convex Optimization, and Embedded FPGA Systems; First-author paper [submitted to / published in] [ICRA/IROS/DAC 2026].<br/><br/>
            I have attached my <strong>CV, transcripts, and a 3-slide Technical Pitch</strong> outlining two potential research ideas building upon your lab's framework. I would be deeply grateful for a brief 15-minute Zoom meeting at your convenience to discuss how I can contribute to your group.<br/>
            Sincerely, <strong>[Your Name]</strong> | Dept. of Automation, SUSTech | [Personal Webpage Link]
          </div>
        </div>

        <table class="exec-table">
          <thead>
            <tr>
              <th style="width:20%;">3-Slide Technical Pitch 结构</th>
              <th style="width:40%;">核心内容设计规范 (附在陶瓷邮件 PDF 中)</th>
              <th style="width:40%;">为什么能瞬间击中 KAIST 教授痛点？</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Slide 1：硬核自我画像与技术栈矩阵</strong></td>
              <td>顶部列出 GPA、核心数学/控制课满绩分、语言成绩；左侧放南科大实机项目照片（标注你在机械/电控/算法中的独立贡献占比）；右侧列出 C++/CUDA/Verilog/ROS2 熟练度。</td>
              <td>教授在 10 秒内即可确认你不是“只会调包跑 MNIST 的水货”，而是具备完整机器人或硬件系统工程闭环能力的自动化科班精英。</td>
            </tr>
            <tr>
              <td><strong>Slide 2：对目标实验室开源工具的复现与剖析</strong></td>
              <td>展示你实际运行该实验室开源代码 (<code>RaiSim</code> / <code>qpSWIFT</code> / <code>LLMServingSim</code>) 的收敛曲线截图、状态相图或实机对比数据，指出 1 个具体物理或系统瓶颈。</td>
              <td>证明你已经跨过了长达 3–6 个月的新生上手磨合期，入组第一天就能直接接手核心科研任务（这是韩国教授发全奖最看重的指标）。</td>
            </tr>
            <tr>
              <td><strong>Slide 3：面向未来 2 年的课题构想 (Research Proposal)</strong></td>
              <td>基于教授 2025–2026 最新论文的 Limitation，提出 1–2 个数学与工程可行的改进思路（如将接触隐式 MPC 与扩散策略结合，或用 RL 优化 HBF 供电网络）。</td>
              <td>展现你具备独立科研品味 (Research Taste) 与英文学术思辨能力，为后续视频面试提供主动权脚本。</td>
            </tr>
          </tbody>
        </table>
      </div>
      {page_footer(14, "第十三章：KAIST 教授高转化率套磁信模板、3-Slide Technical Pitch 与面试通关法则")}
    </section>
    """

    # =========================================================================
    # PAGE 15: 2026-2035 TEN-YEAR CAREER SIMULATION & RISK HEDGING
    # =========================================================================
    p15 = f"""
    <section class="page" id="page-15">
      {page_header("CHAPTER 14 · 2026–2035 TEN-YEAR CAREER TRAJECTORY & RISK HEDGING", "第十四章：2026–2035 十年职业跃迁路径模拟与地缘/技术周期对冲矩阵")}
      <div class="page-body">
        <div class="grid-3">
          <div class="card kaist-card">
            <div class="card-title"><span>路径 A：全球学术领袖与硅谷核心架构师</span><span class="pill pill-blue">Silicon Valley &amp; Academia</span></div>
            <ul class="tight-list">
              <li><strong>2026–2028 (南科大本科 → KAIST 全奖硕士)：</strong>在 KAIST RaiLab / CAMEL / NVIDIA-KAIST Lab 发表 2 篇顶会一作（如 RSS/ICRA 或 ISCA/NeurIPS），期间获资助赴硅谷 NVIDIA 或 Meta 暑期实习。</li>
              <li><strong>2028–2032 (美国 Top 5 PhD 或 KAIST 直博+美博后)：</strong>凭 KAIST 导师强推进入 MIT/Stanford/UCB 攻博或博后，避开本科直申的惨烈红海。</li>
              <li><strong>2032–2035 (终局坐标)：</strong>硅谷 Frontier AI Lab Principal Scientist ($800k–$1.5M+/年) 或回国任南科大/清华长聘教轨教授 (Tenure-Track PI)。</li>
            </ul>
          </div>

          <div class="card amber-card">
            <div class="card-title"><span>路径 B：深港大湾区具身智能/芯片独角兽联创</span><span class="pill pill-amber">Shenzhen Deep-Tech Founder</span></div>
            <ul class="tight-list">
              <li><strong>2026–2029 (南科大 → KAIST 机器人/AI半导体硕士)：</strong>深度掌握 KAIST 世界领先的高动态双足/四足控制算法、RB-Y1 级双臂灵巧操作或 CXL 低延迟硬件 IP 设计。</li>
              <li><strong>2029–2032 (回深圳加入/创立硬科技独角兽)：</strong>将 KAIST 的顶级算法架构与深圳南山/宝安 2 小时机电供应链结合，获红杉/深圳科创委/大疆生态基金天使投资。</li>
              <li><strong>2032–2035 (终局坐标)：</strong>大湾区具身机器人或端侧算力芯片领军企业 CTO / 联合创始人，享受全球机器人量产爆发期股权红利。</li>
            </ul>
          </div>

          <div class="card teal-card">
            <div class="card-title"><span>路径 C：韩国半导体与机器人巨头跨国首席研发</span><span class="pill pill-teal">Korea Tier-1 R&amp;D Leader</span></div>
            <ul class="tight-list">
              <li><strong>2026–2030 (南科大 → KAIST 硕博连读 / 产学项目)：</strong>在 AI 半导体大学院 (TERA/PIM) 或金在哲 AI 院攻读学位，直接参与三星电子或 SK Hynix 委托定制课题。</li>
              <li><strong>2030–2035 (入职板桥/利川/首尔顶级研究院)：</strong>以高级研究员 (Senior/Principal Engineer) 身份入职 SK Hynix HBM5/HBF 架构部、Samsung Research Robotics 或 Panmnesia，享受高额 PS 利润分红、外籍专家个税减半与极高工作生活性价比。</li>
            </ul>
          </div>
        </div>

        <table class="exec-table">
          <thead>
            <tr>
              <th style="width:18%;">潜在外部风险与周期冲击</th>
              <th style="width:24%;">对单一路径学生的传统冲击</th>
              <th class="kaist-th" style="width:30%;">“南科大自动化 + KAIST”复合背景的对冲机制</th>
              <th style="width:28%;">提前布局的个人反脆弱动作</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>1. 中美地缘摩擦与欧美敏感专业签证收紧</strong></td>
              <td>仅盯着美国直博的同学一旦遭遇 F1 Check 拒签，往往错失整年入学窗口且沉没成本巨大</td>
              <td><strong>KAIST 位于韩国且全英文授课、全奖保障</strong>，D-2 留学签证与 E-3/E-7 研发工作签极度稳定；且在 KAIST 期间仍可自由参加全球顶会并与美企合作</td>
              <td>大四上同步实施“<strong>KAIST Early 全奖主攻 + 港科/清华/南科大本院或欧洲 ETH 联申</strong>”双保险组合</td>
            </tr>
            <tr>
              <td><strong>2. 纯软件 LLM 泡沫退潮或算力范式转移</strong></td>
              <td>只会调 API 或做表层 Prompt 微调的纯软件工程师面临被 AI Coding Agent 自身替代的危机</td>
              <td><strong>物理世界力学约束与半导体电磁物理定律不可被纯文本替代</strong>。掌握 CXL/HBM 硬件架构或接触隐式 MPC+RL 物理控制的工程师永远处于金字塔尖</td>
              <td>坚守“<strong>底层数学控制方程 + 硬件微架构/机电实机 + 顶层 AI 算法</strong>”三位一体能力模型</td>
            </tr>
            <tr>
              <td><strong>3. 半导体与机器人行业景气周期波动</strong></td>
              <td>单一押注某家初创公司或单一细分岗位者易受融资寒冬波及</td>
              <td>自动化 + KAIST 背景具备极强的<strong>跨赛道迁移弹性</strong>：机器人实时控制 C++ 能力可直接平移至自动驾驶、低空经济 eVTOL、半导体设备精密运动控制</td>
              <td>保持核心代码库模块化，在硕博期间同时涉猎<strong>嵌入式硬件加速与机器学习控制算法</strong></td>
            </tr>
            <tr>
              <td><strong>4. 韩国职场文化或语言适应顾虑</strong></td>
              <td>担心不会韩语在韩国生活不便，或担心传统韩企年功序列文化</td>
              <td>KAIST 校园与实验室 100% 英文学术生态；而 SK Hynix/三星/NAVER 核心 AI 与芯片研究院已全面推行美式绩效制与全球英文办公，且你随时拥有回深港或赴欧美的主动权</td>
              <td>在校期间选修 1–2 门 KAIST 提供的免费初级韩语生活课（掌握基础日常交流即可大幅提升生活幸福感）</td>
            </tr>
          </tbody>
        </table>

        <div class="card dark-card" style="padding:7px 10px;">
          <div class="card-title" style="margin-bottom:2px;">
            <span>2026–2035 十年复利核心公式：个体技术杠杆 × 稀缺生态位</span>
            <span class="pill pill-amber">COMPOUNDING FORMULA</span>
          </div>
          <p style="font-size:7.4pt; color:#E2E8F0; line-height:1.35;">
            <strong>个体十年跃迁价值 = [南科大自动化数理与机电底蕴] × [KAIST 全球顶尖实验室背书与顶会一作] × [中(硬件供应链) · 韩(HBM/CXL与高动态机器人) · 美(基础模型与算力生态) 跨国套利能力]</strong>。当同龄人在单一内卷赛道拼消耗时，你通过跨国生态位组合实现了指数级复利。
          </p>
        </div>
      </div>
      {page_footer(15, "第十四章：2026–2035 十年三条黄金职业跃迁路径模拟与风险对冲矩阵")}
    </section>
    """

    # =========================================================================
    # PAGE 16: ACTION CHECKLIST, SCORECARD & GITHUB CONTINUOUS UPDATE SOP
    # =========================================================================
    p16 = f"""
    <section class="page" id="page-16">
      {page_header("CHAPTER 15 · ACTION CHECKLIST, SELF-ASSESSMENT SCORECARD & GITHUB SOP", "第十五章：南科大自动化成长执行检查清单 (Checklist) 与白皮书持续更新协议")}
      <div class="page-body">
        <div class="grid-2">
          <div class="card kaist-card">
            <div class="card-title"><span>1. 冲击 KAIST 全奖硕博硬性交付物检查清单 (Deliverables Checklist)</span><span class="pill pill-blue">Must-Have Checklist</span></div>
            <ul class="tight-list">
              <li><strong>[ ] 学术绩点与核心课成绩单：</strong>总 GPA ≥ 3.6/4.0（冲击 GPS 校长奖学金或直博 Fellowship 建议 ≥ 3.8/4.0）；《线性代数》《自动控制原理》《现代控制理论》《C++》《嵌入式系统》均为 A 或 A+。</li>
              <li><strong>[ ] 标准化英语成绩单：</strong>IELTS Academic ≥ 6.5 (推荐 ≥ 7.0) 或 TOEFL iBT ≥ 83 (推荐 ≥ 95)，有效期覆盖网申截止日。</li>
              <li><strong>[ ] 至少 1 项 KAIST 实验室同源开源复现项目：</strong>GitHub 仓库含清晰英文 README、架构图与 90–120 秒运行演示视频（基于 <code>RaiSim</code>、<code>qpSWIFT</code>、<code>LLMServingSim 2.0</code>、<code>Ramulator 2.0</code> 或 <code>Isaac Lab</code>）。</li>
              <li><strong>[ ] 学术论文或顶会 Workshop 经历：</strong>至少 1 篇在投或已录用的英文会议/期刊论文（ICRA / IROS / CoRL / DAC / ISCA / IISWC / NeurIPS / CVPR 等）。</li>
              <li><strong>[ ] 定制化套磁资产包 (Outreach Kit)：</strong>1 页式英文 Academic CV + 3 页式 Technical Pitch PDF + 3 位南科大教授强力英文推荐信。</li>
            </ul>
          </div>

          <div class="card teal-card">
            <div class="card-title"><span>2. 本白皮书与 Skill 资产库 GitHub 版本化维护协议 (Zero-Waste SOP)</span><span class="pill pill-teal">GitHub Ready Hub</span></div>
            <ul class="tight-list">
              <li><strong>完整持久化工程目录 (<code>/home/antigravity/ai_strategy_whitepaper_hub/</code>)：</strong>
                <br/>• <code>STRATEGIC_MEMORY_AND_UPDATE_SOP.md</code>：保存三极分析框架、16页版面架构与排版铁律。
                <br/>• <code>data_baseline_2026.json</code>：结构化存储 HBM 份额、薪酬基准及 KAIST 三大学院、12大旗舰实验室与四大奖学金最新数据。
                <br/>• <code>scripts/charts.py</code>：9 张纯矢量高对比度 SVG 图表生成引擎。
                <br/>• <code>scripts/styles.py</code> &amp; <code>scripts/build_pdf.py</code>：Obsidian Titanium 主题 CSS、16页零溢出自动审计器与 Playwright PDF 编译器。
              </li>
              <li><strong>一键增量更新与打包推送：</strong>未来任何年度（如 2027、2028）只需调用 <code>/sustech-ai-strategy-pdf-updater</code> Skill，更新 JSON 与对应段落，运行 <code>python3 scripts/build_pdf.py</code> 即可在 30 秒内生成零溢出的全新 16 页 PDF 并打包推送到 GitHub。</li>
            </ul>
          </div>
        </div>

        <table class="exec-table">
          <thead>
            <tr>
              <th style="width:16%;">评估维度 (权重)</th>
              <th style="width:28%;">青铜级 (Bronze · 60–75分)</th>
              <th style="width:28%;">白银级 (Silver · 76–88分 · 稳拿 KAIST 全奖)</th>
              <th class="kaist-th" style="width:28%;">王者级 (Gold · 89–100分 · 冲击 GPS/直博旗舰)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>1. 数理与控制 GPA<br/>(权重 25%)</strong></td>
              <td>GPA 3.3–3.5；核心控制与数学课良好，能看懂状态空间与拉格朗日方程</td>
              <td><strong>GPA 3.6–3.79</strong>；《现代控制》《凸优化》《线性代数》达 A 档，能独立推导 MPC 与卡尔曼滤波</td>
              <td><strong>GPA ≥ 3.80 (专业前 5%–10%)</strong>；能手推接触隐式动力学梯度、李群状态估计或芯片传输线方程</td>
            </tr>
            <tr>
              <td><strong>2. 代码与硬件工程<br/>(权重 25%)</strong></td>
              <td>熟悉 Python 与 MATLAB，做过课内 STM32 或基础 ROS 小车实验</td>
              <td><strong>精通现代 C++ (Eigen) / Linux / ROS2 或 Verilog FPGA</strong>；完整跑通并改装过 <code>RaiSim</code> / <code>qpSWIFT</code></td>
              <td><strong>拥有高 Star 开源仓库与实机样机</strong>（自研四足/双臂/FPGA 加速卡），代码达到工业级低延迟标准</td>
            </tr>
            <tr>
              <td><strong>3. 科研论文产出<br/>(权重 30%)</strong></td>
              <td>参与过南科大课题组大创项目或科创比赛，有完整英文技术报告但无正式发表</td>
              <td><strong>拥有 1 篇国际会议 (如 ICRA/IROS/DATE) 共一/二作或在投一作</strong>，经历过完整审稿回复周期</td>
              <td><strong>拥有 1–2 篇顶会 (ICRA/CoRL/ISCA/NeurIPS/CVPR) 或 SCI 一区学生一作</strong>，学术品味成熟</td>
            </tr>
            <tr>
              <td><strong>4. 英文交流与陶瓷<br/>(权重 20%)</strong></td>
              <td>IELTS 6.5 / TOEFL 85；按常规网申流程提交材料，未提前深度套磁</td>
              <td><strong>IELTS 7.0 / TOEFL 95+</strong>；提前 3 个月发定制 Pitch 邮件，顺畅完成 15 分钟全英文技术面试</td>
              <td><strong>英文流利自信</strong>；在顶会现场或线上与 KAIST 教授深度探讨课题，获教授主动邀请并提名 GPS/CoE 奖学金</td>
            </tr>
          </tbody>
        </table>

        <div class="card amber-card" style="padding:8px 11px;">
          <div class="card-title" style="margin-bottom:3px;">
            <span>结语：致南方科技大学自动化与智能制造学院学子的一封战略寄语</span>
            <span class="pill pill-amber">FINAL MANIFESTO · 2026–2035</span>
          </div>
          <p style="font-size:7.5pt; color:#78350F; line-height:1.38;">
            站在 2026 年的时空节点回望，AI 已经从屏幕里的对话气泡真正走向了<strong>硅片深处的 HBM4E/CXL 高速互连</strong>与<strong>物理世界中奔跑完 42.195 公里马拉松的具身机器人</strong>。作为身处深圳全球硬件创新中心、接受南科大现代理工科精英教育的自动化人，你手中握着打开物理智能时代最宝贵的两把钥匙：<strong>反馈控制的数学确定性</strong>与<strong>软硬协同的系统工程力</strong>。将视野放宽至美·中·韩三极竞合的全球棋盘，善用 <strong>KAIST 顶级研究生项目</strong>这一高性价比、全额奖学金、产学深度融合的战略支点，你将在 2026–2035 的十年大周期中完成从优秀工科生到全球硬科技领军者的华丽跃迁！
          </p>
        </div>
      </div>
      {page_footer(16, "第十五章：执行检查清单、自评打分卡与 GitHub 持续更新协议 (全书完)")}
    </section>
    """

    pages_html = "\n".join([p01, p02, p03, p04, p05, p06, p07, p08, p09, p10, p11, p12, p13, p14, p15, p16])

    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8"/>
  <title>AI时代大国竞合与个体跃迁：中美韩前沿产业、KAIST顶级深造与南科大自动化成长战略白皮书 (2026–2035)</title>
  <style>{css}</style>
</head>
<body>
{pages_html}
</body>
</html>
"""
    return full_html


def compile_and_audit() -> None:
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    html_content = build_html()
    HTML_OUT.write_text(html_content, encoding="utf-8")
    print(f"[1/4] Wrote HTML template to: {HTML_OUT}")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 794, "height": 1123}, device_scale_factor=2)
        page = context.new_page()
        page.goto(f"file://{HTML_OUT}", wait_until="networkidle")

        print("\n=== PAGE OVERFLOW AUDIT ===")
        pages = page.query_selector_all(".page")
        all_ok = True
        for idx, el in enumerate(pages, start=1):
            metrics = el.evaluate("node => ({scroll: node.scrollHeight, client: node.clientHeight})")
            scroll_h = metrics["scroll"]
            client_h = metrics["client"]
            status = "OK" if scroll_h <= client_h else f"OVERFLOW (+{scroll_h - client_h}px)"
            if scroll_h > client_h:
                all_ok = False
            print(f"Page {idx:02d}: scroll={scroll_h} / client={client_h} -> {status}")

            # Save high-res PNG preview for visual inspection
            png_path = PREVIEW_DIR / f"page_{idx:02d}.png"
            el.screenshot(path=str(png_path))

        print(f"\n[2/4] Saved {len(pages)} page preview PNGs to: {PREVIEW_DIR}")

        # Export A4 PDF
        page.pdf(
            path=str(PDF_OUT_MAIN),
            format="A4",
            print_background=True,
            margin={"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"},
            prefer_css_page_size=True,
        )
        page.pdf(
            path=str(PDF_OUT_HUB),
            format="A4",
            print_background=True,
            margin={"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"},
            prefer_css_page_size=True,
        )
        browser.close()

    print(f"[3/4] Compiled PDF to: {PDF_OUT_MAIN}")
    print(f"[4/4] Compiled backup PDF in hub: {PDF_OUT_HUB}")
    if not all_ok:
        sys.exit(1)


if __name__ == "__main__":
    compile_and_audit()
