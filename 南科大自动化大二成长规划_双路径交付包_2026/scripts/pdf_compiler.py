# -*- coding: utf-8 -*-
"""
Headless Chrome PDF compiler with strict DOM zero-overflow audit.
"""
import json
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


def find_chrome() -> str:
    for cmd in ("google-chrome", "chromium", "chromium-browser"):
        if found := shutil.which(cmd):
            return found
    for p in ("/usr/bin/google-chrome", "/usr/bin/chromium"):
        if Path(p).exists():
            return p
    raise FileNotFoundError("Chrome/Chromium executable not found.")


def compile_html_to_pdf(html: str, out_html: Path, out_pdf: Path, profile_name: str) -> list[dict]:
    out_html.parent.mkdir(parents=True, exist_ok=True)
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    out_html.write_text(html, encoding="utf-8")
    print(f"[OK] Wrote HTML ({len(html):,} bytes) -> {out_html}")

    chrome = find_chrome()
    prof = out_html.parent / f"_chrome_{profile_name}"
    prof.mkdir(parents=True, exist_ok=True)
    flags = [
        chrome,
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
            raise RuntimeError(f"Chrome print-to-pdf failed (rc={pdf_res.returncode}): {pdf_res.stderr[:400]}")
        print(f"[OK] Generated PDF -> {out_pdf} ({out_pdf.stat().st_size:,} bytes)")
        if has_overflow:
            print("[WARN] Overflow detected! Please tighten spacing on overflowing pages.")
        return report
    finally:
        shutil.rmtree(prof, ignore_errors=True)
