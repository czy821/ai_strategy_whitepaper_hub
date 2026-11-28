# -*- coding: utf-8 -*-
"""
CSS Design System for SUSTech AIM Sophomore Dual-Track Growth Plans (2026-2035).
Strict A4 zero-overflow pagination (210mm x 297mm).
Supports two coordinated visual themes:
  - 'path_a': Obsidian Titanium & Forge Amber (Industrial & Special Physical AI Closed-Loop)
  - 'path_b': Deep Space Navy & Cobalt Violet (Physical AI & World Models Frontier Research)
"""


def get_css(theme: str = "path_a") -> str:
    if theme == "path_b":
        stripe_grad = "linear-gradient(180deg, #6D28D9 0%, #1D4ED8 52%, #0EA5E9 100%)"
        glow1 = "rgba(109, 40, 217, 0.34)"
        glow2 = "rgba(29, 78, 216, 0.25)"
        banner_grad = "linear-gradient(90deg, #0B132B 0%, #1E1B4B 72%, #4F46E5 100%)"
        tag_bg = "rgba(109, 40, 217, 0.92)"
        pill_bg = "rgba(109, 40, 217, 0.22)"
        pill_border = "#8B5CF6"
        pill_color = "#DDD6FE"
        hl_color = "#38BDF8"
        sub_border = "#6D28D9"
        h2_default = "#6D28D9"
        toc_num = "#6D28D9"
        kicker_color = "#A78BFA"
    else:
        stripe_grad = "linear-gradient(180deg, #1D4ED8 0%, #0EA5E9 52%, #D95D24 100%)"
        glow1 = "rgba(29, 78, 216, 0.34)"
        glow2 = "rgba(217, 93, 36, 0.24)"
        banner_grad = "linear-gradient(90deg, #0B132B 0%, #162238 76%, #1D4ED8 100%)"
        tag_bg = "rgba(217, 93, 36, 0.92)"
        pill_bg = "rgba(217, 93, 36, 0.20)"
        pill_border = "#D95D24"
        pill_color = "#FDBA74"
        hl_color = "#F59E0B"
        sub_border = "#D95D24"
        h2_default = "#D95D24"
        toc_num = "#D95D24"
        kicker_color = "#38BDF8"

    return f"""
@page {{
  size: A4 portrait;
  margin: 0;
}}

* {{
  box-sizing: border-box;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}}

html, body {{
  margin: 0;
  padding: 0;
  background: #FFFFFF;
  font-family: 'Noto Sans CJK SC', 'Noto Sans', 'PingFang SC', 'Microsoft YaHei', sans-serif;
  color: #1E293B;
  font-size: 8.55pt;
  line-height: 1.45;
}}

.page {{
  width: 210mm;
  height: 297mm;
  position: relative;
  overflow: hidden;
  page-break-after: always;
  break-after: page;
  background: #FFFFFF;
  padding: 11mm 12.5mm 10mm 12.5mm;
  display: flex;
  flex-direction: column;
}}

.page:last-child {{
  page-break-after: auto;
  break-after: auto;
}}

/* ==================== COVER PAGE ==================== */
.cover-page {{
  padding: 0;
  background: #0B132B;
  color: #FFFFFF;
}}

.cover-grid-bg {{
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(rgba(148, 163, 184, 0.08) 1px, transparent 1px),
    linear-gradient(90deg, rgba(148, 163, 184, 0.08) 1px, transparent 1px);
  background-size: 14mm 14mm;
  pointer-events: none;
}}

.cover-accent-stripe {{
  position: absolute;
  left: 0;
  top: 0;
  bottom: 0;
  width: 6mm;
  background: {stripe_grad};
}}

.cover-glow {{
  position: absolute;
  right: -35mm;
  top: -25mm;
  width: 145mm;
  height: 145mm;
  border-radius: 50%;
  background: radial-gradient(circle, {glow1} 0%, rgba(11, 19, 43, 0) 70%);
}}

.cover-glow-2 {{
  position: absolute;
  left: 20mm;
  bottom: 35mm;
  width: 115mm;
  height: 115mm;
  border-radius: 50%;
  background: radial-gradient(circle, {glow2} 0%, rgba(11, 19, 43, 0) 70%);
}}

.cover-inner {{
  position: relative;
  z-index: 2;
  height: 100%;
  padding: 20mm 18mm 18mm 22mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}}

.cover-top-meta {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid rgba(148, 163, 184, 0.25);
  padding-bottom: 4.5mm;
  font-family: 'Noto Sans Mono CJK SC', 'Consolas', monospace;
  font-size: 8.2pt;
  letter-spacing: 0.07em;
  color: #94A3B8;
}}

.cover-pill {{
  display: inline-block;
  background: {pill_bg};
  border: 1px solid {pill_border};
  color: {pill_color};
  padding: 2px 10px;
  border-radius: 3px;
  font-weight: 700;
  font-size: 7.8pt;
  white-space: nowrap;
}}

.cover-hero {{
  margin-top: 8mm;
}}

.cover-kicker {{
  font-family: 'Noto Sans Mono CJK SC', 'Consolas', monospace;
  font-size: 8.8pt;
  font-weight: 700;
  letter-spacing: 0.13em;
  color: {kicker_color};
  text-transform: uppercase;
  margin-bottom: 4.5mm;
}}

.cover-title {{
  font-size: 25.5pt;
  font-weight: 900;
  line-height: 1.24;
  color: #FFFFFF;
  margin: 0 0 5.5mm 0;
  letter-spacing: -0.01em;
}}

.cover-title .hl {{
  color: {hl_color};
}}

.cover-subtitle {{
  font-size: 11pt;
  line-height: 1.62;
  color: #CBD5E1;
  font-weight: 400;
  max-width: 162mm;
  margin: 0 0 9mm 0;
  border-left: 3.5px solid {sub_border};
  padding-left: 5mm;
}}

.cover-persona {{
  background: rgba(15, 23, 42, 0.78);
  border: 1px solid rgba(148, 163, 184, 0.28);
  border-radius: 5px;
  padding: 3.8mm 5mm;
  margin-bottom: 7mm;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 6mm;
}}

.cover-persona .lbl {{
  font-size: 7.4pt;
  color: #94A3B8;
  font-family: 'Noto Sans Mono CJK SC', monospace;
  letter-spacing: 0.08em;
}}

.cover-persona .val {{
  font-size: 9.2pt;
  font-weight: 700;
  color: #F8FAFC;
  margin-top: 0.8mm;
}}

.cover-pillars {{
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 4mm;
}}

.cover-pillar {{
  background: rgba(30, 41, 59, 0.72);
  border: 1px solid rgba(148, 163, 184, 0.22);
  border-top: 2.5px solid #1D4ED8;
  border-radius: 4px;
  padding: 3.8mm;
}}

.cover-pillar.amber {{ border-top-color: #D95D24; }}
.cover-pillar.teal {{ border-top-color: #14B8A6; }}
.cover-pillar.violet {{ border-top-color: #8B5CF6; }}

.cover-pillar .num {{
  font-family: 'Noto Sans Mono CJK SC', monospace;
  font-size: 7.3pt;
  color: #94A3B8;
  margin-bottom: 1.8mm;
}}

.cover-pillar .ttl {{
  font-size: 9.8pt;
  font-weight: 700;
  color: #FFFFFF;
  margin-bottom: 1.5mm;
}}

.cover-pillar .desc {{
  font-size: 7.9pt;
  color: #CBD5E1;
  line-height: 1.44;
}}

.cover-bottom {{
  border-top: 1px solid rgba(148, 163, 184, 0.25);
  padding-top: 5mm;
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
}}

.cover-stats {{
  display: flex;
  gap: 7.5mm;
}}

.cover-stat .v {{
  font-family: 'Noto Sans Mono CJK SC', monospace;
  font-size: 14.5pt;
  font-weight: 700;
  color: #FFFFFF;
}}

.cover-stat .l {{
  font-size: 7.4pt;
  color: #94A3B8;
}}

.cover-sign {{
  text-align: right;
  font-size: 7.9pt;
  color: #94A3B8;
  line-height: 1.52;
}}

/* ==================== RUNNING HEADER & FOOTER ==================== */
.page-header {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1.5px solid #0B132B;
  padding-bottom: 1.6mm;
  margin-bottom: 3mm;
  flex-shrink: 0;
}}

.ph-left {{
  font-family: 'Noto Sans Mono CJK SC', monospace;
  font-size: 7.3pt;
  font-weight: 700;
  color: #0B132B;
  letter-spacing: 0.06em;
}}

.ph-right {{
  font-size: 7.3pt;
  color: #64748B;
  font-weight: 600;
}}

.page-footer {{
  margin-top: auto;
  padding-top: 1.8mm;
  border-top: 0.8px solid #CBD5E1;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 7.2pt;
  color: #64748B;
  flex-shrink: 0;
}}

.pf-num {{
  font-family: 'Noto Sans Mono CJK SC', monospace;
  font-weight: 700;
  color: #0B132B;
  background: #F1F5F9;
  padding: 1px 7px;
  border-radius: 3px;
}}

/* ==================== HEADINGS & BANNERS ==================== */
.sec-banner {{
  background: {banner_grad};
  color: #FFFFFF;
  padding: 2.5mm 4.2mm;
  border-radius: 4px;
  margin-bottom: 2.8mm;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-shrink: 0;
}}

.sec-banner .kicker {{
  font-family: 'Noto Sans Mono CJK SC', monospace;
  font-size: 7pt;
  color: {kicker_color};
  letter-spacing: 0.08em;
  display: block;
}}

.sec-banner h1 {{
  font-size: 11.8pt;
  font-weight: 900;
  margin: 1px 0 0 0;
  letter-spacing: 0.01em;
  line-height: 1.24;
}}

.sec-banner .tag {{
  font-family: 'Noto Sans Mono CJK SC', monospace;
  font-size: 7.4pt;
  background: {tag_bg};
  color: #FFFFFF;
  padding: 2px 8px;
  border-radius: 3px;
  font-weight: 700;
  white-space: nowrap;
  margin-left: 3mm;
}}

h2 {{
  font-size: 9.7pt;
  font-weight: 800;
  color: #0B132B;
  margin: 2.2mm 0 1.4mm 0;
  padding-left: 2.4mm;
  border-left: 3.5px solid {h2_default};
  line-height: 1.26;
}}

h2.blue {{ border-left-color: #1D4ED8; }}
h2.teal {{ border-left-color: #0F766E; }}
h2.amber {{ border-left-color: #D95D24; }}
h2.violet {{ border-left-color: #6D28D9; }}

h3 {{
  font-size: 8.7pt;
  font-weight: 700;
  color: #162238;
  margin: 0.8mm 0 0.9mm 0;
}}

p {{
  margin: 0 0 1.6mm 0;
  text-align: justify;
}}

/* ==================== GRIDS & CARDS ==================== */
.grid-2 {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 3mm;
}}

.grid-3 {{
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 2.6mm;
}}

.grid-4 {{
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 2.4mm;
}}

.card {{
  background: #F8FAFC;
  border: 1px solid #E2E8F0;
  border-radius: 4px;
  padding: 2.2mm 2.8mm;
}}

.card-dark {{
  background: #0B132B;
  color: #FFFFFF;
  border-radius: 4px;
  padding: 2.6mm 3.6mm;
}}

.card-dark p {{ color: #CBD5E1; }}

.card-accent-us {{ border-top: 2.6px solid #1D4ED8; }}
.card-accent-cn {{ border-top: 2.6px solid #D95D24; }}
.card-accent-kr {{ border-top: 2.6px solid #0F766E; }}
.card-accent-eu {{ border-top: 2.6px solid #6D28D9; }}
.card-accent-navy {{ border-top: 2.6px solid #0B132B; }}

.kpi-box {{
  background: #F8FAFC;
  border: 1px solid #E2E8F0;
  border-left: 3.5px solid #1D4ED8;
  border-radius: 4px;
  padding: 2.2mm 2.8mm;
}}

.kpi-box.amber {{ border-left-color: #D95D24; }}
.kpi-box.teal {{ border-left-color: #0F766E; }}
.kpi-box.violet {{ border-left-color: #6D28D9; }}
.kpi-box.navy {{ border-left-color: #0B132B; }}

.kpi-val {{
  font-family: 'Noto Sans Mono CJK SC', monospace;
  font-size: 12.2pt;
  font-weight: 800;
  color: #0B132B;
  line-height: 1.18;
}}

.kpi-lbl {{
  font-size: 7.5pt;
  font-weight: 700;
  color: #475569;
  margin-top: 0.7mm;
}}

.kpi-sub {{
  font-size: 7pt;
  color: #64748B;
  margin-top: 0.5mm;
  line-height: 1.32;
}}

.thesis-box {{
  background: linear-gradient(90deg, #F8FAFC 0%, #EFF6FF 100%);
  border: 1px solid #BFDBFE;
  border-left: 4px solid #1D4ED8;
  border-radius: 4px;
  padding: 2.1mm 3.4mm;
  margin: 1.8mm 0;
  font-family: 'Noto Serif CJK SC', 'Songti SC', serif;
  font-size: 8.3pt;
  color: #0F172A;
  line-height: 1.46;
}}

.thesis-box.amber {{
  background: linear-gradient(90deg, #FFFBEB 0%, #FFF7ED 100%);
  border-color: #FED7AA;
  border-left-color: #D95D24;
}}

.thesis-box.violet {{
  background: linear-gradient(90deg, #F5F3FF 0%, #EFF6FF 100%);
  border-color: #DDD6FE;
  border-left-color: #6D28D9;
}}

.proj-card {{
  background: #FFFFFF;
  border: 1px solid #CBD5E1;
  border-radius: 5px;
  padding: 2.6mm 3.4mm;
  margin-bottom: 2.6mm;
}}

.proj-head {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid #E2E8F0;
  padding-bottom: 1.4mm;
  margin-bottom: 1.8mm;
}}

.proj-title {{
  font-size: 9.6pt;
  font-weight: 800;
  color: #0B132B;
}}

.proj-meta {{
  font-family: 'Noto Sans Mono CJK SC', monospace;
  font-size: 7.1pt;
  color: #475569;
  display: flex;
  gap: 2mm;
  align-items: center;
}}

.chart-wrap {{
  margin: 1.4mm 0 1.8mm 0;
}}

/* ==================== TABLES ==================== */
table {{
  width: 100%;
  border-collapse: collapse;
  font-size: 7.45pt;
  line-height: 1.33;
  margin: 1.2mm 0 1.8mm 0;
}}

thead th {{
  background: #0B132B;
  color: #FFFFFF;
  font-weight: 700;
  text-align: left;
  padding: 1.35mm 1.8mm;
  border: 0.5px solid #1E293B;
}}

tbody td {{
  padding: 1.15mm 1.75mm;
  border-bottom: 0.6px solid #E2E8F0;
  border-left: 0.5px solid #F1F5F9;
  border-right: 0.5px solid #F1F5F9;
  vertical-align: top;
}}

tbody tr:nth-child(even) {{
  background: #F8FAFC;
}}

table.compact {{
  font-size: 7.05pt;
  line-height: 1.27;
  margin: 0.9mm 0 1.3mm 0;
}}

table.compact thead th {{
  padding: 1.1mm 1.6mm;
}}

table.compact tbody td {{
  padding: 0.95mm 1.6mm;
}}

.badge {{
  display: inline-block;
  font-family: 'Noto Sans Mono CJK SC', monospace;
  font-size: 6.5pt;
  font-weight: 700;
  padding: 0.8px 4.5px;
  border-radius: 2.5px;
  color: #FFFFFF;
  vertical-align: middle;
}}

.b-us {{ background: #1D4ED8; }}
.b-cn {{ background: #D95D24; }}
.b-kr {{ background: #0F766E; }}
.b-eu {{ background: #6D28D9; }}
.b-navy {{ background: #0B132B; }}
.b-slate {{ background: #475569; }}
.b-green {{ background: #15803D; }}

ul.clean {{
  margin: 0.6mm 0 1.1mm 0;
  padding-left: 3.6mm;
}}

ul.clean li {{
  margin-bottom: 0.8mm;
}}

.toc-item {{
  display: flex;
  align-items: baseline;
  padding: 1.35mm 0;
  border-bottom: 1px dashed #CBD5E1;
}}

.toc-num {{
  font-family: 'Noto Sans Mono CJK SC', monospace;
  font-weight: 800;
  color: {toc_num};
  width: 12mm;
  flex-shrink: 0;
  font-size: 8.8pt;
}}

.toc-title {{
  font-weight: 700;
  color: #0B132B;
  font-size: 8.6pt;
}}

.toc-sub {{
  font-size: 7.2pt;
  color: #64748B;
  margin-top: 0.3mm;
}}

.toc-pg {{
  margin-left: auto;
  font-family: 'Noto Sans Mono CJK SC', monospace;
  font-weight: 700;
  color: #1D4ED8;
  font-size: 8.2pt;
  padding-left: 3mm;
  white-space: nowrap;
}}

.mono {{
  font-family: 'Noto Sans Mono CJK SC', 'Consolas', monospace;
}}

.small {{
  font-size: 7.3pt;
  color: #334155;
  line-height: 1.36;
}}

.bold {{ font-weight: 700; }}
"""
