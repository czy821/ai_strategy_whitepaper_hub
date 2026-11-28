# -*- coding: utf-8 -*-
"""
Cross-platform Headless Chrome/Edge PDF compiler with strict DOM zero-overflow audit
and PyMuPDF 150-DPI PNG preview rendering.
"""
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

AUDIT_SCRIPT = """
<script>
(function() {
  const pages = Array.from(document.querySelectorAll('.page'));
  const report = pages.map((el, idx) => ({
    page: idx + 1,
    clientHeight: el.clientHeight,
    scrollHeight: el.scrollHeight,
    overflowPx: el.scrollHeight - el.clientHeight
  }));
  const pre = document.createElement('pre');
  pre.id = 'page-audit-data';
  pre.style.display = 'none';
  pre.textContent = JSON.stringify(report);
  document.body.appendChild(pre);
})();
</script>
"""


def find_browser(explicit_path: str | None = None) -> str:
    candidates: list[str] = []
    if explicit_path:
        candidates.append(explicit_path)
    if env_path := os.environ.get("WHITEPAPER_CHROME_PATH"):
        candidates.append(env_path)
    for cmd in ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge"):
        if found := shutil.which(cmd):
            candidates.append(found)
    os_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        "/usr/bin/google-chrome",
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser",
    ]
    if local_app_data := os.environ.get("LOCALAPPDATA"):
        os_paths.append(str(Path(local_app_data) / "Google" / "Chrome" / "Application" / "chrome.exe"))
    candidates.extend(os_paths)
    for p in candidates:
        if p and Path(p).exists():
            return str(Path(p))
    raise FileNotFoundError("Chrome/Edge executable not found.")


def render_previews(pdf_path: Path, preview_dir: Path, dpi: int = 150) -> None:
    try:
        import pymupdf
    except ImportError:
        import fitz as pymupdf
    preview_dir.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(str(pdf_path))
    zoom = dpi / 72.0
    mat = pymupdf.Matrix(zoom, zoom)
    for idx, page in enumerate(doc):
        pix = page.get_pixmap(matrix=mat, alpha=False)
        pix.save(str(preview_dir / f"page_{idx + 1:02d}.png"))
    doc.close()
    print(f"[OK] Rendered {idx + 1} preview PNGs -> {preview_dir}")


def compile_html_to_pdf(
    html: str,
    out_html: Path,
    out_pdf: Path,
    profile_name: str,
    preview_dir: Path | None = None,
) -> list[dict]:
    out_html.parent.mkdir(parents=True, exist_ok=True)
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    out_html.write_text(html, encoding="utf-8")
    print(f"[OK] Wrote HTML ({len(html):,} bytes) -> {out_html}")

    browser = find_browser()
    prof = out_html.parent / f"_chrome_{profile_name}"
    prof.mkdir(parents=True, exist_ok=True)
    flags = [
        browser,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        f"--user-data-dir={prof.resolve()}",
        "--window-size=794,1123",
    ]
    try:
        dom = subprocess.run(
            [*flags, "--dump-dom", out_html.resolve().as_uri()],
            capture_output=True, text=True, encoding="utf-8", errors="replace", check=False
        )
        m = re.search(r'<pre id="page-audit-data"[^>]*>(.*?)</pre>', dom.stdout, re.DOTALL)
        if not m:
            raise RuntimeError(f"DOM audit failed (rc={dom.returncode}): {dom.stderr[:400]}")
        report = json.loads(m.group(1))
        has_overflow = False
        print(f"=== OVERFLOW AUDIT ({out_pdf.name}) ===")
        for item in report:
            ov = item["overflowPx"]
            st = "OK" if ov <= 1 else f"OVERFLOW +{ov}px!"
            if ov > 1:
                has_overflow = True
            print(f"  Page {item['page']:02d}: scroll={item['scrollHeight']} / client={item['clientHeight']} -> {st}")

        pdf_res = subprocess.run(
            [*flags, "--no-pdf-header-footer", f"--print-to-pdf={out_pdf.resolve()}", out_html.resolve().as_uri()],
            capture_output=True, text=True, encoding="utf-8", errors="replace", check=False
        )
        if pdf_res.returncode != 0 or not out_pdf.exists():
            raise RuntimeError(f"Print-to-PDF failed (rc={pdf_res.returncode}): {pdf_res.stderr[:400]}")
        print(f"[OK] Generated PDF -> {out_pdf} ({out_pdf.stat().st_size:,} bytes)")
        if has_overflow:
            print("[WARN] Overflow detected! Please tighten spacing on overflowing pages.")
        elif preview_dir is not None:
            render_previews(out_pdf, preview_dir)
        return report
    finally:
        shutil.rmtree(prof, ignore_errors=True)
