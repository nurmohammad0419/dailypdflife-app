/* DailyPdfLife - result panel.
   Nothing downloads on its own: finished files are shown here with a preview
   and a Download button, so the user can review first. */
(function () {
  var css = document.createElement("style");
  css.textContent = [
    ".dplr-mask{position:fixed;inset:0;background:rgba(16,20,30,.55);z-index:12000;display:flex;",
    "align-items:center;justify-content:center;padding:20px;font-family:system-ui,-apple-system,'Segoe UI',Arial,sans-serif}",
    ".dplr{background:#fff;border-radius:18px;max-width:860px;width:100%;max-height:92vh;display:flex;",
    "flex-direction:column;overflow:hidden;box-shadow:0 24px 60px rgba(10,14,24,.35)}",
    ".dplr-top{display:flex;align-items:center;gap:12px;padding:16px 20px;border-bottom:1px solid #eceff5}",
    ".dplr-top h3{margin:0;font-size:17px;flex:1;color:#1f2430;letter-spacing:-.2px}",
    ".dplr-x{border:0;background:#f2f4f9;color:#5a6274;width:34px;height:34px;border-radius:10px;",
    "cursor:pointer;font-size:17px;line-height:1;flex:none;padding:0}",
    ".dplr-x:hover{background:#e6e9f1}",
    ".dplr-body{padding:16px 20px;overflow:auto}",
    ".dplr-prev{background:#f5f6fa;border:1px solid #e6e9f1;border-radius:12px;overflow:hidden;margin-bottom:14px}",
    ".dplr-prev iframe{width:100%;height:60vh;min-height:320px;border:0;display:block;background:#fff}",
    ".dplr-prev img{width:100%;max-height:60vh;object-fit:contain;display:block;background:#fff}",
    ".dplr-pages{max-height:60vh;overflow:auto;padding:12px;display:flex;flex-direction:column;align-items:center;gap:12px}",
    ".dplr-pages canvas{max-width:100%;box-shadow:0 2px 10px rgba(16,20,30,.16);border-radius:4px;background:#fff}",
    ".dplr-more{margin:4px 0 0;font-size:13px;color:#8b90a0}",
    ".dplr-note{margin:26px 0 8px;font-size:14px;color:#6b7283}",
    ".dplr-open{font-size:14px;font-weight:700;color:#e5322d;text-decoration:none;margin-bottom:22px}",
    ".dplr-prev pre{margin:0;padding:14px;max-height:40vh;overflow:auto;white-space:pre-wrap;",
    "font-size:13px;color:#2b2f3a;font-family:ui-monospace,Consolas,monospace}",
    ".dplr-row{display:flex;align-items:center;gap:12px;padding:11px 14px;border:1px solid #e6e9f1;",
    "border-radius:12px;margin-bottom:9px;background:#fff}",
    ".dplr-row .nm{flex:1;min-width:0;font-size:14.5px;color:#1f2430;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}",
    ".dplr-row .sz{font-size:12.5px;color:#8b90a0;flex:none}",
    ".dplr-row.on{border-color:#e5322d;background:#fff6f5}",
    ".dplr-pick{border:0;background:transparent;cursor:pointer;flex:1;display:flex;gap:12px;align-items:center;",
    "text-align:left;padding:0;font-family:inherit;min-width:0}",
    ".dplr-btn{border:0;border-radius:10px;padding:10px 16px;font-size:14px;font-weight:700;cursor:pointer;",
    "font-family:inherit;background:#e5322d;color:#fff;flex:none}",
    ".dplr-btn:hover{filter:brightness(1.07)}",
    ".dplr-btn.ghost{background:#f2f4f9;color:#2b2f3a}",
    ".dplr-foot{display:flex;gap:10px;justify-content:flex-end;padding:14px 20px;border-top:1px solid #eceff5;",
    "background:#fbfcfe;flex-wrap:wrap}",
    ".dplr-btn.print{background:#1c2333;color:#fff}",
    ".dplr-btn.wa{background:#25d366;color:#fff}",
    ".dplr-toast{position:fixed;left:50%;bottom:22px;transform:translateX(-50%);z-index:12001;background:#1b2030;color:#fff;",
    "padding:12px 16px;border-radius:12px;font-size:14px;max-width:92vw;box-shadow:0 10px 30px rgba(0,0,0,.3)}",
    "@media(max-width:600px){.dplr-prev iframe{height:46vh}.dplr-foot{justify-content:stretch}.dplr-foot .dplr-btn{flex:1}}"
  ].join("");
  document.head.appendChild(css);

  function kb(n) {
    return n > 1048576 ? (n / 1048576).toFixed(2) + " MB" : Math.max(1, Math.round(n / 1024)) + " KB";
  }

  function saveBlob(blob, name) {
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url; a.download = name;
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 60000);
  }

  /* iPhone / iPad: the share sheet has "Save to Files", which works better than a download,
     especially when the site is added to the Home Screen */
  var IOS = /iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
  function asFile(blob, name) {
    try { return new File([blob], name, { type: blob.type || guess(name) }); } catch (e) { return null; }
  }
  function canShare(files) {
    if (!IOS || window.DPLNative || !navigator.share || !navigator.canShare) return false;
    try { return files.every(Boolean) && navigator.canShare({ files: files }); } catch (e) { return false; }
  }
  function saveSmart(blob, name) {
    var f = asFile(blob, name);
    if (canShare([f])) {
      navigator.share({ files: [f] }).catch(function (e) { if (!e || e.name !== "AbortError") saveBlob(blob, name); });
    } else saveBlob(blob, name);
  }
  var T = function (s) { return window.T ? window.T(s) : s; };

  /* pdf.js is used for the preview so no browser ever treats it as a download */
  var pdfjsPromise = null;
  function ensurePdfJs() {
    if (window.pdfjsLib) return Promise.resolve(window.pdfjsLib);
    if (pdfjsPromise) return pdfjsPromise;
    pdfjsPromise = new Promise(function (ok, bad) {
      var s = document.createElement("script");
      s.src = "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js";
      s.onload = function () {
        try {
          window.pdfjsLib.GlobalWorkerOptions.workerSrc =
            "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js";
        } catch (e) {}
        ok(window.pdfjsLib);
      };
      s.onerror = function () { bad(); };
      document.head.appendChild(s);
    });
    return pdfjsPromise;
  }

  function pdfPreview(blob, box, url) {
    var wrap = document.createElement("div");
    wrap.className = "dplr-pages";
    box.appendChild(wrap);
    ensurePdfJs().then(function (lib) {
      return blob.arrayBuffer().then(function (buf) {
        return lib.getDocument({isEvalSupported: false, data: buf }).promise;
      }).then(function (pdf) {
        var max = Math.min(pdf.numPages, 12), chain = Promise.resolve();
        for (var i = 1; i <= max; i++) {
          (function (n) {
            chain = chain.then(function () {
              return pdf.getPage(n).then(function (page) {
                var w = wrap.clientWidth || 640;
                var v0 = page.getViewport({ scale: 1 });
                var vp = page.getViewport({ scale: Math.min(2, w / v0.width) });
                var c = document.createElement("canvas");
                c.width = vp.width; c.height = vp.height;
                wrap.appendChild(c);
                return page.render({ canvasContext: c.getContext("2d"), viewport: vp }).promise;
              });
            });
          })(i);
        }
        return chain.then(function () {
          if (pdf.numPages > max) {
            var more = document.createElement("p");
            more.className = "dplr-more";
            more.textContent = "+ " + (pdf.numPages - max) + " more pages in the file";
            wrap.appendChild(more);
          }
        });
      });
    }).catch(function () {
      /* no preview possible (e.g. the file is password-protected) */
      wrap.innerHTML = "";
      var note = document.createElement("p");
      note.className = "dplr-note";
      note.textContent = "Preview is not available for this file.";
      var link = document.createElement("a");
      link.href = url; link.target = "_blank"; link.rel = "noopener";
      link.className = "dplr-open"; link.textContent = "Open in a new tab";
      wrap.appendChild(note); wrap.appendChild(link);
    });
  }

  /* ---------- print ---------- */
  function toast(msg) {
    var d = document.createElement("div"); d.className = "dplr-toast"; d.textContent = msg;
    document.body.appendChild(d); setTimeout(function () { d.remove(); }, 7000);
  }
  function loadImg(src) {
    return new Promise(function (ok, bad) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = bad; i.src = src; });
  }
  /* pages: [{src, w, h}] with w/h in millimetres; printed at that size */
  function printPages(pages) {
    var f = document.createElement("iframe");
    f.setAttribute("aria-hidden", "true");
    f.style.cssText = "position:fixed;right:0;bottom:0;width:1px;height:1px;border:0;opacity:0";
    document.body.appendChild(f);
    var p0 = pages[0], land = p0.w > p0.h;
    var doc = f.contentDocument;
    doc.open();
    doc.write("<!DOCTYPE html><html><head><title>DailyPdfLife</title><style>@page{size:" + (p0.fullPage ? p0.w + "mm " + p0.h + "mm" : (land ? "A4 landscape" : "A4")) +
      ";margin:" + (p0.fullPage ? "0" : "8mm") + "}html,body{margin:0;padding:0}div{page-break-after:always;break-after:page;display:flex;justify-content:center}" +
      "div:last-child{page-break-after:auto;break-after:auto}img{display:block}</style></head><body></body></html>");
    doc.close();
    pages.forEach(function (p) {
      var d = doc.createElement("div"), im = doc.createElement("img");
      im.src = p.src; im.style.width = p.w + "mm"; im.style.height = p.h + "mm";
      d.appendChild(im); doc.body.appendChild(d);
    });
    var imgs = Array.prototype.slice.call(doc.images);
    Promise.all(imgs.map(function (i) { return i.complete ? 0 : new Promise(function (r) { i.onload = i.onerror = r; }); })).then(function () {
      setTimeout(function () {
        try { f.contentWindow.focus(); f.contentWindow.print(); } catch (e) { toast(T("Printing is not available here. Download the file and print it.")); }
        setTimeout(function () { f.remove(); }, 60000);
      }, 150);
    });
  }
  var A4 = [210, 297];
  /* size on paper of an image: A4-shaped images fill the page; others are printed at 300 dpi
     (passport photos and sheets come out at their real size) or shrunk to fit */
  function imageSize(w, h) {
    var r = w / h, a4r = A4[0] / A4[1];
    if (Math.abs(r - a4r) < 0.01 || Math.abs(r - 1 / a4r) < 0.01) return { w: r < 1 ? 210 : 297, h: r < 1 ? 297 : 210, fullPage: true };
    var mw = w / 300 * 25.4, mh = h / 300 * 25.4, land = w > h;
    var maxW = land ? 281 : 194, maxH = land ? 194 : 281;
    var k = Math.min(1, maxW / mw, maxH / mh);
    return { w: +(mw * k).toFixed(2), h: +(mh * k).toFixed(2) };
  }
  function printBlob(blob, name, url) {
    var type = blob.type || guess(name);
    if (/^image\//.test(type)) {
      return loadImg(url).then(function (im) {
        var s = imageSize(im.naturalWidth, im.naturalHeight);
        printPages([{ src: url, w: s.w, h: s.h, fullPage: s.fullPage }]);
      });
    }
    if (/pdf/.test(type) || /\.pdf$/i.test(name)) {
      toast(T("Preparing the pages for printing…"));
      return ensurePdfJs().then(function (lib) {
        return blob.arrayBuffer().then(function (buf) { return lib.getDocument({ isEvalSupported: false, data: buf }).promise; });
      }).then(function (pdf) {
        var n = Math.min(pdf.numPages, 60), out = [], chain = Promise.resolve();
        for (var i = 1; i <= n; i++) (function (k) {
          chain = chain.then(function () {
            return pdf.getPage(k).then(function (page) {
              var v0 = page.getViewport({ scale: 1 }), vp = page.getViewport({ scale: 2.2 });
              var c = document.createElement("canvas"); c.width = vp.width; c.height = vp.height;
              return page.render({ canvasContext: c.getContext("2d"), viewport: vp }).promise.then(function () {
                out.push({ src: c.toDataURL("image/jpeg", 0.92), w: +(v0.width / 72 * 25.4).toFixed(2), h: +(v0.height / 72 * 25.4).toFixed(2), fullPage: true });
              });
            });
          });
        })(i);
        return chain.then(function () { printPages(out); });
      }).catch(function () { toast(T("This file could not be printed. Download it and print it from your PDF app.")); });
    }
    toast(T("This kind of file can't be printed here. Download it first."));
    return Promise.resolve();
  }
  function canPrint(blob, name) {
    if (window.DPLNative) return false;
    var type = blob.type || guess(name);
    return /^image\//.test(type) || /pdf/.test(type) || /\.pdf$/i.test(name);
  }
  /* ---------- save to Google Drive ----------
     Works once a Google OAuth client ID (Web application, with https://dailypdflife.com as an
     authorised JavaScript origin) is filled in below. Scope drive.file: the site can only see
     the files it saves, nothing else in the person's Drive. */
  var GDRIVE_CLIENT = "";
  var gsiPromise = null, gToken = null, gTokenUntil = 0;
  function loadGsi() {
    if (window.google && google.accounts && google.accounts.oauth2) return Promise.resolve();
    if (gsiPromise) return gsiPromise;
    gsiPromise = new Promise(function (ok, bad) {
      var s = document.createElement("script"); s.src = "https://accounts.google.com/gsi/client"; s.async = true;
      s.onload = function () { ok(); }; s.onerror = function () { gsiPromise = null; bad(); };
      document.head.appendChild(s);
    });
    return gsiPromise;
  }
  function driveToken() {
    if (gToken && Date.now() < gTokenUntil) return Promise.resolve(gToken);
    return loadGsi().then(function () {
      return new Promise(function (ok, bad) {
        var c = google.accounts.oauth2.initTokenClient({
          client_id: GDRIVE_CLIENT, scope: "https://www.googleapis.com/auth/drive.file",
          callback: function (r) { if (r && r.access_token) { gToken = r.access_token; gTokenUntil = Date.now() + (r.expires_in - 60) * 1000; ok(gToken); } else bad(r); },
          error_callback: function (e) { bad(e); }
        });
        c.requestAccessToken();
      });
    });
  }
  function saveToDrive(blob, name) {
    toast(T("Saving to Google Drive…"));
    return driveToken().then(function (tok) {
      var meta = new Blob([JSON.stringify({ name: name })], { type: "application/json" });
      var form = new FormData(); form.append("metadata", meta); form.append("file", blob, name);
      return fetch("https://www.googleapis.com/upload/drive/v3/files?uploadType=multipart&fields=id,webViewLink", {
        method: "POST", headers: { Authorization: "Bearer " + tok }, body: form
      }).then(function (r) { if (!r.ok) throw new Error("drive " + r.status); return r.json(); });
    }).then(function (j) {
      toast(T("Saved to your Google Drive") + " ✓");
      if (j.webViewLink) window.open(j.webViewLink, "_blank", "noopener");
    }).catch(function (e) {
      if (e && (e.type === "popup_closed" || e.error === "access_denied")) return;
      gToken = null; toast(T("Could not save to Google Drive. Please try again."));
    });
  }

  /* ---------- share (WhatsApp and other apps) ---------- */
  function canShareFile(f) {
    if (window.DPLNative || !navigator.share || !navigator.canShare || !f) return false;
    try { return navigator.canShare({ files: [f] }); } catch (e) { return false; }
  }
  var MOBILE = /Android|iPhone|iPad|iPod/i.test(navigator.userAgent) || IOS;
  function shareBlob(blob, name) {
    var f = asFile(blob, name);
    if (canShareFile(f)) {
      navigator.share({ files: [f], title: name }).catch(function (e) { if (e && e.name !== "AbortError") toast(T("Sharing did not work. Download the file and send it from WhatsApp.")); });
      return;
    }
    /* computers without a share menu: save the file, open WhatsApp Web, say how to attach it */
    saveBlob(blob, name);
    window.open(MOBILE ? "https://wa.me/" : "https://web.whatsapp.com/", "_blank", "noopener");
    toast(T("The file is saved in Downloads. In WhatsApp, open the chat, press 📎 and choose it."));
  }

  /* items: [{blob, name}] */
  function show(items, title) {
    if (!items || !items.length) return;
    var urls = [];

    var mask = document.createElement("div");
    mask.className = "dplr-mask";
    var box = document.createElement("div");
    box.className = "dplr";
    mask.appendChild(box);

    var top = document.createElement("div");
    top.className = "dplr-top";
    var h = document.createElement("h3");
    h.textContent = title || (items.length > 1 ? "Your files are ready" : "Your file is ready");
    var x = document.createElement("button");
    x.className = "dplr-x"; x.textContent = "✕"; x.title = "Close";
    top.appendChild(h); top.appendChild(x);

    var body = document.createElement("div");
    body.className = "dplr-body";
    var prev = document.createElement("div");
    prev.className = "dplr-prev";
    body.appendChild(prev);

    var rows = [], cur = 0;
    function render(i) {
      var it = items[i];
      cur = i;
      rows.forEach(function (r, k) { r.classList.toggle("on", k === i); });
      prev.innerHTML = "";
      if (!urls[i]) urls[i] = URL.createObjectURL(it.blob);
      var type = it.blob.type || "";
      if (/pdf/.test(type) || /\.pdf$/i.test(it.name)) {
        pdfPreview(it.blob, prev, urls[i]);
      } else if (/^image\//.test(type)) {
        var im = document.createElement("img");
        im.src = urls[i];
        prev.appendChild(im);
      } else if (/text|msword|json/.test(type)) {
        var pre = document.createElement("pre");
        it.blob.slice(0, 20000).text().then(function (t) {
          pre.textContent = t.replace(/<[^>]+>/g, " ").replace(/\s+\n/g, "\n").slice(0, 4000);
        }).catch(function () { pre.textContent = ""; });
        prev.appendChild(pre);
      } else {
        prev.style.display = "none";
      }
    }

    items.forEach(function (it, i) {
      var row = document.createElement("div");
      row.className = "dplr-row";
      var pick = document.createElement("button");
      pick.className = "dplr-pick";
      var nm = document.createElement("span");
      nm.className = "nm"; nm.textContent = it.name;
      var sz = document.createElement("span");
      sz.className = "sz"; sz.textContent = kb(it.blob.size);
      pick.appendChild(nm); pick.appendChild(sz);
      pick.onclick = function () { render(i); };
      var dlb = document.createElement("button");
      dlb.className = "dplr-btn"; dlb.textContent = canShare([asFile(it.blob, it.name)]) ? T("Save / Share") : "Download";
      dlb.onclick = function () { saveSmart(it.blob, it.name); };
      row.appendChild(pick); row.appendChild(dlb);
      body.appendChild(row);
      rows.push(row);
    });

    var foot = document.createElement("div");
    foot.className = "dplr-foot";
    if (items.length > 1) {
      var all = document.createElement("button");
      all.className = "dplr-btn";
      var allFiles = items.map(function (it) { return asFile(it.blob, it.name); });
      var shareAll = canShare(allFiles);
      all.textContent = shareAll ? T("Save / Share all") : "Download all";
      all.onclick = function () {
        if (shareAll) {
          navigator.share({ files: allFiles }).catch(function () {});
          return;
        }
        items.forEach(function (it, i) {
          setTimeout(function () { saveBlob(it.blob, it.name); }, i * 450);
        });
      };
      foot.appendChild(all);
    }
    if (items.some(function (it) { return canPrint(it.blob, it.name); })) {
      var pb = document.createElement("button");
      pb.className = "dplr-btn print"; pb.textContent = "🖨 " + T("Print");
      pb.onclick = function () {
        var it = items[cur];
        if (!canPrint(it.blob, it.name)) { toast(T("This kind of file can't be printed here. Download it first.")); return; }
        if (!urls[cur]) urls[cur] = URL.createObjectURL(it.blob);
        printBlob(it.blob, it.name, urls[cur]);
      };
      foot.appendChild(pb);
    }
    if (GDRIVE_CLIENT && !window.DPLNative) {
      var gb = document.createElement("button");
      gb.className = "dplr-btn ghost"; gb.textContent = "☁ " + T("Google Drive");
      gb.onclick = function () { saveToDrive(items[cur].blob, items[cur].name); };
      foot.appendChild(gb);
    }
    if (!window.DPLNative) {
      var wb = document.createElement("button");
      wb.className = "dplr-btn wa"; wb.textContent = canShareFile(asFile(items[0].blob, items[0].name)) ? "📤 " + T("WhatsApp / Share") : "💬 " + T("Send on WhatsApp");
      wb.onclick = function () { shareBlob(items[cur].blob, items[cur].name); };
      foot.appendChild(wb);
    }
    var close = document.createElement("button");
    close.className = "dplr-btn ghost";
    close.textContent = "Close";
    foot.appendChild(close);

    box.appendChild(top); box.appendChild(body); box.appendChild(foot);
    document.body.appendChild(mask);
    render(0);

    function bye() {
      mask.remove();
      urls.forEach(function (u) { if (u) URL.revokeObjectURL(u); });
      document.removeEventListener("keydown", esc);
    }
    function esc(e) { if (e.key === "Escape") bye(); }
    x.onclick = bye; close.onclick = bye;
    mask.onclick = function (e) { if (e.target === mask) bye(); };
    document.addEventListener("keydown", esc);
  }

  window.DPLResult = {
    show: show,
    /* convenience: bytes/blob + name, with an optional mime type */
    file: function (data, name, type) {
      var blob = (data instanceof Blob) ? data : new Blob([data], { type: type || guess(name) });
      show([{ blob: blob, name: name }]);
    },
    files: function (list, title) { show(list, title); },
    save: saveSmart
  };

  function guess(name) {
    if (/\.pdf$/i.test(name)) return "application/pdf";
    if (/\.png$/i.test(name)) return "image/png";
    if (/\.jpe?g$/i.test(name)) return "image/jpeg";
    if (/\.txt$/i.test(name)) return "text/plain;charset=utf-8";
    if (/\.docx?$/i.test(name)) return "application/msword";
    return "application/octet-stream";
  }
})();
