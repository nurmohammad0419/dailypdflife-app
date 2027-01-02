#!/usr/bin/env python3
"""Copy the DailyPdfLife website into www/ for the Android app.

  python3 scripts/build_www.py <path-to-website-folder>

- big libraries are served from the app itself (works offline, opens faster)
- website ads are removed (AdSense is not allowed inside apps)
- app-shell.js is added to every page (saving, sharing, printing, scanner)
"""
import os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(ROOT, "site")
WWW = os.path.join(ROOT, "www")
VENDOR = os.path.join(ROOT, "web-extra", "vendor")

LOCAL = {
    "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js": "vendor/pdf.min.js",
    "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js": "vendor/pdf.worker.min.js",
    "https://unpkg.com/pdf-lib@1.17.1/dist/pdf-lib.min.js": "vendor/pdf-lib.min.js",
    "https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js": "vendor/qrcode.min.js",
    "https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js": "vendor/xlsx.full.min.js",
    "https://cdn.jsdelivr.net/npm/mammoth@1.13.0/mammoth.browser.min.js": "vendor/mammoth.browser.min.js",
    "https://cdn.jsdelivr.net/npm/heic2any@0.0.4/dist/heic2any.min.js": "vendor/heic2any.min.js",
    "https://cdn.jsdelivr.net/npm/@neslinesli93/qpdf-wasm@0.3.1/dist/": "vendor/qpdf/",
    "https://cdn.jsdelivr.net/npm/@mediapipe/face_detection@0.4.1646425229/": "vendor/face_detection/",
    "https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js": "vendor/jszip.min.js",
    "https://cdn.jsdelivr.net/npm/adhan@4.4.3/lib/bundles/adhan.umd.min.js": "vendor/adhan.umd.min.js",
}
ADS = re.compile(r'\s*<script async src="https://pagead2\.googlesyndication\.com[^>]*>\s*</script>', re.S)
# tools that stay on the website only: the AI picture maker needs an in-app way to report
# pictures (Google Play's AI-generated content policy), which the app does not have yet
WEB_ONLY = {"ai-image"}
SKIP = {"404.html", "ads.txt", "ads.js", "robots.txt", "sitemap.xml", "_headers", "_redirects"}

if os.path.exists(WWW):
    shutil.rmtree(WWW)
os.makedirs(WWW)
for f in os.listdir(SITE):
    src = os.path.join(SITE, f)
    if f[:-5] in WEB_ONLY and f.endswith(".html"):
        continue
    if os.path.isdir(src) or f in SKIP or f.lower().startswith("readme") or re.match(r"^(bn|ar|hi|ur)(\.html$|-)", f):
        continue
    shutil.copy2(src, os.path.join(WWW, f))
shutil.copytree(VENDOR, os.path.join(WWW, "vendor"))
# libraries the site serves itself (Bijoy, Avro, JsBarcode, lamejs, PptxGenJS)
for sub in ("lib", "fonts"):
    if os.path.isdir(os.path.join(SITE, sub)):
        shutil.copytree(os.path.join(SITE, sub), os.path.join(WWW, sub))
shutil.copy2(os.path.join(ROOT, "web-extra", "app-shell.js"), os.path.join(WWW, "app-shell.js"))

pages = 0
for f in os.listdir(WWW):
    if not f.endswith((".html", ".js")):
        continue
    p = os.path.join(WWW, f)
    s = open(p, encoding="utf-8").read()
    o = s
    for k, v in LOCAL.items():
        s = s.replace(k, v)
    # web-only tools: drop them from the menu (nav.js) and the home page cards
    for w in WEB_ONLY:
        if f == "nav.js":
            s = re.sub(r'\n\s*\["[^"\n]*", "' + w + r'\.html"[^\n]*\],?', "", s)
        if f == "sw.js":
            s = re.sub(r'"' + w + r'(\.html)?",\s*', "", s)
        if f.endswith(".html"):
            s = re.sub(r'\s*<a class="tcard" href="' + w + r'(\.html)?"[^>]*>.*?</a>', "", s, flags=re.S)
            s = re.sub(r'<a href="' + w + r'(\.html)?">([^<]*)</a>', r"\2", s)
    if f == "index.html" and WEB_ONLY:
        # fix the tool counts on the home page after removing web-only tools
        def recount(m):
            return re.sub(r"<span>\d+</span>", "<span>%d</span>" % m.group(2).count('class="tcard"'), m.group(1), count=1) + m.group(2)
        s = re.sub(r'(<section class="tsec"[^>]*>\s*<h2>.*?<span>\d+</span></h2>)(.*?</section>)', recount, s, flags=re.S)
        tabs = {}
        for m in re.finditer(r'<section class="tsec"[^>]*data-tab="([a-z]+)"[^>]*>(.*?)</section>', s, re.S):
            tabs[m.group(1)] = tabs.get(m.group(1), 0) + m.group(2).count('class="tcard"')
        for tab, n in tabs.items():
            s = re.sub(r'(<a class="hub" href="#' + tab + r'".*?<em><span>)\d+(</span>)', lambda m: m.group(1) + str(n) + m.group(2), s, count=1, flags=re.S)
        total = s.count('class="tcard"')
        s = re.sub(r"\b\d\d free (online )?tools", lambda m: "%d free %stools" % (total, m.group(1) or ""), s)
        s = re.sub(r"<b>\d\d</b>tools", "<b>%d</b>tools" % total, s)
    if f.endswith(".html"):
        s = ADS.sub("", s)
        # the website links to clean addresses (/merge-pdf); inside the app the files keep .html
        s = re.sub(r'href=(["\'])/(#[^"\']*)?\1', lambda m: f'href={m.group(1)}index.html{m.group(2) or ""}{m.group(1)}', s)
        s = re.sub(r'href=(["\'])([a-z0-9-]+)(#[^"\']*)?\1',
                   lambda m: f'href={m.group(1)}{m.group(2)}.html{m.group(3) or ""}{m.group(1)}' if os.path.exists(os.path.join(WWW, m.group(2) + ".html")) else m.group(0), s)
        if "app-shell.js" not in s:
            s = s.replace('<script src="lang.js"></script>', '<script src="lang.js"></script>\n<script src="app-shell.js"></script>', 1)
        pages += 1
    if s != o:
        open(p, "w", encoding="utf-8").write(s)
left = [f for f in os.listdir(WWW) if f.endswith(".html") and "googlesyndication" in open(os.path.join(WWW, f), encoding="utf-8").read()]
print(f"www ready: {pages} pages, ads left in: {left or 'none'}")
