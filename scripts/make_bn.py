"""Search-engine work that runs after every rebuild.

1. Language addresses: for the home page and every tool page, write a Bangla, Arabic,
   Hindi and Urdu copy (bn.html, bn-<tool>.html, ar.html, ar-<tool>.html, hi-..., ur-...)
   whose words are already in that language in the HTML, so Google can find the site from
   searches in that language. lang.js keeps those pages in their language.
   Bangla words come from lang-bn.js; Arabic, Hindi and Urdu from scripts/i18n/<lang>.json.
2. hreflang links between each English page and its language copies.
3. Structured data on tool pages (WebApplication + breadcrumbs).
4. sitemap.xml listing both languages.

Run: python3 scripts/make_bn.py site
"""
import json, os, re, subprocess, sys, html as H
from bs4 import BeautifulSoup, NavigableString, Comment
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "guides"))
from bn_guides import G as BG
from ar_guides import G as AG   # Arabic guides, for the tools that have one so far

SITE = sys.argv[1]
BASE = "https://dailypdflife.com/"
TODAY = os.environ.get("DPL_DATE") or __import__("datetime").date.today().isoformat()

# ---- dictionaries from lang-bn.js and tool list from nav.js ----
js = r"""
const fs=require('fs');const s=fs.readFileSync(process.argv[1],'utf8');
const pick=name=>{const i=s.indexOf('var '+name+' = {');let d=0,j=s.indexOf('{',i);for(let k=j;k<s.length;k++){if(s[k]==='{')d++;else if(s[k]==='}'){d--;if(!d)return s.slice(j,k+1);}}};
const BN=eval('('+pick('BN')+')'),BNX=eval('('+pick('BNX')+')');
const n=fs.readFileSync(process.argv[2],'utf8');const g=n.indexOf('var GROUPS = ');const e=n.indexOf('\n  ];',g);
const GROUPS=eval(n.slice(g+13,e+4));
process.stdout.write(JSON.stringify({BN,BNX,GROUPS}));
"""
data = json.loads(subprocess.check_output(["node", "-e", js, os.path.join(SITE, "lang-bn.js"), os.path.join(SITE, "nav.js")]))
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

# ---- Arabic, Hindi, Urdu: same English texts, translations in scripts/i18n/<lang>.json ----
LANGS = ["bn", "ar", "hi", "ur"]
RTL = {"ar", "ur"}
DICTS = {}
for L in ["ar", "hi", "ur"]:
    t = json.load(open(os.path.join(os.path.dirname(__file__), "i18n", L + ".json"), encoding="utf-8"))
    xp = os.path.join(os.path.dirname(__file__), "i18n", L + "-extra.json")
    xt = json.load(open(xp, encoding="utf-8")) if os.path.exists(xp) else {}
    t.update(xt)   # whole-text fixes in <lang>-extra.json win
    d = {k: t[k] for k in BN if k in t}
    d.update({k: v for k, v in xt.items() if k not in d})
    x = {k: t[k] for k in BNX if k in t}
    DICTS[L] = (d, x, re.compile("|".join(re.escape(k) for k in sorted(d, key=len, reverse=True))))
LAT = re.compile(r"[A-Za-z]"); NB = re.compile(r"[A-Za-z/]")

def tr_l(s, L):
    """translate one text into language L (the same rules as lang.js)"""
    if L == "bn": return tr(s)
    if not s: return s
    d, x, rx = DICTS[L]
    k = s.strip()
    if k in x: return s.replace(k, x[k])
    def sub(m):
        a, b, w = m.start(), m.end(), m.group(0)
        if LAT.match(w[0]) and a > 0 and NB.match(s[a - 1]): return w
        if LAT.match(w[-1]) and b < len(s) and NB.match(s[b]): return w
        return d[w]
    return rx.sub(sub, s)

def name_l(x, L):
    if L == "bn": return bn_name(x)
    d, xx, _ = DICTS[L]
    return xx.get(x) or d.get(x) or tr_l(x, L)

HOME_META = {
    "bn": ("DailyPdfLife — ফ্রি PDF, ছবি ও ডকুমেন্ট টুল বাংলায়",
           "বাংলায় ৮০টি ফ্রি টুল: PDF জোড়া, ছোট করা, PDF থেকে Word, পাসপোর্ট ছবি, ছবি KB-তে রিসাইজ, সিভি, ইকামা কপি, বিজয় কনভার্টার। সাইন-আপ লাগে না, ফাইল আপলোড হয় না।"),
    "ar": ("DailyPdfLife — أدوات PDF والصور والمستندات مجانًا بالعربية",
           "80 أداة مجانية بالعربية: دمج ملفات PDF وضغطها، تحويل PDF إلى Word، صورة جواز السفر، تصغير الصورة بالكيلوبايت، السيرة الذاتية، نسخة الإقامة. بدون تسجيل، وملفاتك لا تُرفع إلى أي خادم."),
    "hi": ("DailyPdfLife — मुफ़्त PDF, फ़ोटो और डॉक्यूमेंट टूल हिन्दी में",
           "हिन्दी में 80 मुफ़्त टूल: PDF जोड़ें, छोटा करें, PDF से Word, पासपोर्ट फ़ोटो, फ़ोटो को KB में छोटा करें, CV, इक़ामा कॉपी। साइन-अप नहीं, फ़ाइल अपलोड नहीं होती।"),
    "ur": ("DailyPdfLife — مفت PDF، فوٹو اور ڈاکیومنٹ ٹولز اردو میں",
           "اردو میں 80 مفت ٹولز: PDF جوڑیں، چھوٹی کریں، PDF سے Word، پاسپورٹ فوٹو، فوٹو کو KB میں چھوٹا کریں، CV، اقامہ کاپی۔ سائن اپ کی ضرورت نہیں، فائل اپ لوڈ نہیں ہوتی۔"),
}
TOOL_META = {   # title ending, description ending
    "bn": (" — ফ্রি অনলাইন, বাংলায় | DailyPdfLife", " একদম ফ্রি, সাইন-আপ লাগে না, ফাইল আপলোড হয় না।"),
    "ar": (" — مجانًا أونلاين بالعربية | DailyPdfLife", " مجاني تمامًا، بدون تسجيل، وملفاتك لا تُرفع."),
    "hi": (" — मुफ़्त ऑनलाइन, हिन्दी में | DailyPdfLife", " पूरी तरह मुफ़्त, साइन-अप नहीं, फ़ाइल अपलोड नहीं होती।"),
    "ur": (" — مفت آن لائن، اردو میں | DailyPdfLife", " بالکل مفت، سائن اپ کی ضرورت نہیں، فائل اپ لوڈ نہیں ہوتی۔"),
}

TOOLS = {}   # file -> (name, group, desc)
for g, ts in GROUPS:
    for t in ts:
        f = t[1].split("#")[0]
        TOOLS.setdefault(f, (t[0], g, t[4]))
BNFILES = set(TOOLS) | {"index.html"}

def bn_file(f, L="bn"): return L + ".html" if f == "index.html" else L + "-" + f
def clean(f): return "" if f == "index.html" else f[:-5]
def url(f): return BASE + clean(f)

CATS = {"PDF tools": "BusinessApplication", "Convert": "BusinessApplication", "Photo tools": "MultimediaApplication",
        "Document makers": "BusinessApplication", "Daily tools": "UtilitiesApplication", "Calculators": "UtilitiesApplication"}

def app_ld(f, name, group, desc, lang):
    u = url(bn_file(f, lang)) if lang != "en" else url(f)
    home = BASE + (lang if lang != "en" else "")
    return [{
        "@context": "https://schema.org", "@type": "WebApplication",
        "name": name, "url": u, "description": desc,
        "applicationCategory": CATS.get(group, "UtilitiesApplication"),
        "operatingSystem": "Any (web browser), Android",
        "browserRequirements": "Requires JavaScript",
        "inLanguage": ["en", "bn", "ar", "hi", "ur"],
        "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": "DailyPdfLife", "url": BASE}
    }, {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "DailyPdfLife", "item": home},
            {"@type": "ListItem", "position": 2, "name": name_l(group, lang) if lang != "en" else group, "item": home},
            {"@type": "ListItem", "position": 3, "name": name, "item": u}]
    }]

HOME_LD = [{
    "@context": "https://schema.org", "@type": "WebSite", "name": "DailyPdfLife", "alternateName": "Daily PDF Life",
    "url": BASE, "inLanguage": ["en", "bn", "ar", "hi", "ur"]
}, {
    "@context": "https://schema.org", "@type": "Organization", "name": "DailyPdfLife", "url": BASE,
    "logo": BASE + "icon-512.png", "email": "contact@dailypdflife.com"
}]

def ld_tag(objs):
    return '<script type="application/ld+json" data-dpl="seo">' + json.dumps(objs, ensure_ascii=False) + "</script>"

def head_links(f):
    return ('<link rel="alternate" hreflang="en" href="%s">\n' % url(f) +
            "".join('<link rel="alternate" hreflang="%s" href="%s">\n' % (L, url(bn_file(f, L))) for L in LANGS) +
            '<link rel="alternate" hreflang="x-default" href="%s">\n' % url(f))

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
def translate(soup, L="bn"):
    for s in list(soup.find_all(string=True)):
        if isinstance(s, Comment): continue
        par = s.parent
        if par is None or par.name in SKIP_TAGS: continue
        if par.find_parent(attrs={"data-notr": True}) or par.has_attr("data-notr"): continue
        new = tr_l(str(s), L)
        if new != str(s): s.replace_with(NavigableString(new))
    for el in soup.find_all(True):
        if el.find_parent(attrs={"data-notr": True}): continue
        for a in ATTRS:
            if el.has_attr(a): el[a] = tr_l(el[a], L)

made = []
for L, f in [(L, f) for L in LANGS for f in sorted(BNFILES)]:
    p = os.path.join(SITE, f)
    if not os.path.exists(p): continue
    t = open(p, encoding="utf-8").read()
    t = t.replace('<html lang="en">', '<html lang="%s"%s>' % (L, ' dir="rtl"' if L in RTL else ""), 1)
    t = t.replace('<script src="lang.js"></script>', '<script>window.DPL_FORCE_LANG="%s"</script>\n%s<script src="lang.js"></script>'
                  % (L, '<script src="lang-%s.js"></script>\n' % L), 1)
    if f == "index.html":
        title, desc = HOME_META[L]
    else:
        n, g, d = TOOLS[f]
        title = name_l(n, L) + TOOL_META[L][0]
        if len(title) > 65: title = title.replace(" | DailyPdfLife", "")   # long names: keep the words people search for
        desc = tr_l(d, L) + TOOL_META[L][1]
    et, ed = H.escape(title, quote=False), H.escape(desc)
    t = re.sub(r"<title>.*?</title>", lambda m: "<title>" + et + "</title>", t, count=1, flags=re.S)
    t = re.sub(r'<meta name="description" content="[^"]*">', lambda m: '<meta name="description" content="' + ed + '">', t, count=1)
    t = re.sub(r'<meta property="og:title" content="[^"]*">', lambda m: '<meta property="og:title" content="' + et + '">', t, count=1)
    t = re.sub(r'<meta property="og:description" content="[^"]*">', lambda m: '<meta property="og:description" content="' + ed + '">', t, count=1)
    t = re.sub(r'<link rel="canonical" href="[^"]*">', lambda m: '<link rel="canonical" href="' + url(bn_file(f, L)) + '">', t, count=1)
    t = re.sub(r'<meta property="og:url" content="[^"]*">', lambda m: '<meta property="og:url" content="' + url(bn_file(f, L)) + '">', t, count=1)
    if '<link rel="canonical"' not in t:
        t = t.replace("</head>", '<link rel="canonical" href="' + url(bn_file(f, L)) + '">\n</head>', 1)
    t = re.sub(r'<script type="application/ld\+json" data-dpl="seo">.*?</script>',
               lambda m: ld_tag(HOME_LD) if f == "index.html" else ld_tag(app_ld(f, name_l(TOOLS[f][0], L), TOOLS[f][1], tr_l(TOOLS[f][2], L), L)), t, count=1, flags=re.S)
    OWN = {"bn": BG, "ar": AG}.get(L, {})
    if f in OWN:   # a real Bangla or Arabic guide replaces the English one
        g = OWN[f]
        sec = ['<section class="box seo guide" lang="%s" data-notr>' % L]   # already Bangla: no word-by-word translating   # Bangla text: tell Google it is Bangla
        for h, body in g["sections"]: sec.append("  <h2>" + h + "</h2>\n  " + body)
        sec.append("  <h2>%s</h2>" % {"bn": "সাধারণ প্রশ্ন", "ar": "أسئلة شائعة"}[L])
        sec.append("  " + "".join("<details><summary>" + q + "</summary><p>" + a + "</p></details>" for q, a in g["faq"]))
        sec.append("</section>")
        strip = lambda s: H.unescape(re.sub(r"<[^>]+>", "", s))
        faq = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": L, "mainEntity": [
            {"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in g["faq"]]}
        block = "\n".join(sec) + '\n<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=False) + "</script>\n"
        t2 = re.sub(r'<section class="box seo guide" data-notr>.*?</section>\n<script type="application/ld\+json">.*?</script>\n', lambda m: block, t, count=1, flags=re.S)
        if t2 == t: t2 = t.replace('<script src="nav.js"></script>', block + '<script src="nav.js"></script>', 1)
        t = t2
    soup = BeautifulSoup(t, "html.parser")
    translate(soup, L)
    # links to tools and home stay on this language's addresses
    for a in soup.find_all("a", href=True):
        h = a["href"]; m = re.match(r"^([a-z0-9-]+)(\.html)?(#.*)?$", h)
        if not m: continue
        tf = m.group(1) + ".html"
        if tf in BNFILES: a["href"] = clean(bn_file(tf, L)) + (m.group(3) or "") if m.group(2) is None else bn_file(tf, L) + (m.group(3) or "")
    # the English guide keeps its language label
    for sec in soup.select("section.guide"):
        if sec.get("lang") not in ("bn", "ar"): sec["lang"] = "en"
        if L in RTL and sec.get("lang") == "en": sec["dir"] = "ltr"
    out = str(soup)
    if not out.lstrip().lower().startswith("<!doctype"): out = "<!DOCTYPE html>\n" + out
    open(os.path.join(SITE, bn_file(f, L)), "w", encoding="utf-8").write(out)
    made.append(bn_file(f, L))

# ---- 3. sitemap ----
sm = open(os.path.join(SITE, "sitemap.xml"), encoding="utf-8").read()
locs = re.findall(r"<loc>(.*?)</loc><lastmod>(.*?)</lastmod>", sm)
byurl = dict(locs)
rows = []
def alt(f):
    return ('\n    <xhtml:link rel="alternate" hreflang="en" href="%s"/>' % url(f) +
            "".join('\n    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (L, url(bn_file(f, L))) for L in LANGS))
en_of = {url(f): f for f in BNFILES}
for u, d in locs:
    if re.match(r"^/(bn|ar|hi|ur)(-|$)", u.replace(BASE, "/")): continue
    f = en_of.get(u)
    rows.append("  <url><loc>%s</loc><lastmod>%s</lastmod>%s</url>" % (u, d, alt(f) + "\n  " if f else ""))
for L in LANGS:
    for f in sorted(BNFILES):
        if not os.path.exists(os.path.join(SITE, f)): continue
        rows.append("  <url><loc>%s</loc><lastmod>%s</lastmod>%s\n  </url>" % (url(bn_file(f, L)), TODAY, alt(f)))
from bn_articles import BN_ARTICLES   # Bangla how-to guides (made by scripts/guides/build_articles.py)
for g, d in [("guides", max(a["date"] for a in BN_ARTICLES))] + [(a["slug"], a["date"]) for a in BN_ARTICLES]:
    rows.append("  <url><loc>%sbn-%s</loc><lastmod>%s</lastmod></url>" % (BASE, g, d))
open(os.path.join(SITE, "sitemap.xml"), "w", encoding="utf-8").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + "\n".join(rows) + "\n</urlset>\n")
print(len(made), "language pages (bn, ar, hi, ur);", len(rows), "sitemap entries")
