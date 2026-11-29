# -*- coding: utf-8 -*-
"""Calibrated A4 Executive CSS — Obsidian Titanium & Forge Amber Theme."""

CSS = """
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
    --obsidian: #0B1120;
    --obsidian-mid: #162032;
    --titanium: #334155;
    --slate-muted: #64748B;
    --border: #E2E8F0;
    --paper: #FFFFFF;
    --surface: #F8FAFC;
    --surface-warm: #FFFBEB;
    --amber: #D97706;
    --amber-bright: #F59E0B;
    --amber-soft: #FEF3C7;
    --teal: #0F766E;
    --teal-bright: #14B8A6;
    --teal-soft: #CCFBF1;
    --indigo: #3730A3;
    --indigo-soft: #E0E7FF;
    --rose: #BE123C;
    --rose-soft: #FFE4E6;
}

html, body {
    width: 794px;
    background: #E2E8F0;
    font-family: "Noto Sans CJK SC", "WenQuanYi Zen Hei", -apple-system, BlinkMacSystemFont, sans-serif;
    color: #1E293B;
    font-size: 11px;
    line-height: 1.52;
}

.page {
    width: 794px;
    height: 1123px;
    background: var(--paper);
    position: relative;
    overflow: hidden;
    page-break-after: always;
    break-after: page;
    display: flex;
    flex-direction: column;
}

/* ===== COVER PAGE ===== */
.page-cover {
    background: linear-gradient(155deg, #070B14 0%, #0F172A 52%, #1E293B 100%);
    color: #F8FAFC;
    padding: 46px 48px 40px 48px;
    justify-content: space-between;
}

.cover-top-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid rgba(245, 158, 11, 0.35);
    padding-bottom: 14px;
}

.cover-tag {
    font-size: 10px;
    letter-spacing: 2.2px;
    text-transform: uppercase;
    color: var(--amber-bright);
    font-weight: 700;
}

.cover-edition {
    font-size: 10px;
    color: #94A3B8;
    letter-spacing: 0.8px;
}

.cover-hero {
    margin-top: 22px;
}

.cover-kicker {
    display: inline-block;
    background: rgba(245, 158, 11, 0.14);
    border: 1px solid rgba(245, 158, 11, 0.45);
    color: #FCD34D;
    font-size: 11px;
    font-weight: 700;
    padding: 4px 12px;
    border-radius: 999px;
    margin-bottom: 18px;
    letter-spacing: 0.5px;
}

.cover-title {
    font-family: "Noto Serif CJK SC", "Noto Sans CJK SC", serif;
    font-size: 32px;
    line-height: 1.28;
    font-weight: 700;
    color: #FFFFFF;
    margin-bottom: 14px;
    letter-spacing: -0.3px;
}

.cover-title .accent {
    color: var(--amber-bright);
}

.cover-subtitle {
    font-size: 14px;
    line-height: 1.6;
    color: #CBD5E1;
    max-width: 650px;
    font-weight: 400;
}

.cover-visual {
    margin: 18px 0;
    background: rgba(15, 23, 42, 0.65);
    border: 1px solid rgba(148, 163, 184, 0.22);
    border-radius: 12px;
    padding: 14px;
}

.cover-kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
    margin-top: 10px;
}

.cover-kpi {
    background: rgba(30, 41, 59, 0.82);
    border: 1px solid rgba(148, 163, 184, 0.2);
    border-top: 3px solid var(--amber-bright);
    border-radius: 8px;
    padding: 12px 12px 10px 12px;
}

.cover-kpi.teal {
    border-top-color: var(--teal-bright);
}

.cover-kpi-val {
    font-size: 20px;
    font-weight: 700;
    color: #FFFFFF;
    line-height: 1.15;
    margin-bottom: 4px;
}

.cover-kpi-label {
    font-size: 9.5px;
    color: #94A3B8;
    line-height: 1.35;
}

.cover-footer {
    border-top: 1px solid rgba(148, 163, 184, 0.22);
    padding-top: 14px;
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    font-size: 9.5px;
    color: #94A3B8;
}

/* ===== INNER PAGES HEADER & FOOTER ===== */
.page-header {
    height: 54px;
    padding: 0 38px;
    background: var(--obsidian);
    color: #FFFFFF;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 3px solid var(--amber);
    flex-shrink: 0;
}

.ph-left {
    display: flex;
    align-items: center;
    gap: 10px;
}

.ph-badge {
    background: var(--amber);
    color: #0B1120;
    font-size: 9.5px;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 4px;
    letter-spacing: 0.6px;
}

.ph-section {
    font-size: 11px;
    font-weight: 700;
    color: #F8FAFC;
    letter-spacing: 0.3px;
}

.ph-right {
    font-size: 9.5px;
    color: #94A3B8;
    letter-spacing: 0.4px;
}

.page-body {
    flex: 1;
    padding: 18px 38px 14px 38px;
    display: flex;
    flex-direction: column;
    gap: 11px;
    overflow: hidden;
}

.page-footer {
    height: 32px;
    padding: 0 38px;
    border-top: 1px solid var(--border);
    background: var(--surface);
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 8.8px;
    color: var(--slate-muted);
    flex-shrink: 0;
}

.pf-num {
    font-weight: 700;
    color: var(--obsidian);
}

/* ===== TYPOGRAPHY & HEADINGS ===== */
.h1-title {
    font-family: "Noto Serif CJK SC", "Noto Sans CJK SC", serif;
    font-size: 18.5px;
    font-weight: 700;
    color: var(--obsidian);
    line-height: 1.28;
    border-left: 4px solid var(--amber);
    padding-left: 10px;
    margin-bottom: 2px;
}

.h1-sub {
    font-size: 10.5px;
    color: var(--slate-muted);
    padding-left: 14px;
    margin-bottom: 2px;
}

.h2-title {
    font-size: 12.5px;
    font-weight: 700;
    color: var(--obsidian);
    margin-bottom: 5px;
    display: flex;
    align-items: center;
    gap: 6px;
}

.h2-dot {
    width: 7px;
    height: 7px;
    border-radius: 2px;
    background: var(--amber);
    display: inline-block;
    flex-shrink: 0;
}

.h2-dot.teal { background: var(--teal); }
.h2-dot.indigo { background: var(--indigo); }

p {
    font-size: 10.5px;
    line-height: 1.54;
    color: #334155;
}

strong {
    color: #0F172A;
    font-weight: 700;
}

/* ===== LAYOUT GRIDS ===== */
.grid-2 {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
}

.grid-3 {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
}

.grid-4 {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 9px;
}

.grid-60-40 {
    display: grid;
    grid-template-columns: 1.45fr 1fr;
    gap: 12px;
}

.grid-40-60 {
    display: grid;
    grid-template-columns: 1fr 1.45fr;
    gap: 12px;
}

/* ===== CARDS & CALLOUTS ===== */
.card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 10px 12px;
}

.card-white {
    background: #FFFFFF;
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 10px 12px;
}

.card-dark {
    background: var(--obsidian);
    color: #E2E8F0;
    border-radius: 8px;
    padding: 11px 13px;
}

.card-dark p, .card-dark li, .card-dark ul.clean li {
    color: #E2E8F0;
}

.card-dark strong {
    color: #FCD34D;
}

.card-amber {
    background: var(--surface-warm);
    border: 1px solid #FDE68A;
    border-left: 4px solid var(--amber);
    border-radius: 7px;
    padding: 9px 12px;
}

.card-teal {
    background: #F0FDFA;
    border: 1px solid #99F6E4;
    border-left: 4px solid var(--teal);
    border-radius: 7px;
    padding: 9px 12px;
}

.kpi-box {
    background: var(--surface);
    border: 1px solid var(--border);
    border-top: 3px solid var(--obsidian);
    border-radius: 7px;
    padding: 9px 10px;
}

.kpi-box.amber { border-top-color: var(--amber); }
.kpi-box.teal { border-top-color: var(--teal); }
.kpi-box.indigo { border-top-color: var(--indigo); }

.kpi-val {
    font-size: 16.5px;
    font-weight: 700;
    color: var(--obsidian);
    line-height: 1.15;
}

.kpi-lbl {
    font-size: 9px;
    color: var(--slate-muted);
    margin-top: 3px;
    line-height: 1.3;
}

/* ===== CHART WRAPPER ===== */
.chart-box {
    background: #FFFFFF;
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 9px 11px 7px 11px;
}

.chart-title {
    font-size: 10.8px;
    font-weight: 700;
    color: var(--obsidian);
    margin-bottom: 4px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.chart-src {
    font-size: 8.5px;
    font-weight: 400;
    color: var(--slate-muted);
}

/* ===== TABLES ===== */
table {
    width: 100%;
    border-collapse: collapse;
    font-size: 9.6px;
    line-height: 1.4;
}

th {
    background: var(--obsidian);
    color: #F8FAFC;
    font-weight: 700;
    text-align: left;
    padding: 6px 7px;
    border-bottom: 2px solid var(--amber);
}

td {
    padding: 5.5px 7px;
    border-bottom: 1px solid var(--border);
    color: #334155;
    vertical-align: top;
}

tr:nth-child(even) td {
    background: #F8FAFC;
}

/* ===== LISTS & PILLS ===== */
ul.clean {
    list-style: none;
    padding-left: 0;
}

ul.clean li {
    position: relative;
    padding-left: 12px;
    margin-bottom: 4px;
    font-size: 10.1px;
    line-height: 1.46;
    color: #334155;
}

ul.clean li::before {
    content: "▸";
    position: absolute;
    left: 0;
    color: var(--amber);
    font-weight: 700;
}

.pill {
    display: inline-block;
    font-size: 8.5px;
    font-weight: 700;
    padding: 1.5px 6px;
    border-radius: 4px;
    margin-right: 3px;
}

.pill-amber { background: var(--amber-soft); color: #92400E; }
.pill-teal { background: var(--teal-soft); color: #115E59; }
.pill-indigo { background: var(--indigo-soft); color: #312E81; }
.pill-rose { background: var(--rose-soft); color: #9F1239; }
.pill-dark { background: #E2E8F0; color: #0F172A; }

.code-chip {
    font-family: "Noto Sans Mono CJK TC", monospace;
    font-size: 9px;
    background: #F1F5F9;
    border: 1px solid #CBD5E1;
    color: #0F172A;
    padding: 1px 4px;
    border-radius: 3px;
}

.step-badge {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 18px;
    height: 18px;
    border-radius: 50%;
    background: var(--obsidian);
    color: var(--amber-bright);
    font-size: 9.5px;
    font-weight: 700;
    margin-right: 5px;
    flex-shrink: 0;
}

.check-item {
    display: flex;
    align-items: flex-start;
    gap: 6px;
    font-size: 9.8px;
    line-height: 1.42;
    margin-bottom: 4.5px;
    color: #334155;
}

.check-box {
    width: 11px;
    height: 11px;
    border: 1.5px solid var(--amber);
    border-radius: 2px;
    margin-top: 2px;
    flex-shrink: 0;
}
"""
