/* DailyPdfLife service worker: makes the site work offline and open fast
   when it is added to the Home Screen. */
const VERSION = "dpl-4c15a85d13";
const CORE = ["about", "add-page-numbers", "age-calculator", "ai-image", "app.css", "bangla-typing", "banner.svg", "barcode-generator", "blur-image", "bmi-calculator", "calendar-maker", "compare-pdf", "compress-image", "compress-pdf", "compress-video", "construction-calculator", "contact", "convert-image", "cover-letter", "crop-image", "crop-pdf", "cropbox.js", "currency-converter", "cv-maker", "date-calculator", "document-copy", "emergency-numbers", "excel-to-pdf", "extract-pages", "favicon.svg", "fill-pdf-forms", "flatten-pdf", "gratuity-calculator", "grayscale-pdf", "guide-bangla-pdf-text-copy-broken", "guide-cv-for-gulf-jobs", "guide-documents-for-visa-iqama-applications", "guide-flat-vs-reducing-rate", "guide-heic-photos-not-opening", "guide-passport-photo-size", "guide-reduce-pdf-size", "guide-saudi-vat-15-percent", "guide-scan-documents-phone", "guide-sign-pdf-on-phone", "guide-unlock-bank-statement-pdf", "guide-zakat-on-gold-and-savings", "guides", "heic-to-jpg", "hijri-converter", "html-to-pdf", "id-card-maker", "image-to-kb", "image-watermark", "./", "install.js", "invoice-maker", "jpg-to-pdf", "lang-bn.js", "lang.js", "loan-calculator", "logo-dark.svg", "logo.svg", "manifest.webmanifest", "meme-maker", "merge-pdf", "nav.js", "ocr", "organize-pdf", "passport-photo", "pdf-editor", "pdf-password", "pdf-to-excel", "pdf-to-jpg", "pdf-to-png", "pdf-to-powerpoint", "pdf-to-text", "pdf-to-word", "pdf-viewer", "percentage-calculator", "photo-collage", "photo-editor", "photo-enhancer", "photo-signature-resizer", "ppt-to-pdf", "prayer-times", "privacy", "qpdf-run.js", "qr-code", "receive-files", "redact-pdf", "remove-bg", "remove-pages", "resize-image", "result.js", "rotate-pdf", "saudi-vat-calculator", "scan-to-pdf", "sign-pdf", "signature-maker", "split-pdf", "stamp-pdf", "terms", "text-on-photo", "translate-arabic-pdf", "uae-vat-calculator", "unicode-bijoy", "unit-converter", "unlock-pdf", "vat-calculator", "video-to-mp3", "watermark-pdf", "word-counter", "word-to-pdf", "zakat-calculator", "zatca-qr", "zip-files", "icon-192.png", "apple-touch-icon.png", "logo.png"];
/* libraries from these hosts never change for the same address, so keep them */
const LIB_HOSTS = ["cdnjs.cloudflare.com", "unpkg.com", "cdn.jsdelivr.net"];
/* big AI models (background removal, OCR languages) are not stored: too large for a phone */
const SKIP = [/@imgly\//, /tesseract/i, /tessdata/i, /googlesyndication|doubleclick|google-analytics|adservice/];

/* the main libraries, saved ahead so the tools also work offline the first time */
const LIBS = [
  "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js",
  "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js",
  "https://unpkg.com/pdf-lib@1.17.1/dist/pdf-lib.min.js",
  "https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js",
  "https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js",
  "https://cdn.jsdelivr.net/npm/mammoth@1.13.0/mammoth.browser.min.js",
  "https://cdn.jsdelivr.net/npm/heic2any@0.0.4/dist/heic2any.min.js",
  "https://cdn.jsdelivr.net/npm/@neslinesli93/qpdf-wasm@0.3.1/dist/qpdf.js",
  "https://cdn.jsdelivr.net/npm/@neslinesli93/qpdf-wasm@0.3.1/dist/qpdf.wasm"
];
self.addEventListener("install", e => {
  const libs = caches.open("dpl-libs").then(c => Promise.all(LIBS.map(u =>
    c.match(u).then(hit => hit || fetch(u, {mode: "cors"}).then(r => { if (r.ok) return c.put(u, r); }).catch(() => {}))
  ))).catch(() => {});
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(CORE.map(u => new Request(u, {cache: "reload"}))))
    .then(() => libs).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith("dpl-") && k !== VERSION && k !== "dpl-libs").map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (SKIP.some(r => r.test(req.url))) return;

  /* pages: open the saved copy at once and fetch a fresh one in the background for next time;
     the first visit, or a page not saved yet, comes from the network (saved copy if offline) */
  if (req.mode === "navigate") {
    const key = stripQuery(req);
    e.respondWith(caches.open(VERSION).then(c => c.match(key).then(hit => {
      const net = fetch(req).then(res => {
        if (res.ok && res.type === "basic" && url.origin === location.origin) c.put(key, res.clone());
        return res;
      });
      if (hit) { e.waitUntil(net.catch(() => {})); return hit; }
      return net.catch(() => c.match("./").then(r => r || Response.error()));
    })));
    return;
  }
  /* libraries: saved copy first */
  if (LIB_HOSTS.includes(url.hostname)) {
    e.respondWith(caches.open("dpl-libs").then(c => c.match(req).then(hit => hit || fetch(req).then(res => {
      if (res.ok || res.type === "opaque") c.put(req, res.clone());
      return res;
    }))));
    return;
  }
  /* our own files: saved copy right away, refresh it in the background */
  if (url.origin === location.origin) {
    e.respondWith(caches.open(VERSION).then(c => c.match(req, {ignoreSearch: true}).then(hit => {
      const net = fetch(req).then(res => { if (res.ok) c.put(req, res.clone()); return res; }).catch(() => hit);
      return hit || net;
    })));
  }
});
/* pages are saved under their clean address (/about, not /about.html) */
function stripQuery(req){ const u = new URL(req.url); u.search = ""; u.hash = ""; u.pathname = u.pathname.replace(/index\.html$/, "").replace(/\.html$/, ""); return u.toString(); }
