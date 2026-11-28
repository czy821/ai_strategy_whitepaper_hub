# -*- coding: utf-8 -*-
"""
CSS Design System for the 2026-2035 Physical AI & World Models Strategy Whitepaper (Zero-Overflow Calibrated).
Aesthetic: Obsidian Titanium & Forge Amber (#0B132B, #1D4ED8, #D95D24, #0F766E, #6D28D9).
Strict A4 pagination (210mm x 297mm).
"""

CSS = """
@page {
  size: A4 portrait;
  margin: 0;
}

* {
  box-sizing: border-box;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}

html, body {
  margin: 0;
  padding: 0;
  background: #FFFFFF;
  font-family: 'Noto Sans CJK SC', 'Noto Sans', 'PingFang SC', 'Microsoft YaHei', 'SimHei', sans-serif;
  color: #1E293B;
  font-size: 8.95pt;
  line-height: 1.52;
}

.page {
  width: 210mm;
  height: 297mm;
  position: relative;
  overflow: hidden;
  page-break-after: always;
  break-after: page;
  background: #FFFFFF;
  padding: 11.5mm 13mm 10.5mm 13mm;
  display: flex;
  flex-direction: column;
}

.page:last-child {
  page-break-after: auto;
  break-after: auto;
}

/* ==================== COVER PAGE ==================== */
.cover-page {
  padding: 0;
  background: #0B132B;
  color: #FFFFFF;
}

.cover-grid-bg {
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(rgba(148, 163, 184, 0.08) 1px, transparent 1px),
    linear-gradient(90deg, rgba(148, 163, 184, 0.08) 1px, transparent 1px);
  background-size: 14mm 14mm;
  pointer-events: none;
}

.cover-accent-stripe {
  position: absolute;
  left: 0;
  top: 0;
  bottom: 0;
  width: 6mm;
  background: linear-gradient(180deg, #1D4ED8 0%, #0EA5E9 52%, #D95D24 100%);
}

.cover-glow {
  position: absolute;
  right: -35mm;
  top: -25mm;
  width: 145mm;
  height: 145mm;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(29, 78, 216, 0.34) 0%, rgba(11, 19, 43, 0) 70%);
}

.cover-glow-2 {
  position: absolute;
  left: 20mm;
  bottom: 35mm;
  width: 110mm;
  height: 110mm;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(217, 93, 36, 0.22) 0%, rgba(11, 19, 43, 0) 70%);
}

.cover-inner {
  position: relative;
  z-index: 2;
  height: 100%;
  padding: 22mm 18mm 18mm 22mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.cover-top-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid rgba(148, 163, 184, 0.25);
  padding-bottom: 5mm;
  font-family: 'Noto Sans Mono CJK SC', 'Consolas', 'Microsoft YaHei', monospace;
  font-size: 8.5pt;
  letter-spacing: 0.08em;
  color: #94A3B8;
}

.cover-pill {
  display: inline-block;
  background: rgba(217, 93, 36, 0.18);
  border: 1px solid #D95D24;
  color: #FDBA74;
  padding: 2px 10px;
  border-radius: 3px;
  font-weight: 700;
  font-size: 7.8pt;
  white-space: nowrap;
}

.cover-hero {
  margin-top: 10mm;
}

.cover-kicker {
  font-family: 'Noto Sans Mono CJK SC', 'Consolas', 'Microsoft YaHei', monospace;
  font-size: 9pt;
  font-weight: 700;
  letter-spacing: 0.14em;
  color: #38BDF8;
  text-transform: uppercase;
  margin-bottom: 5mm;
}

.cover-title {
  font-size: 26pt;
  font-weight: 900;
  line-height: 1.24;
  color: #FFFFFF;
  margin: 0 0 6mm 0;
  letter-spacing: -0.01em;
}

.cover-title .hl {
  color: #F59E0B;
}

.cover-subtitle {
  font-size: 11.2pt;
  line-height: 1.62;
  color: #CBD5E1;
  font-weight: 400;
  max-width: 162mm;
  margin: 0 0 9mm 0;
  border-left: 3px solid #D95D24;
  padding-left: 5mm;
  text-align: left;
}

.cover-pillars {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 4mm;
  margin-top: 6mm;
}

.cover-pillar {
  background: rgba(30, 41, 59, 0.72);
  border: 1px solid rgba(148, 163, 184, 0.22);
  border-top: 2.5px solid #1D4ED8;
  border-radius: 4px;
  padding: 4mm;
}

.cover-pillar.amber { border-top-color: #D95D24; }
.cover-pillar.teal { border-top-color: #14B8A6; }

.cover-pillar .num {
  font-family: 'Noto Sans Mono CJK SC', 'Consolas', 'Microsoft YaHei', monospace;
  font-size: 7.5pt;
  color: #94A3B8;
  margin-bottom: 2mm;
}

.cover-pillar .ttl {
  font-size: 10pt;
  font-weight: 700;
  color: #FFFFFF;
  margin-bottom: 1.5mm;
}

.cover-pillar .desc {
  font-size: 8pt;
  color: #CBD5E1;
  line-height: 1.45;
}

.cover-bottom {
  border-top: 1px solid rgba(148, 163, 184, 0.25);
  padding-top: 5mm;
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
}

.cover-stats {
  display: flex;
  gap: 8mm;
}

.cover-stat .v {
  font-family: 'Noto Sans Mono CJK SC', 'Consolas', 'Microsoft YaHei', monospace;
  font-size: 15pt;
  font-weight: 700;
  color: #FFFFFF;
}

.cover-stat .l {
  font-size: 7.5pt;
  color: #94A3B8;
}

.cover-sign {
  text-align: right;
  font-size: 8pt;
  color: #94A3B8;
  line-height: 1.5;
}

/* ==================== RUNNING HEADER & FOOTER ==================== */
.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1.5px solid #0B132B;
  padding-bottom: 1.8mm;
  margin-bottom: 3.2mm;
  flex-shrink: 0;
}

.ph-left {
  font-family: 'Noto Sans Mono CJK SC', 'Consolas', 'Microsoft YaHei', monospace;
  font-size: 7.4pt;
  font-weight: 700;
  color: #0B132B;
  letter-spacing: 0.06em;
}

.ph-right {
  font-size: 7.4pt;
  color: #64748B;
  font-weight: 600;
}

.page-footer {
  margin-top: auto;
  padding-top: 2mm;
  border-top: 0.8px solid #CBD5E1;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 7.3pt;
  color: #64748B;
  flex-shrink: 0;
}

.pf-num {
  font-family: 'Noto Sans Mono CJK SC', 'Consolas', 'Microsoft YaHei', monospace;
  font-weight: 700;
  color: #0B132B;
  background: #F1F5F9;
  padding: 1px 7px;
  border-radius: 3px;
}

/* ==================== HEADINGS & CHAPTER BANNERS ==================== */
.sec-banner {
  background: linear-gradient(90deg, #0B132B 0%, #162238 78%, #1D4ED8 100%);
  color: #FFFFFF;
  padding: 2.6mm 4.5mm;
  border-radius: 4px;
  margin-bottom: 2.8mm;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-shrink: 0;
}

.sec-banner .kicker {
  font-family: 'Noto Sans Mono CJK SC', 'Consolas', 'Microsoft YaHei', monospace;
  font-size: 7.1pt;
  color: #38BDF8;
  letter-spacing: 0.09em;
  display: block;
}

.sec-banner h1 {
  font-size: 12pt;
  font-weight: 900;
  margin: 1px 0 0 0;
  letter-spacing: 0.01em;
  line-height: 1.25;
}

.sec-banner .tag {
  font-family: 'Noto Sans Mono CJK SC', 'Consolas', 'Microsoft YaHei', monospace;
  font-size: 7.6pt;
  background: rgba(217, 93, 36, 0.92);
  color: #FFFFFF;
  padding: 2px 8px;
  border-radius: 3px;
  font-weight: 700;
  white-space: nowrap;
  margin-left: 3mm;
}

h2 {
  font-size: 10.1pt;
  font-weight: 800;
  color: #0B132B;
  margin: 2.8mm 0 1.8mm 0;
  padding-left: 2.5mm;
  border-left: 3.5px solid #D95D24;
  line-height: 1.28;
}

h2.blue { border-left-color: #1D4ED8; }
h2.teal { border-left-color: #0F766E; }
h2.purple { border-left-color: #6D28D9; }

h3 {
  font-size: 9pt;
  font-weight: 700;
  color: #162238;
  margin: 1mm 0 1.1mm 0;
}

p {
  margin: 0 0 2.2mm 0;
  text-align: justify;
}

/* ==================== LAYOUTS & CARDS ==================== */
.grid-2 {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 3.2mm;
}

.grid-3 {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 2.8mm;
}

.grid-4 {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 2.6mm;
}

.card {
  background: #F8FAFC;
  border: 1px solid #E2E8F0;
  border-radius: 4px;
  padding: 2.8mm 3.2mm;
}

.card-dark {
  background: #0B132B;
  color: #FFFFFF;
  border-radius: 4px;
  padding: 3mm 3.8mm;
}

.card-dark p { color: #CBD5E1; }

.card-accent-us { border-top: 2.8px solid #1D4ED8; }
.card-accent-cn { border-top: 2.8px solid #D95D24; }
.card-accent-kr { border-top: 2.8px solid #0F766E; }
.card-accent-eu { border-top: 2.8px solid #6D28D9; }
.card-accent-navy { border-top: 2.8px solid #0B132B; }

.kpi-box {
  background: #F8FAFC;
  border: 1px solid #E2E8F0;
  border-left: 3.5px solid #1D4ED8;
  border-radius: 4px;
  padding: 2.3mm 2.8mm;
}

.kpi-box.amber { border-left-color: #D95D24; }
.kpi-box.teal { border-left-color: #0F766E; }
.kpi-box.navy { border-left-color: #0B132B; }

.kpi-val {
  font-family: 'Noto Sans Mono CJK SC', 'Consolas', 'Microsoft YaHei', monospace;
  font-size: 12.2pt;
  font-weight: 800;
  color: #0B132B;
  line-height: 1.2;
}

.kpi-lbl {
  font-size: 7.7pt;
  font-weight: 700;
  color: #475569;
  margin-top: 0.8mm;
}

.kpi-sub {
  font-size: 7.1pt;
  color: #64748B;
  margin-top: 0.6mm;
  line-height: 1.35;
}

.thesis-box {
  background: linear-gradient(90deg, #F8FAFC 0%, #EFF6FF 100%);
  border: 1px solid #BFDBFE;
  border-left: 4px solid #1D4ED8;
  border-radius: 4px;
  padding: 2.2mm 3.4mm;
  margin: 1.8mm 0;
  font-family: 'Noto Serif CJK SC', 'Songti SC', 'SimSun', serif;
  font-size: 8.4pt;
  color: #0F172A;
  line-height: 1.46;
}

.thesis-box.amber {
  background: linear-gradient(90deg, #FFFBEB 0%, #FFF7ED 100%);
  border-color: #FED7AA;
  border-left-color: #D95D24;
}

.chart-wrap {
  margin: 2.2mm 0 2.6mm 0;
}

/* ==================== TABLES ==================== */
table {
  width: 100%;
  border-collapse: collapse;
  font-size: 7.8pt;
  line-height: 1.38;
  margin: 1.5mm 0 2.2mm 0;
}

thead th {
  background: #0B132B;
  color: #FFFFFF;
  font-weight: 700;
  text-align: left;
  padding: 1.7mm 2.1mm;
  border: 0.5px solid #1E293B;
}

tbody td {
  padding: 1.5mm 2mm;
  border-bottom: 0.6px solid #E2E8F0;
  border-left: 0.5px solid #F1F5F9;
  border-right: 0.5px solid #F1F5F9;
  vertical-align: top;
}

tbody tr:nth-child(even) {
  background: #F8FAFC;
}

table.compact {
  font-size: 7.45pt;
  line-height: 1.34;
  margin: 1.3mm 0 1.8mm 0;
}

table.compact thead th {
  padding: 1.45mm 1.8mm;
}

table.compact tbody td {
  padding: 1.3mm 1.75mm;
}

.badge {
  display: inline-block;
  font-family: 'Noto Sans Mono CJK SC', 'Consolas', 'Microsoft YaHei', monospace;
  font-size: 6.6pt;
  font-weight: 700;
  padding: 0.8px 4.5px;
  border-radius: 2.5px;
  color: #FFFFFF;
  vertical-align: middle;
}

.b-us { background: #1D4ED8; }
.b-cn { background: #D95D24; }
.b-kr { background: #0F766E; }
.b-eu { background: #6D28D9; }
.b-navy { background: #0B132B; }
.b-slate { background: #475569; }

ul.clean {
  margin: 0.7mm 0 1.2mm 0;
  padding-left: 3.8mm;
}

ul.clean li {
  margin-bottom: 0.8mm;
}

.toc-item {
  display: flex;
  align-items: baseline;
  padding: 2.6mm 0;
  border-bottom: 1px dashed #CBD5E1;
}

.toc-num {
  font-family: 'Noto Sans Mono CJK SC', 'Consolas', 'Microsoft YaHei', monospace;
  font-weight: 800;
  color: #D95D24;
  width: 12mm;
  flex-shrink: 0;
  font-size: 9.5pt;
}

.toc-title {
  font-weight: 700;
  color: #0B132B;
  font-size: 9.2pt;
}

.toc-sub {
  font-size: 7.6pt;
  color: #64748B;
  margin-top: 0.5mm;
}

.toc-pg {
  margin-left: auto;
  font-family: 'Noto Sans Mono CJK SC', 'Consolas', 'Microsoft YaHei', monospace;
  font-weight: 700;
  color: #1D4ED8;
  font-size: 8.6pt;
  padding-left: 4mm;
  white-space: nowrap;
}

.mono {
  font-family: 'Noto Sans Mono CJK SC', 'Consolas', 'Microsoft YaHei', monospace;
}

.small {
  font-size: 7.7pt;
  color: #334155;
  line-height: 1.42;
}

.bold { font-weight: 700; }
.text-us { color: #1D4ED8; font-weight: 700; }
.text-cn { color: #D95D24; font-weight: 700; }
.text-kr { color: #0F766E; font-weight: 700; }
.text-eu { color: #6D28D9; font-weight: 700; }
"""
