"""Put each page's main heading (the grey label, the H1 and the one-line description) into the HTML itself,
so search engines see it without running nav.js. nav.js uses this block when it is there.
A tool's own box heading that only repeats the tool name becomes an h2 (nav.js already hid it).
Run after scripts/guides/apply.py and before scripts/make_bn.py:  python3 scripts/static_h1.py site
"""
import json, os, re, subprocess, sys, html as H
SITE = sys.argv[1]
js = r"""
const fs=require('fs');const n=fs.readFileSync(process.argv[1],'utf8');const g=n.indexOf('var GROUPS = ');const e=n.indexOf('\n  ];',g);
process.stdout.write(JSON.stringify(eval(n.slice(g+13,e+4))));
"""
GROUPS = json.loads(subprocess.check_output(["node", "-e", js, os.path.join(SITE, "nav.js")]))
TOOLS = {}
for g, ts in GROUPS:
    for t in ts:
        TOOLS.setdefault(t[1].split("#")[0], (t[0], g, t[4]))
RX_OLD = re.compile(r'<div class="phead" data-static="">.*?</div>\n|<div class="phead" data-static>.*?</div>\n', re.S)
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
n = 0
for f in sorted(os.listdir(SITE)):
    if not f.endswith(".html") or re.match(r"^(bn|ar|hi|ur)(-|\.html)", f): continue
    p = os.path.join(SITE, f); t = open(p, encoding="utf-8").read()
    if "<body" not in t or '<script src="nav.js"></script>' not in t: continue
    t = RX_OLD.sub("", t)
    m = lambda name: (re.search(r'<meta name="%s" content="([^"]*)"' % name, t) or re.search(r'<meta content="([^"]*)" name="%s"' % name, t))
    h1m, cm, dm = m("dpl-h1"), m("dpl-crumb"), m("description")
    if f in TOOLS:
        name, group, desc = TOOLS[f]
        h1 = H.unescape(h1m.group(1)) if h1m else name
    elif h1m:
        h1, group, desc = H.unescape(h1m.group(1)), (H.unescape(cm.group(1)) if cm else "Calculators"), (H.unescape(dm.group(1)) if dm else "")
    else:
        continue
    block = ('<div class="phead" data-static><div class="crumb">%s</div><h1>%s</h1><p>%s</p></div>\n'
             % (H.escape(group, False), H.escape(h1, False), H.escape(desc, False)))
    # a box heading that only repeats the tool name becomes an h2
    want = norm(h1)
    def demote(mm):
        txt = norm(re.sub(r"<[^>]+>", "", mm.group(2)))
        if txt and (want in txt or txt in want):
            return mm.group(1) + '<h2 class="boxh">' + mm.group(2) + "</h2>"
        return mm.group(0)
    t = re.sub(r'(<div class="box[^"]*"[^>]*>\s*)<h1>(.*?)</h1>', demote, t, flags=re.S)
    t = re.sub(r"(<body[^>]*>\n?)", lambda mm: mm.group(1) + block, t, count=1)
    open(p, "w", encoding="utf-8").write(t); n += 1
print("main heading in the HTML of", n, "pages")
