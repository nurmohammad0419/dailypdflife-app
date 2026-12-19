# Guide text for tool pages, part 8: one page per tool for the tools that used to share a page
# (merge-and-jpg, split-and-compress, image-tools, more-tools, and Extract from remove-pages).
# Each entry: title, desc, sections [(heading, html)], faq [(q, a)], related [(label, href)]
G = {}

G["merge-pdf.html"] = dict(
 title="Merge PDF Free – Combine PDF Files Online, No Upload | DailyPdfLife",
 desc="Join several PDF files into one document in the order you choose. Free, no sign-up, and your files never leave your phone or computer.",
 sections=[
  ("About Merge PDF", "<p><b>Merge PDF</b> joins several PDF files into a single document. It is the quickest answer when an office, embassy, employer or online portal asks you to send “one PDF file”: put your application form, passport copy, Iqama or ID copy, certificates and letters together and send them as one. The pages are copied exactly as they are, so text stays sharp and can still be selected and searched. Everything happens in your browser, so even private documents stay on your own device.</p>"),
  ("How to merge PDF files", "<ol><li>Tap the file button and choose the PDFs you want to join. On a computer, hold Ctrl (or Cmd on a Mac) to pick several at once.</li><li>The files are joined in the order you pick them, so choose the first document first.</li><li>Tap <b>Merge PDF</b> and save the combined file.</li></ol><p>Need to change the page order afterwards, turn a page, or drop one? Open the merged file in <a href=\"organize-pdf.html\">Organize PDF</a>.</p>"),
  ("Tips", "<p>If the merged file is too big for email or an upload form, run it through <a href=\"compress-pdf.html\">Compress PDF</a>. Photos of paper pages are best turned into a PDF first with <a href=\"scan-to-pdf.html\">Scan to PDF</a> or <a href=\"jpg-to-pdf.html\">JPG to PDF</a>, then merged with your other documents. A password-protected PDF has to be opened first with <a href=\"unlock-pdf.html\">Unlock PDF</a> (you need to know its password).</p>"),
 ],
 faq=[
  ("Is there a limit on the number of files?", "There is no fixed limit. Very large files depend on the memory of your device; most phones handle dozens of normal documents easily."),
  ("Will merging reduce the quality?", "No. Pages are copied as they are, so text stays sharp and selectable."),
  ("Can I merge password-protected PDFs?", "Remove the password first with Unlock PDF (you need to know the password), then merge."),
  ("Are my files uploaded?", "No. The files are joined on your own phone or computer."),
 ],
 related=[("Organize PDF", "organize-pdf.html"), ("Compress PDF", "compress-pdf.html"), ("JPG to PDF", "jpg-to-pdf.html")])

G["jpg-to-pdf.html"] = dict(
 title="JPG to PDF Free – Convert Photos & Images to PDF | DailyPdfLife",
 desc="Turn one or more JPG or PNG images into a PDF, one image per page. Free, quick and private: nothing is uploaded.",
 sections=[
  ("About JPG to PDF", "<p><b>JPG to PDF</b> turns photos and screenshots into a proper PDF document, with each image on its own page. Use it to send photographed receipts, certificates, payslips, handwritten notes or screenshots as one tidy file instead of many loose pictures. It accepts JPG and PNG images and works right in your browser, so your pictures are not uploaded anywhere.</p>"),
  ("How to convert images to PDF", "<ol><li>Tap the file button and choose one or more JPG or PNG images.</li><li>They are added in the order you pick them, so choose the first page first.</li><li>Tap <b>Convert to PDF</b> and save the file. Share it by email or WhatsApp like any other PDF.</li></ol>"),
  ("Photos of paper pages", "<p>If your images are photos of paper documents, <a href=\"scan-to-pdf.html\">Scan to PDF</a> also straightens the page and cleans the background so it looks like a real scan. iPhone HEIC photos should first be changed with <a href=\"heic-to-jpg.html\">HEIC to JPG</a>. To add the new PDF to other documents, use <a href=\"merge-pdf.html\">Merge PDF</a>.</p>"),
 ],
 faq=[
  ("How many images can I put in one PDF?", "As many as your device's memory allows; dozens of normal photos are fine on most phones."),
  ("Can I use PNG screenshots?", "Yes. JPG and PNG both work, and each image becomes one page."),
  ("The PDF is too big to send. What can I do?", "Make it smaller with Compress PDF, or reduce the photos first with Compress image."),
  ("Are my photos uploaded?", "No. The PDF is made on your own device."),
 ],
 related=[("Scan to PDF", "scan-to-pdf.html"), ("Merge PDF", "merge-pdf.html"), ("Compress image", "compress-image.html")])

G["split-pdf.html"] = dict(
 title="Split PDF Free – Separate Pages or Page Ranges Online | DailyPdfLife",
 desc="Split a PDF into one file per page, or pull out the page ranges you type, such as 1-3, 5, 8-10. Free, private, nothing uploaded.",
 sections=[
  ("About Split PDF", "<p><b>Split PDF</b> breaks a document apart. You can save every page as its own file, or type the pages you want, such as <code>1-3, 5, 8-10</code>, and get just those. It is handy when a long scan holds several separate documents, or when a form asks for each document as its own file. The original file is not changed, and nothing is uploaded.</p>"),
  ("How to split a PDF", "<ol><li>Choose your PDF.</li><li>Pick <b>Every page as its own file</b>, or choose <b>Specific pages</b> and type the pages you want, for example <code>1-3, 5, 8-10</code>.</li><li>Tap <b>Split PDF</b> and save the new files.</li></ol>"),
  ("Related jobs", "<p>To see the pages as pictures and tap the ones you want, use <a href=\"extract-pages.html\">Extract pages</a>. To delete a few pages and keep the rest, use <a href=\"remove-pages.html\">Remove pages</a>. To put files back together, use <a href=\"merge-pdf.html\">Merge PDF</a>.</p>"),
 ],
 faq=[
  ("Can I split out just one page?", "Yes. Choose Specific pages and type the page number, for example 4."),
  ("Does splitting change the quality?", "No. Pages are copied exactly as they are."),
  ("Is my file uploaded anywhere?", "No. Splitting happens on your own device."),
 ],
 related=[("Extract pages", "extract-pages.html"), ("Remove pages", "remove-pages.html"), ("Merge PDF", "merge-pdf.html")])

G["compress-pdf.html"] = dict(
 title="Compress PDF Free – Reduce PDF File Size Online | DailyPdfLife",
 desc="Make a PDF smaller for email and upload portals: light, medium or heavy compression. Free, no sign-up, and the file never leaves your device.",
 sections=[
  ("About Compress PDF", "<p><b>Compress PDF</b> makes a PDF file smaller so it fits email attachment limits and the upload limits of government, visa, bank and job portals, which often ask for files under 1 MB or 2 MB. It works in your browser, so private documents such as passports, bank statements and contracts are never uploaded.</p>"),
  ("How to compress a PDF", "<ol><li>Choose your PDF.</li><li>Pick a level: <b>Light</b> keeps the best quality, <b>Medium</b> is the best balance for most files, and <b>Heavy</b> makes the smallest file.</li><li>Tap <b>Compress PDF</b>. The new size is shown so you can compare it with the original, then save.</li></ol>"),
  ("Tips for the smallest file", "<p>Compression works best on PDFs made from scans and photos, because the pictures inside can be stored more efficiently. A PDF that is mostly typed text is usually small already and will shrink less. Start with Medium and only try Heavy if the file is still too big. Removing pages you don't need with <a href=\"remove-pages.html\">Remove pages</a> also helps. For a photo rather than a PDF, use <a href=\"compress-image.html\">Compress image</a> or <a href=\"image-to-kb.html\">Resize image to KB</a>.</p>"),
 ],
 faq=[
  ("Does compressing a PDF reduce quality?", "Light and Medium keep text sharp and photos clear for normal viewing. Heavy compression lowers image quality more to reach the smallest size."),
  ("Why did my file barely get smaller?", "It probably contains mostly text, which is already compact. Scanned or photo-heavy PDFs shrink the most."),
  ("How do I get a PDF under 1 MB?", "Try Medium first, then Heavy. If it is still too big, remove pages you don't need or split it into two files."),
  ("Is my file uploaded anywhere?", "No. Compression happens on your own device."),
 ],
 related=[("Merge PDF", "merge-pdf.html"), ("Split PDF", "split-pdf.html"), ("Compress image", "compress-image.html")])

G["compress-image.html"] = dict(
 title="Compress Image Free – Reduce JPG & PNG Size Online | DailyPdfLife",
 desc="Make photos smaller in file size while keeping them sharp. Choose the quality, compare old and new size. Free, and nothing is uploaded.",
 sections=[
  ("About Compress image", "<p><b>Compress image</b> makes a photo's file size smaller while keeping the picture sharp. Smaller photos send faster on WhatsApp and email, take less space on your phone, and fit the size limits of online forms. You can compress several images at once, and everything runs in your browser.</p>"),
  ("How to compress an image", "<ol><li>Choose one or more photos.</li><li>Set the quality. 70% usually cuts the size a lot with no visible change; lower it for an even smaller file.</li><li>Tap <b>Compress</b>, compare the old and new size, then save.</li></ol>"),
  ("Need an exact size?", "<p>If a form says “under 50 KB” or “under 100 KB”, <a href=\"image-to-kb.html\">Resize image to KB</a> finds the right quality for you. To change the width and height, use <a href=\"resize-image.html\">Resize image</a>. For iPhone HEIC photos, use <a href=\"heic-to-jpg.html\">HEIC to JPG</a> first.</p>"),
 ],
 faq=[
  ("Will compressing reduce quality?", "At around 70% the change is hard to see. Very low settings make the picture blurry."),
  ("How can I get a photo under 100 KB?", "Make it narrower with Resize image, for example 800 pixels wide, then compress at 60-70%. Or use Resize image to KB."),
  ("Are my images uploaded?", "No, all processing happens on your device."),
 ],
 related=[("Resize image to KB", "image-to-kb.html"), ("Resize image", "resize-image.html"), ("Convert image", "convert-image.html")])

G["resize-image.html"] = dict(
 title="Resize Image Free – Change Photo Size in Pixels or % | DailyPdfLife",
 desc="Resize photos by percentage or to exact pixels, keeping the shape so nothing is stretched. Free, fast and private in your browser.",
 sections=[
  ("About Resize image", "<p><b>Resize image</b> changes a photo's width and height, either by a percentage such as 50% or to exact pixels such as 600 × 600. Many online application portals ask for pictures of a certain pixel size, and smaller pictures also make much smaller files. You can resize several images at once, and nothing is uploaded.</p>"),
  ("How to resize an image", "<ol><li>Choose one or more photos.</li><li>Pick <b>By percentage</b> and type a number, or pick <b>In pixels</b> and type the width and height.</li><li>Keep <b>Keep aspect ratio</b> ticked so the picture isn't stretched.</li><li>Tap <b>Resize</b> and save.</li></ol>"),
  ("Tips", "<p>To cut out part of the picture instead, use <a href=\"crop-image.html\">Crop image</a>. For a passport or visa photo of an exact size, <a href=\"passport-photo.html\">Passport photo</a> does the measuring for you. After resizing, <a href=\"compress-image.html\">Compress image</a> makes the file even smaller.</p>"),
 ],
 faq=[
  ("Will the picture look stretched?", "Not if Keep aspect ratio is ticked: the other side is worked out for you."),
  ("Can I make a small photo bigger?", "Yes, up to 500%, but a small photo made bigger will look softer."),
  ("Are my images uploaded?", "No, resizing happens on your own device."),
 ],
 related=[("Crop image", "crop-image.html"), ("Compress image", "compress-image.html"), ("Passport photo", "passport-photo.html")])

G["convert-image.html"] = dict(
 title="Convert Image Free – JPG to PNG, PNG to JPG, WEBP | DailyPdfLife",
 desc="Convert pictures between JPG, PNG and WEBP in one tap, several at once. Free, private, no upload.",
 sections=[
  ("About Convert image", "<p><b>Convert image</b> changes a picture's format between JPG, PNG and WEBP. Some websites and forms accept only JPG, some apps save WEBP pictures that other apps can't open, and logos and screenshots often look best as PNG. You can convert several images at once in your browser.</p>"),
  ("How to convert an image", "<ol><li>Choose one or more pictures.</li><li>Pick the new format: PNG, JPG or WEBP.</li><li>Tap <b>Convert</b> and save.</li></ol>"),
  ("Which format should I use?", "<p>JPG is best for photos and is accepted almost everywhere. PNG is best for screenshots, logos and pictures with text, and keeps transparent backgrounds. WEBP gives small files for websites. iPhone HEIC photos are changed with <a href=\"heic-to-jpg.html\">HEIC to JPG</a>, and a picture can become a PDF with <a href=\"jpg-to-pdf.html\">JPG to PDF</a>.</p>"),
 ],
 faq=[
  ("Does converting to PNG make the photo better?", "No. PNG keeps the current quality but makes photos bigger. Use it for graphics and screenshots."),
  ("Why does my PNG lose its transparent background as JPG?", "JPG can't store transparency, so the background becomes solid. Keep it as PNG or WEBP."),
  ("Are my images uploaded?", "No, converting happens on your own device."),
 ],
 related=[("HEIC to JPG", "heic-to-jpg.html"), ("Compress image", "compress-image.html"), ("JPG to PDF", "jpg-to-pdf.html")])

G["rotate-pdf.html"] = dict(
 title="Rotate PDF Free – Turn PDF Pages Online | DailyPdfLife",
 desc="Turn PDF pages that were scanned sideways or upside down: 90° right, 180° or 90° left, all pages or the ones you choose. Free, no upload.",
 sections=[
  ("About Rotate PDF", "<p><b>Rotate PDF</b> turns pages that were scanned sideways or upside down, so the document reads the right way on every screen. You can turn all pages, or only the pages you type, such as <code>1, 3-5</code>. Only the direction changes: text and pictures stay exactly the same, and the file stays on your device.</p>"),
  ("How to rotate a PDF", "<ol><li>Choose your PDF.</li><li>Pick 90° right, 180° (upside down) or 90° left.</li><li>To turn only some pages, type them, for example <code>2, 4-6</code>. Leave it empty to turn every page.</li><li>Tap <b>Rotate</b> and save.</li></ol>"),
  ("Related jobs", "<p>To turn pages one by one while seeing them, or to change their order, use <a href=\"organize-pdf.html\">Organize PDF</a>. To add numbers to the pages, use <a href=\"add-page-numbers.html\">Add page numbers</a>.</p>"),
 ],
 faq=[
  ("Will rotating change the quality of my PDF?", "No. Only the page direction changes; the text and images stay exactly the same."),
  ("Can I rotate only one page?", "Yes. Type that page's number in the pages box."),
  ("Are my files uploaded?", "No, rotating happens on your own device."),
 ],
 related=[("Organize PDF", "organize-pdf.html"), ("Add page numbers", "add-page-numbers.html"), ("Watermark PDF", "watermark-pdf.html")])

G["add-page-numbers.html"] = dict(
 title="Add Page Numbers to PDF Free – Online | DailyPdfLife",
 desc="Put a number on every page of a PDF, at the bottom or top, as 1, 2, 3 or “Page 1 of 10”. Free and private, nothing uploaded.",
 sections=[
  ("About Add page numbers", "<p><b>Add page numbers</b> writes a number on every page of a PDF. Choose where it goes, such as bottom centre, bottom right, bottom left or top centre, and the style: plain numbers like 1, 2, 3, or “Page 1 of 10”. Numbered pages make long reports, applications and contracts easy to check and refer to.</p>"),
  ("How to add page numbers", "<ol><li>Choose your PDF.</li><li>Pick the position and the style.</li><li>Tap <b>Add Numbers</b> and save the new file.</li></ol>"),
  ("Tips", "<p>Numbering starts from the first page. If you don't want a number on a cover page, take the cover off first with <a href=\"remove-pages.html\">Remove pages</a>, number the rest, then put them back together with <a href=\"merge-pdf.html\">Merge PDF</a>.</p>"),
 ],
 faq=[
  ("Can I start page numbering from a different number?", "The tool numbers from the first page. Remove or split off a cover page first if you want numbering to start later."),
  ("Will the numbers cover my text?", "They are placed in the page margin. If a page has text right at the edge, try the top position instead."),
  ("Are my files uploaded?", "No, the numbers are added on your own device."),
 ],
 related=[("Rotate PDF", "rotate-pdf.html"), ("Watermark PDF", "watermark-pdf.html"), ("PDF editor", "pdf-editor.html")])

G["watermark-pdf.html"] = dict(
 title="Watermark PDF Free – Add Text Watermark Online | DailyPdfLife",
 desc="Write a word such as DRAFT, COPY or CONFIDENTIAL across every page of a PDF, in grey, red or blue, light to strong. Free, no upload.",
 sections=[
  ("About Watermark PDF", "<p><b>Watermark PDF</b> writes a word such as DRAFT, COPY, CONFIDENTIAL or your company name across every page of a PDF. Choose the colour and how strong it looks. A watermark shows clearly that a document is a draft or a copy, and makes a passport or ID copy harder to misuse if you write what it is for, such as “For bank account only”.</p>"),
  ("How to watermark a PDF", "<ol><li>Choose your PDF and type the watermark text.</li><li>Pick a colour (grey, red or blue) and a strength (light, medium or strong).</li><li>Tap <b>Add Watermark</b> and save the new file.</li></ol>"),
  ("Tips", "<p>A light watermark keeps the document easy to read. For a stamp such as PAID or APPROVED, or a company seal image, use <a href=\"stamp-pdf.html\">Stamp PDF</a>. To watermark a photo instead of a PDF, use <a href=\"image-watermark.html\">Image watermark</a>.</p>"),
 ],
 faq=[
  ("Can the watermark be removed later?", "The watermark is written onto every page of the saved file, so keep your original if you may need a clean copy."),
  ("Can I write the watermark in Bangla or Arabic?", "For now the text box takes English letters. Use Stamp PDF with an image if you need another script."),
  ("Are my files uploaded?", "No, the watermark is added on your own device."),
 ],
 related=[("Stamp PDF", "stamp-pdf.html"), ("Image watermark", "image-watermark.html"), ("Add page numbers", "add-page-numbers.html")])

G["extract-pages.html"] = dict(
 title="Extract Pages from PDF Free – Save Selected Pages | DailyPdfLife",
 desc="See every page of your PDF, tap the ones you need and save only those as a new PDF, or each page as its own file. Free and private.",
 sections=[
  ("About Extract pages", "<p><b>Extract pages</b> shows all the pages of your PDF so you can tap exactly the ones you want and save only those as a new file, or each page as its own PDF. Send just the signed page of a contract, only the page of a bank statement with one transaction, or one certificate out of a long scan. Your original file is never changed.</p>"),
  ("How to extract pages", "<ol><li>Choose your PDF.</li><li>Tap the pages you want, type them (for example <code>1, 3, 5-8</code>), or use the quick buttons: odd pages, even pages, first page, last page.</li><li>Tick <b>Each page as its own PDF</b> if you want separate files.</li><li>Tap the save button.</li></ol>"),
  ("Remove instead of extract", "<p>To delete a few pages and keep everything else, switch to <a href=\"remove-pages.html\">Remove pages</a>. To split by typed page ranges without seeing the pages, use <a href=\"split-pdf.html\">Split PDF</a>.</p>"),
 ],
 faq=[
  ("What is the difference between remove and extract?", "Remove keeps everything except the pages you select. Extract keeps only the pages you select."),
  ("Can I extract pages from a password-protected PDF?", "Open it first with Unlock PDF (you need to know the password)."),
  ("Are my files uploaded?", "No, it all happens on your device."),
 ],
 related=[("Remove pages", "remove-pages.html"), ("Split PDF", "split-pdf.html"), ("Merge PDF", "merge-pdf.html")])
