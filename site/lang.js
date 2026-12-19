/* Day / night theme: follows the phone or computer until the person picks one. */
(function () {
  var t = null;
  try { t = localStorage.getItem("dpl_theme"); } catch (e) {}
  if (t !== "dark" && t !== "light") {
    try { t = matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"; } catch (e) { t = "light"; }
  }
  function paint(x) {
    document.documentElement.setAttribute("data-theme", x);
    var m = document.querySelector('meta[name="theme-color"]');
    if (m) m.setAttribute("content", x === "dark" ? "#12141a" : "#ffffff");
  }
  paint(t);
  window.DPL_THEME = t;
  window.DPL_setTheme = function (x) {
    try { localStorage.setItem("dpl_theme", x); } catch (e) {}
    window.DPL_THEME = x; paint(x);
    document.dispatchEvent(new CustomEvent("dpl-theme", { detail: x }));
  };
})();
/* DailyPdfLife - language switch.
   The pages are written in English; Bangla, Arabic, Hindi or Urdu is applied on the fly when chosen. */
(function () {

  /* short words translated only when they are the whole text of an element, so they never change longer sentences */

  var saved = null;
  try { saved = localStorage.getItem("dpl_lang"); } catch (e) {}
  /* English, Bangla, Arabic, Hindi, Urdu. A language address (bn-*.html, ar-*.html ...) always shows
     its language; elsewhere the saved choice is used, and English is the default */
  var LANGS = ["en", "bn", "ar", "hi", "ur"];
  var lang = window.DPL_FORCE_LANG || ((LANGS.indexOf(saved) > 0) ? saved : "en");
  var RTL = lang === "ar" || lang === "ur";
  window.DPL_LANG = lang;
  window.DPL_LANGS = LANGS;
  window.DPL_RTL = RTL;
  /* for dates and times shown by the tools (Gregorian calendar, 0-9 digits) */
  window.DPL_LOCALE = { en: "en-GB", bn: "bn-BD", ar: "ar-SA-u-ca-gregory-nu-latn", hi: "hi-IN", ur: "ur-PK-u-nu-latn" }[lang];
  document.documentElement.setAttribute("data-lang", lang);
  document.documentElement.lang = lang;
  document.documentElement.dir = RTL ? "rtl" : "ltr";

  window.DPL_setLang = function (l) {
    try { localStorage.setItem("dpl_lang", l); } catch (e) {}
    /* on the website, go to the page's own address in that language when it has one */
    var alt = document.querySelector('link[rel="alternate"][hreflang="' + l + '"]');
    if (alt && /(^|\.)dailypdflife\.com$/.test(location.hostname) && alt.href.split("#")[0] !== location.href.split("#")[0]) {
      location.href = alt.href + location.hash; return;
    }
    location.reload();
  };

  function identity(s) { return s; }

  if (lang === "en") { window.T = identity; return; }   /* English: nothing to do */

  /* the words of each language live in lang-bn.js, lang-ar.js, lang-hi.js, lang-ur.js (loaded only when needed) */
  var DICT = null, X = null, rx = null;
  if (!(window.DPL_DICTS && window.DPL_DICTS[lang])) {
    if (document.readyState === "loading") document.write('<script src="lang-' + lang + '.js"><\/script>');
    else { var sc = document.createElement("script"); sc.src = "lang-" + lang + ".js"; sc.onload = function () { if (document.body) sweep(document.body); }; document.head.appendChild(sc); }
  }
  function ready() {
    if (rx) return true;
    if (!DICT) { var D = window.DPL_DICTS && window.DPL_DICTS[lang]; if (!D) return false; DICT = D.d; X = D.x; }
    var keys = Object.keys(DICT).sort(function (a, b) { return b.length - a.length; });
    rx = new RegExp(keys.map(function (k) {
      return k.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    }).join("|"), "g");
    return true;
  }

  /* Arabic, Hindi, Urdu: text already written in that script is left as it is (never translated twice) */
  var OWN = lang === "hi" ? /[\u0900-\u097F]/ : (lang === "ar" || lang === "ur") ? /[\u0600-\u06FF]/ : null;
  function tr(s) {
    if (!s || !ready()) return s;
    if (OWN && OWN.test(s)) return s;
    var k = s.trim();
    if (X.hasOwnProperty(k)) return s.replace(k, X[k]);
    if (lang === "bn") return s.replace(rx, function (m) { return DICT[m]; });
    /* Arabic, Hindi, Urdu: an English word inside a longer word is left alone (iPhone is not i + Phone) */
    return s.replace(rx, function (m, at, all) {
      if (LAT.test(m.charAt(0)) && NB.test(all.charAt(at - 1))) return m;
      if (LAT.test(m.charAt(m.length - 1)) && NB.test(all.charAt(at + m.length))) return m;
      return DICT[m];
    });
  }
  var LAT = /[A-Za-z]/, NB = /[A-Za-z\/]/;   /* NB: a folder name like Download/DailyPdfLife stays */
  window.T = tr;

  var ATTRS = ["placeholder", "title", "alt", "aria-label"];
  /* text this script already translated is not translated a second time (Arabic, Hindi, Urdu) */
  var DONE = (lang !== "bn" && typeof WeakMap === "function") ? new WeakMap() : null;

  function node(n) {
    if (n.nodeType === 3) {
      if (DONE && DONE.get(n) === n.nodeValue) return;   /* already in the chosen language */
      var v = tr(n.nodeValue);
      if (v !== n.nodeValue) n.nodeValue = v;
      if (DONE) DONE.set(n, n.nodeValue);
      return;
    }
    if (n.nodeType !== 1) return;
    var tag = n.tagName;
    if (tag === "SCRIPT" || tag === "STYLE") return;
    if (n.hasAttribute && n.hasAttribute("data-notr")) return;   /* the user's own document */
    for (var i = 0; i < ATTRS.length; i++) {
      var a = n.getAttribute && n.getAttribute(ATTRS[i]);
      if (a) { var t = tr(a); if (t !== a) n.setAttribute(ATTRS[i], t); }
    }
    if (tag === "INPUT" && (n.type === "button" || n.type === "submit") && n.value) n.value = tr(n.value);
    if (tag === "TEXTAREA") return;            /* keep what the user typed */
    for (var c = n.firstChild; c; c = c.nextSibling) node(c);
  }
  function sweep(root) {
    try {
      var el = root && (root.nodeType === 3 ? root.parentNode : root);
      if (el && el.closest && el.closest("[data-notr]")) return;
      node(root);
    } catch (e) {}
  }

  function start() {
    /* the word list (lang-xx.js) may arrive a moment later: wait for it, then translate the page */
    if (!ready()) { var tries = 0; (function wait() { if (ready()) start(); else if (tries++ < 200) setTimeout(wait, 25); })(); return; }
    document.title = tr(document.title);
    sweep(document.body);
    try {
      new MutationObserver(function (list) {
        for (var i = 0; i < list.length; i++) {
          var m = list[i];
          if (m.type === "characterData" || m.type === "attributes") { sweep(m.target); continue; }
          for (var j = 0; j < m.addedNodes.length; j++) sweep(m.addedNodes[j]);
        }
      }).observe(document.documentElement, {
        childList: true, subtree: true, characterData: true,
        attributes: true, attributeFilter: ATTRS
      });
    } catch (e) {}
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
