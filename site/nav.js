/* DailyPdfLife — app shell: top bar, left tool rail, page header.
   Works together with app.css. Loaded on every page. */
(function () {
  var GROUPS = [
    ["PDF tools", [
      ["PDF viewer", "pdf-viewer.html", "📖", "#e5322d", "Open and read a PDF: zoom, search and night mode."],
      ["Edit PDF", "pdf-editor.html", "✏", "#c2255c", "Add text, shapes, images and signatures to a PDF."],
      ["Merge PDF", "merge-pdf.html", "⧉", "#e5322d", "Join several PDFs into one file."],
      ["Split PDF", "split-pdf.html", "✂", "#f76707", "Split pages apart or pull out the ones you need."],
      ["Compress PDF", "compress-pdf.html", "⇲", "#7b3fe4", "Make a PDF file smaller."],
      ["Sign PDF", "sign-pdf.html", "✍", "#1a3fb0", "Draw, type or upload your signature and place it on a PDF."],
      ["Organize PDF", "organize-pdf.html", "▦", "#1971c2", "Reorder, rotate, remove and combine pages."],
      ["Remove pages", "remove-pages.html", "🗑", "#e03131", "Delete the pages you don't need from a PDF."],
      ["Extract pages", "extract-pages.html", "📤", "#1971c2", "Save only the pages you choose as a new PDF."],
      ["Rotate PDF", "rotate-pdf.html", "↻", "#f08c00", "Turn pages right, left or upside down."],
      ["Crop PDF", "crop-pdf.html", "⌗", "#e8590c", "Trim the margins or cut pages to a smaller area."],
      ["Page numbers", "add-page-numbers.html", "#", "#1c7ed6", "Put a number on every page."],
      ["Watermark", "watermark-pdf.html", "💧", "#0ca678", "Stamp a watermark across every page."],
      ["Stamp PDF", "stamp-pdf.html", "🔖", "#c92a2a", "Add a PAID or APPROVED stamp, or your company seal."],
      ["Fill PDF forms", "fill-pdf-forms.html", "☑", "#5f3dc4", "Type into the boxes of a fillable PDF form."],
      ["Protect PDF", "pdf-password.html", "🔒", "#c92a2a", "Lock a PDF with strong AES-256 encryption."],
      ["Unlock PDF", "unlock-pdf.html", "🔓", "#0b7285", "Remove the password and restrictions from a PDF you can open."],
      ["Redact PDF", "redact-pdf.html", "⬛", "#212529", "Black out private text and remove it from the file for good."],
      ["Compare PDF", "compare-pdf.html", "⇆", "#1c7ed6", "See what changed between two versions of a PDF."],
      ["Flatten PDF", "flatten-pdf.html", "▤", "#5f3dc4", "Lock form fields and comments so they can't be changed."],
      ["Grayscale PDF", "grayscale-pdf.html", "◐", "#495057", "Turn a colour PDF into grayscale or black and white."]
    ]],
    ["Convert", [
      ["PDF to Word", "pdf-to-word.html", "W", "#2b579a", "Pull the text out of a PDF into a Word file."],
      ["Word to PDF", "word-to-pdf.html", "W", "#1864ab", "Turn a Word (.docx) document into a PDF."],
      ["PDF to JPG", "pdf-to-jpg.html", "🖼", "#f59f00", "Turn every page into a JPG image."],
      ["JPG to PDF", "jpg-to-pdf.html", "📷", "#2e9d4a", "Turn images into a PDF."],
      ["Scan to PDF", "scan-to-pdf.html", "📄", "#2b8a3e", "Photograph paper pages and turn them into a clean PDF."],
      ["PDF to Excel", "pdf-to-excel.html", "📊", "#2f9e44", "Pull tables out of a PDF into an Excel sheet."],
      ["Excel to PDF", "excel-to-pdf.html", "X", "#1d6f42", "Turn an Excel or CSV sheet into a neat PDF."],
      ["PDF to PNG", "pdf-to-png.html", "🖼", "#f08c00", "Turn PDF pages into sharp PNG or WEBP images."],
      ["PowerPoint to PDF", "ppt-to-pdf.html", "P", "#c43e1c", "Turn a .pptx presentation into a PDF."],
      ["PDF to PowerPoint", "pdf-to-powerpoint.html", "📊", "#d9480f", "Turn each PDF page into a slide in a .pptx file, with the page text in the notes."],
      ["PDF to text", "pdf-to-text.html", "📝", "#495057", "Pull all the text out of a PDF into a .txt file."],
      ["Translate Arabic PDF", "translate-arabic-pdf.html", "🌐", "#0b7285", "Translate an Arabic letter or contract into English or Bangla."],
      ["HTML to PDF", "html-to-pdf.html", "‹›", "#e8590c", "Turn an HTML file or pasted content into a PDF."]
    ]],
    ["Photo tools", [
      ["Passport photo", "passport-photo.html", "🪪", "#1971c2", "Make passport and visa photos ready to print."],
      ["Photo editor", "photo-editor.html", "🎨", "#d6336c", "Brightness, colour, filters, crop, rotate and text on a photo, with Auto fix. Nothing is uploaded."],
      ["AI picture maker", "ai-image.html", "✨", "#7048e8", "Describe a picture in English or Bangla and get an AI-made image in seconds."],
      ["Remove background", "remove-bg.html", "🪄", "#7b3fe4", "Cut the background out of a photo with AI."],
      ["Resize image to KB", "image-to-kb.html", "KB", "#1c7ed6", "Make a photo exactly 20 KB, 50 KB, 100 KB or any size."],
      ["Compress image", "compress-image.html", "🗜", "#1c7ed6", "Shrink an image while keeping it sharp."],
      ["Resize image", "resize-image.html", "↔", "#f08c00", "Change an image's size in pixels or percent."],
      ["Crop image", "crop-image.html", "✂", "#c2255c", "Cut a photo to any shape, rotate or flip it."],
      ["Convert image", "convert-image.html", "⇄", "#0ca678", "Convert between JPG, PNG and WEBP."],
      ["Photo & signature for BD forms", "photo-signature-resizer.html", "✍️", "#1971c2", "Photo 300×300 under 100 KB and signature 300×80 under 60 KB for Teletalk job and admission forms."],
      ["HEIC to JPG", "heic-to-jpg.html", "📱", "#f59f00", "Convert iPhone photos to JPG or PNG."],
      ["Photo enhancer", "photo-enhancer.html", "✨", "#7b3fe4", "Brighten, sharpen and fix the colours of a photo."],
      ["Photo collage", "photo-collage.html", "🧩", "#d6336c", "Put several photos together in one picture."],
      ["Text on photo", "text-on-photo.html", "🅰", "#e8590c", "Write captions, quotes or meme text on a picture."],
      ["Image watermark", "image-watermark.html", "💧", "#0ca678", "Add your name or logo to photos."],
      ["Blur & hide", "blur-image.html", "🫥", "#5f3dc4", "Blur faces, numbers or private details in a photo."],
      ["Meme maker", "meme-maker.html", "😂", "#f59f00", "Make a meme with top and bottom text or a caption."],
      ["Signature maker", "signature-maker.html", "✒", "#1a3fb0", "Draw or type a signature and save it as a transparent PNG."],
      ["Video to MP3", "video-to-mp3.html", "🎵", "#c2255c", "Take the sound out of any video and save it as an MP3, with quality and trim."],
      ["Compress video", "compress-video.html", "🎬", "#5f3dc4", "Make a video smaller for WhatsApp or email: 1080p, 720p, 480p or 360p."]
    ]],
    ["Document makers", [
      ["CV maker", "cv-maker.html", "📄", "#7b3fe4", "Build a clean CV and download it as a PDF."],
      ["Invoice & quotation", "invoice-maker.html", "🧾", "#0b7285", "Create professional invoices and quotations."],
      ["Cover letter", "cover-letter.html", "✉", "#c2255c", "Write a cover letter for a job application."],
      ["ID card maker", "id-card-maker.html", "🪪", "#1c4fa1", "Design employee, student and event ID cards, front and back."],
      ["Calendar maker", "calendar-maker.html", "📆", "#e5322d", "Make a printable calendar with your photos, holidays and Hijri or Bangla dates."],
      ["ZATCA QR code", "zatca-qr.html", "🧾", "#2b8a3e", "Make the e-invoice QR code for Saudi simplified tax invoices: seller, VAT number, date, total and VAT."]
    ]],
    ["Daily tools", [
      ["Phone to computer", "receive-files.html", "📲", "#1971c2", "Scan a QR code and send photos and PDFs from a phone to this computer. No app or cable."],
      ["Emergency numbers", "emergency-numbers.html", "🆘", "#e03131", "Police, ambulance and fire numbers for your country and city."],
      ["Iqama & document copy", "document-copy.html", "🪪", "#0b7285", "Iqama, ID, passport or certificate copy cropped, cleaned and sized for Absher, Qiwa and Muqeem."],
      ["Prayer times", "prayer-times.html", "🕌", "#0b7285", "Today's salah times for your city, with a countdown."],
      ["Hijri date converter", "hijri-converter.html", "☪", "#0ca678", "Convert between Hijri (Umm al-Qura) and Gregorian dates."],
      ["QR code", "qr-code.html", "🔳", "#212529", "Make QR codes for links, WhatsApp and WiFi."],
      ["Barcode generator", "barcode-generator.html", "▥", "#343a40", "Code 128, EAN-13, UPC and more as PNG or SVG, or a sheet of labels on A4."],
      ["OCR", "ocr.html", "🔍", "#e8590c", "Pull text out of a photo or a scanned PDF."],
      ["Bangla typing", "bangla-typing.html", "অ", "#e8590c", "Type Bangla with English letters: ami turns into আমি. Copy as Unicode or Bijoy."],
      ["Unicode to Bijoy", "unicode-bijoy.html", "🔤", "#7048e8", "Convert Bangla text between Unicode (Avro, Facebook) and Bijoy SutonnyMJ for Word and Photoshop."],
      ["Word counter", "word-counter.html", "🔢", "#495057", "Count words, characters, sentences and reading time. Change case and tidy spaces."],
      ["ZIP files", "zip-files.html", "🗜", "#5f3dc4", "Make a ZIP from many files, or open a ZIP."]
    ]],
    ["Calculators", [
      ["VAT calculator", "vat-calculator.html", "%", "#0b7285", "Add or remove VAT for Saudi Arabia, UAE and more."],
      ["Currency converter", "currency-converter.html", "💱", "#1c7ed6", "SAR, BDT, AED, USD and more at today's rates."],
      ["End of service (gratuity)", "gratuity-calculator.html", "💼", "#087f5b", "Saudi and UAE end-of-service benefit for your years of work."],
      ["Zakat calculator", "zakat-calculator.html", "☾", "#087f5b", "Work out the zakat due on your savings, gold and silver."],
      ["Loan & EMI", "loan-calculator.html", "🏦", "#1c7ed6", "Monthly payment and total profit for any loan or finance."],
      ["Percentage", "percentage-calculator.html", "٪", "#7048e8", "Percent of, increase, decrease and discount in one place."],
      ["Age calculator", "age-calculator.html", "🎂", "#d6336c", "Exact age in years, months and days, also in Hijri."],
      ["Date calculator", "date-calculator.html", "📅", "#e8590c", "Days between two dates, or add days to a date."],
      ["Unit converter", "unit-converter.html", "⇆", "#1971c2", "Length, area, weight, pressure, flow, pipe sizes and more."],
      ["Construction", "construction-calculator.html", "🏗", "#e67700", "Tiles, paint, concrete, blocks, pipes and water tanks."],
      ["BMI calculator", "bmi-calculator.html", "⚖", "#2b8a3e", "Body mass index and the healthy weight for your height."]
    ]]
  ];

  if (!document.querySelector("link[rel~='icon']")) {
    var fav = document.createElement("link");
    fav.rel = "icon"; fav.type = "image/svg+xml"; fav.href = "favicon.svg";
    document.head.appendChild(fav);
  }
  if (!document.querySelector('link[href="app.css"]')) {
    var cs = document.createElement("link");
    cs.rel = "stylesheet"; cs.href = "app.css";
    document.head.appendChild(cs);
  }

  var file = (location.pathname.split("/").pop() || "index.html").toLowerCase();
  if (file.indexOf(".") < 0) file += ".html";   /* clean addresses like /merge-pdf */
  /* language addresses: bn.html / ar.html is the home page, bn-merge-pdf.html / ar-merge-pdf.html is merge-pdf.html */
  var LPAGE = /^(bn|ar|hi|ur)$/.test(window.DPL_FORCE_LANG || "") ? window.DPL_FORCE_LANG : "";
  if (LPAGE && file === LPAGE + ".html") file = "index.html";
  else if (LPAGE && file.indexOf(LPAGE + "-") === 0) file = file.slice(LPAGE.length + 1);
  var hash = (location.hash || "").toLowerCase();
  /* old shared pages (merge-and-jpg#jpg and the like) now have one page per tool: open the right one */
  var OLDPART = { "merge-pdf.html": { "#jpg": "jpg-to-pdf" }, "compress-pdf.html": { "#split": "split-pdf" },
    "compress-image.html": { "#resize": "resize-image", "#convert": "convert-image" },
    "rotate-pdf.html": { "#numbers": "add-page-numbers", "#watermark": "watermark-pdf" },
    "remove-pages.html": { "#extract": "extract-pages" } };
  if (OLDPART[file] && OLDPART[file][hash]) {
    var lastPart = location.pathname.split("/").pop();
    var lpre = (lastPart.match(/^(bn|ar|hi|ur)-/) || [""])[0];
    location.replace(lpre + OLDPART[file][hash] + (/\.html$/.test(lastPart) ? ".html" : ""));
  }
  var isHome = file === "index.html" || file === "";

  var current = null;
  GROUPS.forEach(function (g) {
    g[1].forEach(function (t) {
      var parts = t[1].toLowerCase().split("#");
      if (parts[0] !== file) return;
      if (!current) current = { t: t, g: g[0] };
      if (hash && parts[1] && ("#" + parts[1]) === hash) current = { t: t, g: g[0] };
    });
  });

  function el(tag, cls, html) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html != null) n.innerHTML = html;
    return n;
  }

  var curLang = window.DPL_LANG || "en";
  /* language menu: name in its own script, and a short form for phones */
  var LNAMES = { en: ["English", "EN"], bn: ["বাংলা", "বাং"], ar: ["العربية", "عربي"], hi: ["हिन्दी", "हिं"], ur: ["اردو", "اردو"] };
  if (!LNAMES[curLang]) curLang = "en";
  var langMenu = '<span class="ptlang" data-notr>' +
    '<button class="ptcur" id="dplLang" aria-haspopup="true" aria-expanded="false" title="Language">🌐 ' +
      '<b class="lf">' + LNAMES[curLang][0] + '</b><b class="ls">' + LNAMES[curLang][1] + "</b> ▾</button>" +
    '<span class="ptlist" role="menu">' + ["en", "bn", "ar", "hi", "ur"].map(function (l) {
      return '<button role="menuitem" data-l="' + l + '" lang="' + l + '"' +
             (l === curLang ? ' class="on"' : "") + ">" + LNAMES[l][0] + "</button>";
    }).join("") + "</span></span>";
  var bar = el("div", "appbar");
  bar.innerHTML =
    '<button class="menu" id="dplMenu">☰ <span>Tools</span></button>' +
    '<a class="brand" href="index.html"><img id="dplLogo" src="' + (window.DPL_THEME === "dark" ? "logo-dark.svg" : "logo.svg") + '" alt="DailyPdfLife"></a>' +
    (current ? '<span class="sep"></span><span class="where">' +
      current.g + " · " + current.t[0] + "</span>" : "") +
    '<span class="sp"></span>' +
    '<a class="scanpill' + (file === "scan-to-pdf.html" ? " on" : "") + '" href="scan-to-pdf.html">📷 <span>Scan to PDF</span></a>' +
    '<a class="sos' + (file === "emergency-numbers.html" ? " on" : "") + '" href="emergency-numbers.html" title="Emergency numbers">🆘 <span>Emergency</span></a>' +
    '<button class="thm" id="dplTheme" title="' + (window.DPL_THEME === "dark" ? "Day mode" : "Night mode") + '">' +
      (window.DPL_THEME === "dark" ? "☀️" : "🌙") + "</button>" +
    langMenu;

  var rail = el("nav", "rail");
  var html = '<a class="home' + (isHome ? " on" : "") + '" href="index.html">' +
             '<span class="ic" style="--c:#1b2030">⌂</span>All tools</a>' +
             '<a class="' + (file === "emergency-numbers.html" ? "on" : "") + '" href="emergency-numbers.html" style="color:#c92a2a;font-weight:650">' +
             '<span class="ic" style="--c:#e03131">🆘</span>Emergency numbers</a>' +
             '<a class="' + (file.indexOf("guide") === 0 ? "on" : "") + '" href="guides.html">' +
             '<span class="ic" style="--c:#495057">📘</span>Guides</a>';
  GROUPS.forEach(function (g) {
    html += "<h6>" + g[0] + "</h6>";
    g[1].forEach(function (t) {
      var on = (current && current.t === t) ? "on" : "";
      html += '<a class="' + on + '" href="' + t[1] + '">' +
              '<span class="ic" style="--c:' + t[3] + '">' + t[2] + "</span>" + t[0] + "</a>";
    });
  });
  rail.innerHTML = html;

  /* phone bottom bar: the same four groups as the home page */
  var TABOF = { "PDF tools": "pdf", "Convert": "pdf", "Photo tools": "photo", "Document makers": "docs",
                "Daily tools": "tools", "Calculators": "tools" };
  var curTab = isHome ? (location.hash.slice(1) || "home") : (file === "scan-to-pdf.html" ? "scan" : current ? TABOF[current.g] : "");
  var tabs = el("nav", "dpl-tabs");
  tabs.innerHTML = [["home", "Home", "⌂", "index.html"], ["pdf", "PDF", "📄", "index.html#pdf"],
    ["scan", "Scan", "📷", "scan-to-pdf.html"], ["photo", "Photo", "🖼", "index.html#photo"], ["docs", "Docs", "📝", "index.html#docs"],
    ["tools", "Tools", "🧮", "index.html#tools"]].map(function (x) {
      var on = x[0] === "scan" ? file === "scan-to-pdf.html" : curTab === x[0];
      return '<a data-tab="' + x[0] + '" href="' + x[3] + '" class="' + (x[0] === "scan" ? "scan" : "") + (on ? " on" : "") + '"' +
             '><i>' + x[2] + "</i><span>" + x[1] + "</span></a>";
    }).join("");

  var mask = el("div", "railmask");
  mask.style.cssText =
    "position:fixed;inset:60px 0 0;background:rgba(18,21,28,.3);z-index:8400;display:none";

  var style = el("style");
  style.textContent = [
    ".ptlang{position:relative;display:inline-flex;flex:none}",
    ".ptlang .ptcur{border:0;background:#f1f3f7;color:#374151;padding:8px 12px;font-size:13px;font-weight:650;line-height:1;",
    "cursor:pointer;font-family:inherit;border-radius:999px !important;white-space:nowrap;display:inline-flex;align-items:center;gap:5px}",
    ".ptlang .ptcur b{font-weight:650}.ptlang .ptcur .ls{display:none}",
    ".ptlist{display:none;position:absolute;top:calc(100% + 8px);inset-inline-end:0;min-width:160px;flex-direction:column;gap:2px;",
    "background:#fff;border:1px solid rgba(17,24,39,.1);border-radius:14px;padding:6px;box-shadow:0 14px 34px rgba(16,24,40,.16);z-index:9100}",
    ".ptlang.open .ptlist{display:flex}",
    ".ptlist button{border:0;background:transparent;color:#374151;padding:10px 12px;font-size:15px;font-weight:600;text-align:start;",
    "cursor:pointer;border-radius:10px !important;width:100%}",
    ".ptlist button:hover{background:#f5f6f8}",
    ".ptlist button.on{background:#fdecea;color:#b42318}",
    "html[data-theme=dark] .ptlang .ptcur{background:#232733;color:var(--ink)}",
    "html[data-theme=dark] .ptlist{background:#1b1e26;border-color:#323846}",
    "html[data-theme=dark] .ptlist button{color:#dfe3ea;background:transparent}",
    "html[data-theme=dark] .ptlist button:hover{background:#262a35}",
    "html[data-theme=dark] .ptlist button.on{background:#3a2224;color:#ff8a83}",
    "@media(max-width:640px){.ptlang .ptcur .lf{display:none}.ptlang .ptcur .ls{display:inline}}",
    ".appbar .menu{border:1px solid var(--line);background:#fff;color:var(--ink);border-radius:10px;",
    "padding:7px 11px;font-size:16px;line-height:1;font-weight:650;cursor:pointer;font-family:inherit;",
    "align-items:center;gap:7px}",
    ".appbar .menu span{font-size:13.5px}",
    ".appbar .sos{display:inline-flex;align-items:center;gap:6px;margin-right:10px;padding:7px 14px;border-radius:999px;background:#e03131;color:#fff !important;",
    "text-decoration:none;font-weight:700;font-size:13.5px;box-shadow:0 4px 12px rgba(224,49,49,.3);white-space:nowrap}",
    ".appbar .sos:hover,.appbar .sos.on{background:#c92a2a}",
    ".appbar .scanpill{display:inline-flex;align-items:center;gap:6px;margin-right:10px;padding:7px 14px;border-radius:999px;font-size:14px;font-weight:700;text-decoration:none;color:#fff !important;background:linear-gradient(135deg,#e5322d,#c2185b)}",
    "@media(max-width:900px){.appbar .scanpill{display:none}}",
    "@media(max-width:420px){.appbar .sos{padding:7px 10px;margin-right:6px}.appbar .sos span{display:none}}",
    "@media(max-width:380px){.ptlang .ptcur{padding:8px 9px}.appbar .sos{margin-right:4px}.appbar .brand img{max-width:120px}}",
    "@media(max-width:520px){.appbar .menu span{display:none}}",
    ".appbar .thm{border:0 !important;background:#f1f3f7;width:36px;height:36px;padding:0 !important;border-radius:999px !important;font-size:17px;line-height:36px;margin-right:8px;flex:none}",
    "@media(max-width:420px){.appbar .thm{width:32px;height:32px;font-size:15px;margin-right:4px}}",
    /* Phones: keep the whole top bar on screen. Buttons shrink to icons and the logo gets smaller,
       so the language button is never pushed off the right edge. */
    "@media(max-width:560px){.appbar{gap:6px;padding:0 10px}.appbar .sp{display:none}",
    ".appbar .sos{margin-left:auto;margin-right:0;padding:7px 9px}.appbar .sos span{display:none}",
    ".appbar .thm{margin-right:0}.appbar .dpli-btn{padding:7px 9px}",
    ".appbar .brand{flex:0 1 auto;min-width:0}.appbar .brand img{height:auto;width:auto;max-height:26px;max-width:100%}",
    ".ptlang{flex:none}.ptlang .ptcur{padding:8px 10px}}"
  ].join("");
  document.head.appendChild(style);


  /* Night mode helper: page-specific light panels and dark text are toned down
     at run time. The user's own documents, previews and colour swatches are left as they are. */
  var KEEP = "#cv,#doc,#letter,.paper,canvas,svg,img,video,iframe,[data-keep-light],[data-notr] .page,.dplr-prev,.textLayer,.swatches,.sw";
  function lum(c) {
    var m = c && c.match(/[\d.]+/g); if (!m || m.length < 3) return null;
    var k = c.indexOf("color(") === 0 ? 1 : 255;   /* color(srgb 0.9 0.4 0.3) from color-mix */
    return { l: (0.2126 * m[0] + 0.7152 * m[1] + 0.0722 * m[2]) / k, a: m.length > 3 ? +m[3] : 1 };
  }
  function autoDark(root) {
    if (window.DPL_THEME !== "dark" || !root || !root.querySelectorAll) return;
    var list = [root].concat([].slice.call(root.querySelectorAll("*")));
    list.forEach(function (e) {
      if (e.nodeType !== 1 || e.closest(KEEP) || e.closest(".appbar,.rail,.dpl-tabs")) return;
      if (e.hasAttribute("data-dk") || e.hasAttribute("data-dkt")) return;
      var cs = getComputedStyle(e), bg = lum(cs.backgroundColor);
      var own = (e.getAttribute("style") || "").indexOf("background") >= 0;
      if (bg && bg.a > 0.5 && bg.l > 0.78 && !own && cs.backgroundImage === "none") e.setAttribute("data-dk", "");
    });
    list.forEach(function (e) {
      if (e.nodeType !== 1 || e.closest(KEEP)) return;
      var txt = false;
      for (var n = e.firstChild; n; n = n.nextSibling) if (n.nodeType === 3 && n.nodeValue.trim()) { txt = true; break; }
      if (!txt && !/^(INPUT|SELECT|BUTTON)$/.test(e.tagName)) return;
      var fg = lum(getComputedStyle(e).color); if (!fg || fg.a < 0.2 || fg.l > 0.45) return;
      var x = e, eb = null;
      while (x && x.nodeType === 1) { var b = lum(getComputedStyle(x).backgroundColor); if (b && b.a > 0.5) { eb = b.l; break; } x = x.parentElement; }
      if (eb === null) eb = 0.06;
      if (eb < 0.35) e.setAttribute("data-dkt", "");
    });
  }
  function clearDark() {
    [].forEach.call(document.querySelectorAll("[data-dk],[data-dkt]"), function (e) {
      e.removeAttribute("data-dk"); e.removeAttribute("data-dkt");
    });
  }
  window.DPL_autoDark = autoDark;
  function mount() {
    var kids = [].slice.call(document.body.childNodes).filter(function (n) {
      if (n.nodeType === 1 && (n.tagName === "SCRIPT" || n.tagName === "LINK")) return false;
      if (n.nodeType === 8) return false;
      if (n.nodeType === 3 && !n.nodeValue.trim()) return false;
      return true;
    });

    document.body.insertBefore(bar, document.body.firstChild);
    document.body.appendChild(rail);
    document.body.appendChild(mask);
    document.body.appendChild(tabs);
    document.body.classList.add("has-tabs");

    var shell = el("div", "shell");
    document.body.appendChild(shell);

    /* a page can set its own main heading: <meta name="dpl-h1" content="..."> */
    var h1m = document.querySelector('meta[name="dpl-h1"]');
    var dm = document.querySelector('meta[name="description"]');
    var cm = document.querySelector('meta[name="dpl-crumb"]');
    if (!current && h1m) current = { t: [h1m.content, "", "", "", dm ? dm.content : ""], g: cm ? cm.content : "Calculators" };
    /* the heading may already be in the HTML (scripts/static_h1.py): then it simply moves into place */
    var sph = null;
    kids = kids.filter(function (k) { if (!sph && k.nodeType === 1 && k.classList.contains("phead")) { sph = k; return false; } return true; });
    if (sph) shell.appendChild(sph);
    else if (current) {
      shell.appendChild(el("div", "phead",
        '<div class="crumb">' + current.g + "</div>" +
        "<h1>" + (h1m ? h1m.content : current.t[0]) + "</h1>" +
        "<p>" + current.t[4] + "</p>"));
    }
    kids.forEach(function (k) { shell.appendChild(k); });
    shell.appendChild(el("footer", "sitefoot",
      "<span>\u00a9 2026 DailyPdfLife.com \u00b7 Your files never leave your device.</span>" +
      '<nav><a href="guides.html">Guides</a><a href="about.html">About</a><a href="contact.html">Contact</a>' +
      '<a href="privacy.html">Privacy Policy</a><a href="terms.html">Terms of Use</a></nav>'));

    if (current) {
      var want = current.t[0].toLowerCase().replace(/[^a-z0-9]/g, "");
      /* Arabic, Hindi, Urdu: the box heading is already translated, so compare with the translated name */
      var wantL = (/^(ar|hi|ur)$/.test(curLang) && window.T) ? window.T(current.t[0]).replace(/\s+/g, "") : "";
      [].forEach.call(shell.querySelectorAll(".box h1,.box h2.boxh,.panel h1,.panel h2,.form h2"), function (h) {
        var got = h.textContent.toLowerCase().replace(/[^a-z0-9]/g, "");
        if (got && (got === want || want.indexOf(got) === 0 || got.indexOf(want) === 0)) h.style.display = "none";
        else if (wantL && h.textContent.replace(/\s+/g, "") === wantL) h.style.display = "none";
      });
      /* a box heading that scripts/static_h1.py marked as repeating the page heading: hide it in every language */
      [].forEach.call(shell.querySelectorAll(".box h2.boxh"), function (h) { h.style.display = "none"; });
    }

    /* in Bangla the guides have their own pages */
    if (curLang === "bn") [].forEach.call(document.querySelectorAll('a[href="guides.html"]'), function (a) { a.setAttribute("href", "bn-guides.html"); });

    /* on a Bangla, Arabic, Hindi or Urdu page, keep links to tools and home on that language's addresses */
    if (LPAGE) {
      var hasL = { "index.html": 1 };
      GROUPS.forEach(function (g) { g[1].forEach(function (t) { hasL[t[1].split("#")[0]] = 1; }); });
      [].forEach.call(document.querySelectorAll("a[href]"), function (a) {
        var h = a.getAttribute("href"), m = /^([a-z0-9-]+\.html)(#.*)?$/.exec(h);
        if (m && hasL[m[1]]) a.setAttribute("href", (m[1] === "index.html" ? LPAGE + ".html" : LPAGE + "-" + m[1]) + (m[2] || ""));
      });
    }

    /* on the live site, link to clean addresses (/merge-pdf) so search engines see no redirects */
    if (/(^|\.)dailypdflife\.com$/.test(location.hostname)) {
      [].forEach.call(document.querySelectorAll("a[href]"), function (a) {
        var h = a.getAttribute("href"), m = /^([a-z0-9-]+)\.html(#.*)?$/.exec(h);
        if (m) a.setAttribute("href", (m[1] === "index" ? "/" : m[1]) + (m[2] || ""));
      });
    }

    document.getElementById("dplMenu").onclick = function () {
      rail.classList.toggle("open");
      mask.style.display = rail.classList.contains("open") ? "block" : "none";
    };
    mask.onclick = function () { rail.classList.remove("open"); mask.style.display = "none"; };
    rail.addEventListener("click", function (e) {
      if (e.target.closest("a")) { rail.classList.remove("open"); mask.style.display = "none"; }
    });
    /* fixed-width previews (CV, invoice, letter) are scaled to fit their column */
    var papers = shell.querySelectorAll("#cv,#doc,#letter");
    [].forEach.call(papers, function (el) {
      var box = document.createElement("div");
      box.className = "paper";
      el.parentNode.insertBefore(box, el);
      box.appendChild(el);
    });
    function fitPaper() {
      [].forEach.call(shell.querySelectorAll(".paper"), function (box) {
        var el = box.firstElementChild; if (!el) return;
        el.style.transform = "none";
        var w = el.offsetWidth, avail = box.clientWidth;
        if (!w || !avail) return;
        var k = Math.min(1, avail / w);
        el.style.transform = k < 1 ? "scale(" + k + ")" : "none";
        box.style.height = (el.offsetHeight * k) + "px";
      });
    }
    window.DPL_fitPaper = fitPaper;
    setTimeout(fitPaper, 60);
    window.addEventListener("resize", fitPaper);
    new MutationObserver(function () { clearTimeout(window.__fp); window.__fp = setTimeout(fitPaper, 120); })
      .observe(shell, { childList: true, subtree: true, characterData: true });

    var tb = document.getElementById("dplTheme");
    tb.onclick = function () {
      var x = window.DPL_THEME === "dark" ? "light" : "dark";
      if (window.DPL_setTheme) window.DPL_setTheme(x);
      tb.textContent = x === "dark" ? "☀️" : "🌙";
      document.getElementById("dplLogo").src = x === "dark" ? "logo-dark.svg" : "logo.svg";
      tb.title = window.T ? window.T(x === "dark" ? "Day mode" : "Night mode") : (x === "dark" ? "Day mode" : "Night mode");
    };
    var dkT = null, dkQ = [];
    function runDark() { setTimeout(function () { autoDark(document.body); }, 30); }
    runDark(); window.addEventListener("load", runDark);
    new MutationObserver(function (list) {
      if (window.DPL_THEME !== "dark") return;
      list.forEach(function (m) { [].forEach.call(m.addedNodes, function (n) { if (n.nodeType === 1) dkQ.push(n); });
        if (m.type === "attributes" && m.target.nodeType === 1) { m.target.removeAttribute("data-dk"); m.target.removeAttribute("data-dkt"); dkQ.push(m.target); } });
      clearTimeout(dkT);
      dkT = setTimeout(function () { var q = dkQ; dkQ = []; q.forEach(function (n) { if (n.isConnected) autoDark(n); }); }, 80);
    }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ["class"] });
    document.addEventListener("dpl-theme", function (e) { clearDark(); if (e.detail === "dark") autoDark(document.body); });
    var lw = bar.querySelector(".ptlang"), lb = document.getElementById("dplLang");
    lb.onclick = function (e) {
      e.stopPropagation();
      var open = lw.classList.toggle("open");
      lb.setAttribute("aria-expanded", open ? "true" : "false");
    };
    document.addEventListener("click", function (e) {
      if (!lw.contains(e.target)) { lw.classList.remove("open"); lb.setAttribute("aria-expanded", "false"); }
    });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") lw.classList.remove("open"); });
    [].forEach.call(bar.querySelectorAll(".ptlist button"), function (b) {
      b.onclick = function () {
        lw.classList.remove("open");
        if (b.dataset.l === curLang) return;
        /* guides: go to the same guide in that language (or the English one) */
        if (file.indexOf("guide") === 0) {
          var alt = document.querySelector('link[rel="alternate"][hreflang="' + b.dataset.l + '"]') ||
                    (LPAGE && document.querySelector('link[rel="alternate"][hreflang="en"]'));
          if (alt) {
            try { localStorage.setItem("dpl_lang", b.dataset.l); } catch (e) {}
            location.href = new URL(alt.href).pathname;
            return;
          }
        }
        if (window.DPL_setLang) window.DPL_setLang(b.dataset.l);
      };
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", mount);
  else mount();
})();
