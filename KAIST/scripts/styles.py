# -*- coding: utf-8 -*-
"""
Calibrated A4 Executive CSS ("Obsidian Titanium & Forge Amber")
Zero-overflow 16-page A4 print layout for SUSTech AI Strategy & KAIST Whitepaper.
"""

def get_css() -> str:
    return """
@page {
  size: A4 portrait;
  margin: 0;
}

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}

:root {
  --obs-dark: #0B1120;
  --obs-navy: #111A2E;
  --obs-slate: #1E293B;
  --obs-muted: #475569;
  --obs-light: #F8FAFC;
  --obs-card: #FFFFFF;
  --obs-border: #CBD5E1;
  --amber-gold: #D97706;
  --amber-bright: #F59E0B;
  --amber-soft: #FEF3C7;
  --cyan-tech: #0284C7;
  --cyan-soft: #E0F2FE;
  --emerald-ok: #059669;
  --emerald-soft: #D1FAE5;
  --kaist-blue: #004191;
  --kaist-soft: #EFF6FF;
  --sustech-teal: #0F766E;
  --rose-alert: #E11D48;
}

html, body {
  width: 210mm;
  background: #0B1120;
  font-family: "Noto Sans CJK SC", "WenQuanYi Zen Hei", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  color: #0F172A;
  font-size: 8.6pt;
  line-height: 1.38;
}

.page {
  width: 210mm;
  height: 297mm;
  position: relative;
  overflow: hidden;
  background: #F8FAFC;
  page-break-after: always;
  break-after: page;
  padding: 11mm 13mm 11mm 13mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

/* Cover Page Special Styling */
.page.cover-page {
  background: linear-gradient(150deg, #070B14 0%, #0F172A 48%, #152238 100%);
  color: #F8FAFC;
  padding: 14mm 15mm 12mm 15mm;
}

.cover-top-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1.5px solid rgba(245, 158, 11, 0.45);
  padding-bottom: 8px;
  margin-bottom: 14px;
}

.cover-badge {
  display: inline-block;
  background: rgba(245, 158, 11, 0.16);
  border: 1px solid #F59E0B;
  color: #FCD34D;
  font-size: 7.5pt;
  font-weight: 700;
  padding: 3px 9px;
  border-radius: 4px;
  letter-spacing: 0.6px;
}

.cover-hero {
  margin-top: 6px;
  margin-bottom: 14px;
}

.cover-eyebrow {
  color: #38BDF8;
  font-size: 9pt;
  font-weight: 700;
  letter-spacing: 1.2px;
  text-transform: uppercase;
  margin-bottom: 6px;
}

.cover-title {
  font-size: 20.5pt;
  font-weight: 800;
  line-height: 1.24;
  color: #FFFFFF;
  margin-bottom: 8px;
  letter-spacing: -0.2px;
}

.cover-title .amber-hl {
  color: #FBBF24;
}

.cover-subtitle {
  font-size: 10.5pt;
  font-weight: 500;
  color: #CBD5E1;
  line-height: 1.42;
  border-left: 3.5px solid #F59E0B;
  padding-left: 10px;
  margin-bottom: 12px;
}

/* Standard Page Header & Footer */
.page-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  border-bottom: 2px solid #0F172A;
  padding-bottom: 5px;
  margin-bottom: 8px;
  flex-shrink: 0;
}

.header-left {
  display: flex;
  flex-direction: column;
}

.chapter-tag {
  font-size: 7pt;
  font-weight: 800;
  color: #D97706;
  letter-spacing: 0.9px;
  text-transform: uppercase;
}

.page-title {
  font-size: 13pt;
  font-weight: 800;
  color: #0B1120;
  line-height: 1.2;
}

.header-right {
  font-size: 7.2pt;
  color: #475569;
  text-align: right;
  font-weight: 600;
}

.page-body {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 7px;
  overflow: hidden;
}

.page-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-top: 1px solid #CBD5E1;
  padding-top: 4px;
  margin-top: 6px;
  font-size: 7pt;
  color: #64748B;
  flex-shrink: 0;
}

.page-num {
  font-weight: 800;
  color: #0F172A;
  background: #E2E8F0;
  padding: 1px 7px;
  border-radius: 3px;
}

/* Layout Grids & Cards */
.grid-2 {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
}

.grid-3 {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 7px;
}

.grid-4 {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 6px;
}

.grid-2-1 {
  display: grid;
  grid-template-columns: 1.35fr 1fr;
  gap: 8px;
}

.grid-1-2 {
  display: grid;
  grid-template-columns: 1fr 1.35fr;
  gap: 8px;
}

.card {
  background: #FFFFFF;
  border: 1px solid #CBD5E1;
  border-radius: 5px;
  padding: 7px 9px;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
}

.card.dark-card {
  background: #0F172A;
  border-color: #1E293B;
  color: #F8FAFC;
}

.card.kaist-card {
  background: #F8FAFF;
  border: 1.2px solid #1D4ED8;
  border-top: 3px solid #004191;
}

.card.amber-card {
  background: #FFFBEB;
  border: 1px solid #F59E0B;
  border-left: 3.5px solid #D97706;
}

.card.teal-card {
  background: #F0FDFA;
  border: 1px solid #14B8A6;
  border-left: 3.5px solid #0F766E;
}

.card-title {
  font-size: 9pt;
  font-weight: 800;
  color: #0F172A;
  margin-bottom: 4px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.dark-card .card-title {
  color: #FBBF24;
}

.kaist-card .card-title {
  color: #004191;
}

/* Badges & Pills */
.pill {
  display: inline-block;
  font-size: 6.6pt;
  font-weight: 700;
  padding: 1px 6px;
  border-radius: 3px;
  vertical-align: middle;
}

.pill-amber { background: #FEF3C7; color: #B45309; border: 1px solid #F59E0B; }
.pill-blue { background: #DBEAFE; color: #1E40AF; border: 1px solid #60A5FA; }
.pill-teal { background: #CCFBF1; color: #0F766E; border: 1px solid #2DD4BF; }
.pill-dark { background: #1E293B; color: #F8FAFC; }
.pill-rose { background: #FFE4E6; color: #BE123C; border: 1px solid #FDA4AF; }

/* Tables */
table.exec-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 7.5pt;
  background: #FFFFFF;
  border: 1px solid #CBD5E1;
}

table.exec-table th {
  background: #0F172A;
  color: #FFFFFF;
  font-weight: 700;
  text-align: left;
  padding: 4px 6px;
  border: 1px solid #1E293B;
  font-size: 7.4pt;
}

table.exec-table th.kaist-th {
  background: #004191;
}

table.exec-table td {
  padding: 3.8px 6px;
  border: 1px solid #CBD5E1;
  vertical-align: top;
  line-height: 1.32;
}

table.exec-table tr:nth-child(even) td {
  background: #F8FAFC;
}

/* Lists & Typography */
ul.tight-list {
  list-style: none;
  padding-left: 0;
}

ul.tight-list li {
  position: relative;
  padding-left: 10px;
  margin-bottom: 2.8px;
  font-size: 7.8pt;
  line-height: 1.34;
}

ul.tight-list li::before {
  content: "▸";
  position: absolute;
  left: 0;
  color: #D97706;
  font-weight: bold;
}

.kaist-card ul.tight-list li::before {
  color: #004191;
}

.kpi-num {
  font-size: 14pt;
  font-weight: 800;
  color: #D97706;
  line-height: 1.1;
}

.kpi-label {
  font-size: 7pt;
  color: #475569;
  font-weight: 600;
}

.svg-box {
  width: 100%;
  background: #FFFFFF;
  border: 1px solid #CBD5E1;
  border-radius: 5px;
  padding: 4px 6px;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.svg-caption {
  font-size: 6.8pt;
  color: #475569;
  margin-top: 2px;
  text-align: center;
  font-weight: 600;
}

.formula-inline {
  font-family: "Times New Roman", "Noto Serif CJK SC", serif;
  font-style: italic;
  background: #F1F5F9;
  padding: 0 4px;
  border-radius: 2px;
  font-weight: 600;
}
"""
