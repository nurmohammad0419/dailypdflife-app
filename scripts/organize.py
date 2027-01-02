"""Re-sort the tools into clear groups and rebuild the home page tool list.
Groups live in nav.js (GROUPS). Tabs bundle groups for the phone bottom bar.
Run: python3 scripts/organize.py site"""
import json, re, sys, html
S = sys.argv[1]
nav = open(f"{S}/nav.js", encoding="utf-8").read()
m = re.search(r"var GROUPS = (\[.*?\n  \]);", nav, re.S)
old = json.loads(m.group(1))
tool = {t[1]: t for g in old for t in g[1]}
byname = {t[0]: t for t in tool.values()}
# tools added after the first sort: [name, file, icon, colour, description] + home search words
NEWTOOLS = {
 "Iqama & document copy": (["Iqama & document copy", "document-copy.html", "🪪", "#0b7285",
   "Iqama, Bangladesh NID, passport or certificate copy cropped, cleaned and sized for Absher, Qiwa and Muqeem."],
   "iqama id card copy nid card copy bangladesh national id passport copy document certificate portal absher qiwa muqeem upload size kb front back"),
 "ZATCA QR code": (["ZATCA QR code", "zatca-qr.html", "🧾", "#2b8a3e",
   "Make the e-invoice QR code for Saudi simplified tax invoices: seller, VAT number, date, total and VAT."],
   "zatca qr code e-invoice fatoora vat invoice saudi tlv base64 simplified tax invoice"),
 "Unicode to Bijoy": (["Unicode to Bijoy", "unicode-bijoy.html", "🔤", "#7048e8",
   "Convert Bangla text between Unicode (Avro, Facebook) and Bijoy SutonnyMJ for Word and Photoshop."],
   "unicode bijoy converter sutonnymj bangla font avro ansi"),
 "Bangla typing": (["Bangla typing", "bangla-typing.html", "অ", "#e8590c",
   "Type Bangla with English letters: ami turns into আমি. Copy as Unicode or Bijoy."],
   "bangla typing phonetic avro english to bangla keyboard"),
 "Photo & signature for BD forms": (["Photo & signature for BD forms", "photo-signature-resizer.html", "✍️", "#1971c2",
   "Photo 300×300 under 100 KB and signature 300×80 under 60 KB for Teletalk job and admission forms."],
   "photo signature resize 300x300 300x80 100kb 60kb teletalk job application bangladesh admission"),
 "Word counter": (["Word counter", "word-counter.html", "🔢", "#495057",
   "Count words, characters, sentences and reading time. Change case and tidy spaces."],
   "word counter character count letters sentences reading time case converter"),
 "Video to MP3": (["Video to MP3", "video-to-mp3.html", "🎵", "#c2255c",
   "Take the sound out of any video and save it as an MP3, with quality and trim."],
   "video to mp3 audio extract convert mp4 to mp3 sound"),
 "Compress video": (["Compress video", "compress-video.html", "🎬", "#5f3dc4",
   "Make a video smaller for WhatsApp or email: 1080p, 720p, 480p or 360p."],
   "compress video reduce video size whatsapp mp4 smaller"),
 "Barcode generator": (["Barcode generator", "barcode-generator.html", "▥", "#343a40",
   "Code 128, EAN-13, UPC and more as PNG or SVG, or a sheet of labels on A4."],
   "barcode generator ean13 code128 upc labels product shop"),
 "PDF to PowerPoint": (["PDF to PowerPoint", "pdf-to-powerpoint.html", "📊", "#d9480f",
   "Turn each PDF page into a slide in a .pptx file, with the page text in the notes."],
   "pdf to powerpoint pptx ppt slides convert"),
 "Photo editor": (["Photo editor", "photo-editor.html", "🎨", "#d6336c",
   "Brightness, colour, filters, crop, rotate and text on a photo, with Auto fix. Nothing is uploaded."],
   "photo editor edit photo online brightness contrast filter crop rotate text on image adjust"),
 "AI picture maker": (["AI picture maker", "ai-image.html", "✨", "#7048e8",
   "Describe a picture in English or Bangla and get an AI-made image in seconds."],
   "ai image generator text to image ai picture ai photo make image bangla"),
 "Phone to computer": (["Phone to computer", "receive-files.html", "📲", "#1971c2",
   "Scan a QR code and send photos and PDFs from a phone to this computer. No app or cable."],
   "send files phone to pc computer qr code transfer receive files shop print no cable wifi"),
}
for n, (tup, _) in NEWTOOLS.items():
    byname.setdefault(n, tup)

ORDER = [
 ("PDF tools", ["PDF viewer","Edit PDF","Merge PDF","Split PDF","Compress PDF","Sign PDF","Organize PDF","Remove pages","Extract pages",
   "Rotate PDF","Crop PDF","Page numbers","Watermark","Stamp PDF","Fill PDF forms","Protect PDF","Unlock PDF","Redact PDF",
   "Compare PDF","Flatten PDF","Grayscale PDF"]),
 ("Convert", ["PDF to Word","Word to PDF","PDF to JPG","JPG to PDF","Scan to PDF","PDF to Excel","Excel to PDF","PDF to PNG",
   "PowerPoint to PDF","PDF to PowerPoint","PDF to text","Translate Arabic PDF","HTML to PDF"]),
 ("Photo tools", ["Passport photo","Photo editor","AI picture maker","Remove background","Resize image to KB","Compress image","Resize image","Crop image","Convert image",
   "Photo & signature for BD forms","HEIC to JPG","Photo enhancer","Photo collage","Text on photo","Image watermark","Blur & hide","Meme maker","Signature maker",
   "Video to MP3","Compress video"]),
 ("Document makers", ["CV maker","Invoice & quotation","Cover letter","ID card maker","Calendar maker","ZATCA QR code"]),
 ("Daily tools", ["Phone to computer","Emergency numbers","Iqama & document copy","Prayer times","Hijri date converter","QR code","Barcode generator","OCR","Bangla typing","Unicode to Bijoy","Word counter","ZIP files"]),
 ("Calculators", ["VAT calculator","Currency converter","End of service (gratuity)","Zakat calculator","Loan & EMI","Percentage",
   "Age calculator","Date calculator","Unit converter","Construction","BMI calculator"]),
]
used = [n for _, ns in ORDER for n in ns]
assert sorted(used) == sorted(byname), set(byname) ^ set(used)
G = [[g, [byname[n] for n in ns]] for g, ns in ORDER]
js = "[\n" + ",\n".join(
    '    [' + json.dumps(g) + ', [\n' + ",\n".join("      " + json.dumps(t, ensure_ascii=False) for t in ts) + "\n    ]]"
    for g, ts in G) + "\n  ]"
nav = nav[:m.start(1)] + js + nav[m.end(1):]
open(f"{S}/nav.js", "w", encoding="utf-8").write(nav)

# ---------- home page ----------
TABS = [  # id, label, icon, colour, groups, blurb
 ("pdf", "PDF tools", "📄", "#e5322d", ["PDF tools", "Convert"], "Edit, merge, sign, compress and convert PDFs"),
 ("photo", "Photo tools", "🖼", "#7b3fe4", ["Photo tools"], "Passport photo, background remover, resize to KB, video to MP3"),
 ("docs", "Documents", "📝", "#1c7ed6", ["Document makers"], "CV, invoice, ZATCA QR, ID card and calendar"),
 ("tools", "Daily & calculators", "🧮", "#0ca678", ["Daily tools", "Calculators"], "VAT, currency, gratuity, prayer times, QR"),
]
GICON = {"PDF tools": "📄", "Convert": "🔄", "Photo tools": "🖼", "Document makers": "📝", "Daily tools": "🧰", "Calculators": "🧮"}
idx = open(f"{S}/index.html", encoding="utf-8").read()
cards = {}
for c in re.finditer(r'<a class="tcard" href="([^"]+)" style="--c:[^"]+" data-k="([^"]*)">\s*<span class="ic">.*?</span>\s*<span class="tx"><b>.*?</b><i>(.*?)</i></span>\s*</a>', idx, re.S):
    cards[c.group(1)] = (c.group(2), c.group(3))
tabof = {g: t[0] for t in TABS for g in t[4]}
for n, (tup, words) in NEWTOOLS.items():
    cards.setdefault(tup[1].replace(".html", ""), ((n + " " + tup[4] + " " + words).lower().replace('"', ""), tup[4]))
out = []
for g, ts in G:
    out.append(f'      <section class="tsec" data-c="{g}" data-tab="{tabof[g]}" id="sec-{tabof[g]}-{g.split()[0].lower()}">')
    out.append(f'        <h2><em>{GICON[g]}</em>{g} <span>{len(ts)}</span></h2>')
    out.append('        <div class="tgrid">')
    for t in ts:
        href = t[1].replace(".html", "")
        k, d = cards[href]
        out.append(f'        <a class="tcard" href="{href}" style="--c:{t[3]}" data-k="{k}">\n'
                   f'          <span class="ic">{t[2]}</span>\n'
                   f'          <span class="tx"><b>{t[0]}</b><i>{d}</i></span>\n        </a>')
    out.append('        </div>\n      </section>')
secs = "\n".join(out)
hubs = '<div class="hubs" id="hubs">' + "".join(
    f'<a class="hub" href="#{i}" data-tab="{i}" style="--c:{c}"><span class="ic">{ic}</span><span class="hx"><b>{n}</b>'
    f'<i>{b}</i></span><em><span>{sum(len(ts) for g, ts in G if g in gs)}</span> <span>tools</span></em></a>'
    for i, n, ic, c, gs, b in TABS) + "</div>"
chips = '<div class="chips" id="chips"><button class="on" data-tab="all">All</button>' + "".join(
    f'<button data-tab="{i}">{ic} <span>{n}</span></button>' for i, n, ic, c, gs, b in TABS) + "</div>"
cathead = '<div class="cathead" id="cathead"><a href="index.html" class="back">← All tools</a><h2 id="catname"></h2><p id="catblurb"></p></div>'

a = idx.index('<a class="sosbar"'); a = idx.index("</a>", a) + 4
b = idx.index('<p class="none" id="none">')
idx = idx[:a] + "\n\n" + hubs + "\n\n" + cathead + "\n" + chips + "\n\n" + secs + "\n" + idx[b:]
open(f"{S}/index.html", "w", encoding="utf-8").write(idx)
print("groups:", [(g, len(t)) for g, t in G], "total", sum(len(t) for _, t in G))
