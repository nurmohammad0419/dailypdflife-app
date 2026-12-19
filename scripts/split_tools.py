"""One-time change (Dec 19, 2026): give each tool that used to share a page its own page.

merge-and-jpg -> merge-pdf, jpg-to-pdf          split-and-compress -> split-pdf, compress-pdf
image-tools   -> compress-image, resize-image, convert-image
more-tools    -> rotate-pdf, add-page-numbers, watermark-pdf
remove-pages  -> also extract-pages
The old addresses are sent to the new pages by site/_redirects (and nav.js for the old #part).
Run once: python3 scripts/split_tools.py site
"""
import os, re, sys
S = sys.argv[1]
SPLIT = {
    "merge-and-jpg.html": [("merge", "merge-pdf.html"), ("jpg", "jpg-to-pdf.html")],
    "split-and-compress.html": [("split", "split-pdf.html"), ("compress", "compress-pdf.html")],
    "image-tools.html": [("compress", "compress-image.html"), ("resize", "resize-image.html"), ("convert", "convert-image.html")],
    "more-tools.html": [("rotate", "rotate-pdf.html"), ("numbers", "add-page-numbers.html"), ("watermark", "watermark-pdf.html")],
}
def boxes(body):
    """the top-level <div class="box ..." id="..."> blocks, as (id, start, end)"""
    out = []
    for m in re.finditer(r'<div class="box[^"]*" id="([a-z]+)">', body):
        depth, i = 0, m.start()
        for t in re.finditer(r"<(/?)div\b", body[m.start():]):
            depth += -1 if t.group(1) else 1
            if depth == 0:
                out.append((m.group(1), m.start(), m.start() + t.end() + body[m.start() + t.end():].index(">") + 1)); break
    return out
for old, parts in SPLIT.items():
    t = open(os.path.join(S, old), encoding="utf-8").read()
    bi = t.index("<body")
    bx = boxes(t[bi:])
    assert [b[0] for b in bx] == [p[0] for p in parts], (old, bx)
    for keep, new in parts:
        body = t[bi:]
        for bid, a, b in reversed(bx):
            if bid != keep: body = body[:a] + body[b:].lstrip("\n") if False else body[:a] + body[b:]
        page = t[:bi] + body
        page = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n', "", page)
        page = re.sub(r'<script type="application/ld\+json" data-dpl="seo">.*?</script>\n?', "", page, flags=re.S)
        open(os.path.join(S, new), "w", encoding="utf-8").write(page)
        print("made", new, "from", old)
# Extract pages: the Remove pages tool, opened in Extract mode
t = open(os.path.join(S, "remove-pages.html"), encoding="utf-8").read()
a = 'mode = location.hash === "#extract" ? "ex" : "rm"'
b = 'window.addEventListener("hashchange", () => setMode(location.hash === "#extract" ? "ex" : "rm"));'
assert a in t and b in t
t = t.replace(a, 'mode = location.hash === "#remove" ? "rm" : "ex"').replace(b, 'window.addEventListener("hashchange", () => setMode(location.hash === "#remove" ? "rm" : "ex"));')
t = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n', "", t)
t = re.sub(r'<script type="application/ld\+json" data-dpl="seo">.*?</script>\n?', "", t, flags=re.S)
open(os.path.join(S, "extract-pages.html"), "w", encoding="utf-8").write(t)
print("made extract-pages.html from remove-pages.html")
# remove the old pages and their language copies
for old in SPLIT:
    for pre in ["", "bn-", "ar-", "hi-", "ur-"]:
        p = os.path.join(S, pre + old)
        if os.path.exists(p): os.remove(p)
