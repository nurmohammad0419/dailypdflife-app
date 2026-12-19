"""Write site/lang-ar.js, lang-hi.js and lang-ur.js from the translations in scripts/i18n/<lang>.json.

The English texts are the same ones that lang-bn.js translates into Bangla (its BN and BNX lists).
A text that has no translation yet simply stays in English.

Run: python3 scripts/i18n/make_langs.py site
"""
import json, os, subprocess, sys

SITE = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
LANGS = ["ar", "hi", "ur"]

js = r"""
const fs=require('fs');const s=fs.readFileSync(process.argv[1],'utf8');
const pick=name=>{const i=s.indexOf('var '+name+' = {');let d=0,j=s.indexOf('{',i);for(let k=j;k<s.length;k++){if(s[k]==='{')d++;else if(s[k]==='}'){d--;if(!d)return s.slice(j,k+1);}}};
process.stdout.write(JSON.stringify({BN:Object.keys(eval('('+pick('BN')+')')),BNX:Object.keys(eval('('+pick('BNX')+')'))}));
"""
k = json.loads(subprocess.check_output(["node", "-e", js, os.path.join(SITE, "lang-bn.js")]))
for L in LANGS:
    tr = json.load(open(os.path.join(HERE, L + ".json"), encoding="utf-8"))
    extra_p = os.path.join(HERE, L + "-extra.json")   # texts with no Bangla copy in lang.js
    extra = json.load(open(extra_p, encoding="utf-8")) if os.path.exists(extra_p) else {}
    tr.update(extra)   # a text in <lang>-extra.json wins: whole-text fixes for texts that came out half translated
    d = {e: tr[e] for e in k["BN"] if e in tr}
    d.update({e: v for e, v in extra.items() if e not in d})
    x = {e: tr[e] for e in k["BNX"] if e in tr}
    missing = [e for e in k["BN"] + k["BNX"] if e not in tr]
    body = json.dumps({"d": d, "x": x}, ensure_ascii=False, separators=(",", ":"))
    out = ("/* DailyPdfLife - %s words for lang.js (made by scripts/i18n/make_langs.py, do not edit here) */\n"
           "(window.DPL_DICTS = window.DPL_DICTS || {})[\"%s\"] = %s;\n") % (L, L, body)
    open(os.path.join(SITE, "lang-%s.js" % L), "w", encoding="utf-8").write(out)
    print(L, len(d) + len(x), "texts,", len(missing), "still English")
