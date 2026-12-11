"""Search-engine work that runs after every rebuild.

1. Bangla addresses: for the home page and every tool page, write a Bangla copy
   (bn.html, bn-<tool>.html) whose words are already Bangla in the HTML, so Google
   can find the site from Bangla searches. lang.js keeps those pages in Bangla.
2. hreflang links between each English page and its Bangla copy.
3. Structured data on tool pages (WebApplication + breadcrumbs).
4. sitemap.xml listing both languages.

Run: python3 scripts/make_bn.py site
"""
import json, os, re, subprocess, sys, html as H
from bs4 import BeautifulSoup, NavigableString, Comment
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "guides"))
from bn_guides import G as BG

SITE = sys.argv[1]
BASE = "https://dailypdflife.com/"
TODAY = os.environ.get("DPL_DATE") or __import__("datetime").date.today().isoformat()

# ---- dictionaries from lang.js and tool list from nav.js ----
js = r"""
const fs=require('fs');const s=fs.readFileSync(process.argv[1],'utf8');
const pick=name=>{const i=s.indexOf('var '+name+' = {');let d=0,j=s.indexOf('{',i);for(let k=j;k<s.length;k++){if(s[k]==='{')d++;else if(s[k]==='}'){d--;if(!d)return s.slice(j,k+1);}}};
const BN=eval('('+pick('BN')+')'),BNX=eval('('+pick('BNX')+')');
const n=fs.readFileSync(process.argv[2],'utf8');const g=n.indexOf('var GROUPS = ');const e=n.indexOf('\n  ];',g);
const GROUPS=eval(n.slice(g+13,e+4));
process.stdout.write(JSON.stringify({BN,BNX,GROUPS}));
"""
data = json.loads(subprocess.check_output(["node", "-e", js, os.path.join(SITE, "lang.js"), os.path.join(SITE, "nav.js")]))
BN, BNX, GROUPS = data["BN"], data["BNX"], data["GROUPS"]
keys = sorted(BN, key=len, reverse=True)
RX = re.compile("|".join(re.escape(k) for k in keys))

def tr(s):
    if not s: return s
    k = s.strip()
    if k in BNX: return s.replace(k, BNX[k])
    return RX.sub(lambda m: BN[m.group(0)], s)

def bn_name(x):
    return BNX.get(x) or BN.get(x) or tr(x)

TOOLS = {}   # file -> (name, group, desc)
for g, ts in GROUPS:
    for t in ts:
        f = t[1].split("#")[0]
        TOOLS.setdefault(f, (t[0], g, t[4]))
BNFILES = set(TOOLS) | {"index.html"}

def bn_file(f): return "bn.html" if f == "index.html" else "bn-" + f
def clean(f): return "" if f == "index.html" else f[:-5]
def url(f): return BASE + clean(f)

CATS = {"PDF tools": "BusinessApplication", "Convert": "BusinessApplication", "Photo tools": "MultimediaApplication",
        "Document makers": "BusinessApplication", "Daily tools": "UtilitiesApplication", "Calculators": "UtilitiesApplication"}

def app_ld(f, name, group, desc, lang):
    u = url(bn_file(f)) if lang == "bn" else url(f)
    home = BASE + ("bn" if lang == "bn" else "")
    return [{
        "@context": "https://schema.org", "@type": "WebApplication",
        "name": name, "url": u, "description": desc,
        "applicationCategory": CATS.get(group, "UtilitiesApplication"),
        "operatingSystem": "Any (web browser), Android",
        "browserRequirements": "Requires JavaScript",
        "inLanguage": ["en", "bn"],
        "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": "DailyPdfLife", "url": BASE}
    }, {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "DailyPdfLife", "item": home},
            {"@type": "ListItem", "position": 2, "name": bn_name(group) if lang == "bn" else group, "item": home},
            {"@type": "ListItem", "position": 3, "name": name, "item": u}]
    }]

HOME_LD = [{
    "@context": "https://schema.org", "@type": "WebSite", "name": "DailyPdfLife", "alternateName": "Daily PDF Life",
    "url": BASE, "inLanguage": ["en", "bn"]
}, {
    "@context": "https://schema.org", "@type": "Organization", "name": "DailyPdfLife", "url": BASE,
    "logo": BASE + "icon-512.png", "email": "contact@dailypdflife.com"
}]

def ld_tag(objs):
    return '<script type="application/ld+json" data-dpl="seo">' + json.dumps(objs, ensure_ascii=False) + "</script>"

def head_links(f):
    return ('<link rel="alternate" hreflang="en" href="%s">\n<link rel="alternate" hreflang="bn" href="%s">\n'
            '<link rel="alternate" hreflang="x-default" href="%s">\n') % (url(f), url(bn_file(f)), url(f))

def strip_seo(t):
    t = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n', "", t)
    t = re.sub(r'<script type="application/ld\+json" data-dpl="seo">.*?</script>\n?', "", t, flags=re.S)
    return t

# ---- 1. English pages: hreflang + structured data ----
for f in sorted(BNFILES):
    p = os.path.join(SITE, f)
    if not os.path.exists(p): continue
    t = strip_seo(open(p, encoding="utf-8").read())
    if f == "index.html": extra = ld_tag(HOME_LD)
    else:
        n, g, d = TOOLS[f]; extra = ld_tag(app_ld(f, n, g, d, "en"))
    t = re.sub(r'<link rel="preload" href="fonts/[^"]*"[^>]*>\n', "", t)
    pre = '<link rel="preload" href="fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>\n'
    t = t.replace("</head>", pre + head_links(f) + extra + "\n</head>", 1)
    open(p, "w", encoding="utf-8").write(t)

# ---- 2. Bangla copies ----
SKIP_TAGS = {"script", "style", "textarea", "code", "pre"}
ATTRS = ["placeholder", "title", "alt", "aria-label"]
def translate(soup):
    for s in list(soup.find_all(string=True)):
        if isinstance(s, Comment): continue
        par = s.parent
        if par is None or par.name in SKIP_TAGS: continue
        if par.find_parent(attrs={"data-notr": True}) or par.has_attr("data-notr"): continue
        new = tr(str(s))
        if new != str(s): s.replace_with(NavigableString(new))
    for el in soup.find_all(True):
        if el.find_parent(attrs={"data-notr": True}): continue
        for a in ATTRS:
            if el.has_attr(a): el[a] = tr(el[a])

made = []
for f in sorted(BNFILES):
    p = os.path.join(SITE, f)
    if not os.path.exists(p): continue
    t = open(p, encoding="utf-8").read()
    t = t.replace('<html lang="en">', '<html lang="bn">', 1)
    t = t.replace('<script src="lang.js"></script>', '<script>window.DPL_FORCE_LANG="bn"</script>\n<script src="lang.js"></script>', 1)
    if f == "index.html":
        title = "DailyPdfLife — ফ্রি PDF, ছবি ও ডকুমেন্ট টুল বাংলায়"
        desc = "বাংলায় ৭৯টি ফ্রি টুল: PDF জোড়া, ছোট করা, PDF থেকে Word, পাসপোর্ট ছবি, ছবি KB-তে রিসাইজ, সিভি, ইকামা কপি, বিজয় কনভার্টার। সাইন-আপ লাগে না, ফাইল আপলোড হয় না।"
    else:
        n, g, d = TOOLS[f]
        title = bn_name(n) + " — ফ্রি অনলাইন, বাংলায় | DailyPdfLife"
        desc = tr(d) + " একদম ফ্রি, সাইন-আপ লাগে না, ফাইল আপলোড হয় না।"
    et, ed = H.escape(title, quote=False), H.escape(desc)
    t = re.sub(r"<title>.*?</title>", "<title>" + et + "</title>", t, count=1, flags=re.S)
    t = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + ed + '">', t, count=1)
    t = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="' + et + '">', t, count=1)
    t = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="' + ed + '">', t, count=1)
    t = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="' + url(bn_file(f)) + '">', t, count=1)
    t = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="' + url(bn_file(f)) + '">', t, count=1)
    if '<link rel="canonical"' not in t:
        t = t.replace("</head>", '<link rel="canonical" href="' + url(bn_file(f)) + '">\n</head>', 1)
    t = re.sub(r'<script type="application/ld\+json" data-dpl="seo">.*?</script>',
               lambda m: ld_tag(HOME_LD) if f == "index.html" else ld_tag(app_ld(f, bn_name(TOOLS[f][0]), TOOLS[f][1], tr(TOOLS[f][2]), "bn")), t, count=1, flags=re.S)
    if f in BG:   # a real Bangla guide replaces the English one
        g = BG[f]
        sec = ['<section class="box seo guide">']
        for h, body in g["sections"]: sec.append("  <h2>" + h + "</h2>\n  " + body)
        sec.append("  <h2>সাধারণ প্রশ্ন</h2>")
        sec.append("  " + "".join("<details><summary>" + q + "</summary><p>" + a + "</p></details>" for q, a in g["faq"]))
        sec.append("</section>")
        strip = lambda s: H.unescape(re.sub(r"<[^>]+>", "", s))
        faq = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "bn", "mainEntity": [
            {"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in g["faq"]]}
        block = "\n".join(sec) + '\n<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=False) + "</script>\n"
        t2 = re.sub(r'<section class="box seo guide" data-notr>.*?</section>\n<script type="application/ld\+json">.*?</script>\n', lambda m: block, t, count=1, flags=re.S)
        if t2 == t: t2 = t.replace('<script src="nav.js"></script>', block + '<script src="nav.js"></script>', 1)
        t = t2
    soup = BeautifulSoup(t, "html.parser")
    translate(soup)
    # links to tools and home stay on their Bangla addresses
    for a in soup.find_all("a", href=True):
        h = a["href"]; m = re.match(r"^([a-z0-9-]+)(\.html)?(#.*)?$", h)
        if not m: continue
        tf = m.group(1) + ".html"
        if tf in BNFILES: a["href"] = clean(bn_file(tf)) + (m.group(3) or "") if m.group(2) is None else bn_file(tf) + (m.group(3) or "")
    # the English guide keeps its language label
    for sec in soup.select("section.guide"): sec["lang"] = "en"
    out = str(soup)
    if not out.lstrip().lower().startswith("<!doctype"): out = "<!DOCTYPE html>\n" + out
    open(os.path.join(SITE, bn_file(f)), "w", encoding="utf-8").write(out)
    made.append(bn_file(f))

# ---- 3. sitemap ----
sm = open(os.path.join(SITE, "sitemap.xml"), encoding="utf-8").read()
locs = re.findall(r"<loc>(.*?)</loc><lastmod>(.*?)</lastmod>", sm)
byurl = dict(locs)
rows = []
def alt(f):
    return ('\n    <xhtml:link rel="alternate" hreflang="en" href="%s"/>\n    <xhtml:link rel="alternate" hreflang="bn" href="%s"/>'
            % (url(f), url(bn_file(f))))
en_of = {url(f): f for f in BNFILES}
for u, d in locs:
    if "/bn" in u.replace(BASE, "/")[:3]: continue
    f = en_of.get(u)
    rows.append("  <url><loc>%s</loc><lastmod>%s</lastmod>%s</url>" % (u, d, alt(f) + "\n  " if f else ""))
for f in sorted(BNFILES):
    if not os.path.exists(os.path.join(SITE, f)): continue
    rows.append("  <url><loc>%s</loc><lastmod>%s</lastmod>%s\n  </url>" % (url(bn_file(f)), TODAY, alt(f)))
open(os.path.join(SITE, "sitemap.xml"), "w", encoding="utf-8").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + "\n".join(rows) + "\n</urlset>\n")
print(len(made), "Bangla pages;", len(rows), "sitemap entries")
