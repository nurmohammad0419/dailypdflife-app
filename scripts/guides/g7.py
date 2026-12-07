# Guide text, part 7 (December 2026 tools)
from g4 import T
G = {}

G["zatca-qr.html"] = T(
 "ZATCA QR Code Generator for Saudi E-Invoices (Fatoora) – Free | DailyPdfLife",
 "Make the ZATCA e-invoice QR code for a simplified tax invoice: seller name, VAT number, date and time, total with VAT and VAT amount, encoded as TLV Base64. Download it as PNG or copy the text.",
 ("About the ZATCA QR code", "<p>In Saudi Arabia every simplified tax invoice, the kind a shop, café or workshop gives to a customer, must carry a QR code. When the customer scans it with the ZATCA VAT app, it shows five details: the seller's name, the seller's VAT registration number, the date and time of the invoice, the invoice total including VAT and the VAT amount. Inside the code these five values are stored in a format called TLV (tag, length, value) and then written as Base64 text. This tool builds that text exactly to the format and draws the QR code, so you can print it on an invoice or add it to a template.</p>"),
 ("How to make the QR code", "<ol><li>Type the seller name as it is registered with ZATCA. Arabic and English both work.</li><li>Enter the 15-digit VAT number. It starts and ends with 3.</li><li>Check the invoice date and time.</li><li>Enter the total including VAT. Tap <b>15% of total</b> to work out the VAT part automatically, or type it yourself.</li><li>Download the QR code as a PNG, or copy the Base64 text into your own system. The table under the code shows what a scanner will read.</li></ol>"),
 "Phase 1 and Phase 2",
 "<p>This tool makes the five-field QR code from the first phase of Saudi e-invoicing. In the second phase (integration), ZATCA calls businesses in waves; once yours is called, invoices must be issued by an e-invoicing system connected to ZATCA, and that system adds a signed QR code with more fields. Your seller name and VAT number are remembered on this device only, so the next invoice is quicker. To make a full invoice, use the <a href=\"invoice-maker.html\">Invoice &amp; quotation</a> maker and add this QR code to it.</p>",
 [("Is the QR code accepted by the ZATCA VAT app?", "It follows the published Phase 1 format, the same five TLV fields used by e-invoicing software, so the VAT app can read it. Always scan one test code before you print many."),
  ("Why must the VAT number start and end with 3?", "Saudi VAT registration numbers are 15 digits long and begin and end with 3; a different number usually means a typing mistake."),
  ("Is my business data uploaded?", "No. The code is made on your device, and nothing is sent anywhere."),
  ("Does this replace an e-invoicing system?", "No. It is for making the basic QR code. Businesses that ZATCA has moved to Phase 2 need an approved, connected system.")],
 [("Invoice & quotation", "invoice-maker.html"), ("VAT calculator", "vat-calculator.html"), ("QR code", "qr-code.html")])

G["unicode-bijoy.html"] = T(
 "Unicode to Bijoy Converter (SutonnyMJ) and Bijoy to Unicode – Free | DailyPdfLife",
 "Convert Bangla text from Unicode (Avro, Google, Facebook) to Bijoy SutonnyMJ for Word, InDesign and Photoshop, or turn old Bijoy text back into Unicode. Joined letters like ক্ষ and ন্দ্র are handled.",
 ("About Unicode and Bijoy", "<p>Bangla text on phones, websites and Facebook is written in Unicode. Many offices, printing presses and designers still use Bijoy with fonts such as SutonnyMJ, which store Bangla letters as English keyboard characters. When the two meet, Unicode text turns into boxes in a Bijoy font, and Bijoy text looks like random English letters on a phone. This converter changes one into the other, including the vowel signs that sit before a letter and the joined letters that make Bangla tricky.</p>"),
 ("How to convert", "<ol><li>Choose the direction: <b>Unicode → Bijoy</b> or <b>Bijoy → Unicode</b>.</li><li>Paste your text into the left box. The result appears straight away on the right.</li><li>Tap <b>Copy result</b> and paste it where you need it. For Bijoy, select the text and choose the SutonnyMJ font.</li><li>Use <b>Swap</b> to check a conversion by turning it back.</li></ol>"),
 "Tips",
 "<p>Bijoy text only looks correct in a Bijoy font, so in this page it may show as English letters, which is normal. Copy from old Word files with the formatting removed if the result looks wrong. If you need to type new Bangla rather than convert it, the <a href=\"bangla-typing.html\">Bangla typing</a> tool turns English letters into Bangla as you type and can copy straight to Bijoy too.</p>",
 [("Which Bijoy fonts does this work with?", "SutonnyMJ and the other Bijoy ANSI fonts that use the same keyboard layout, such as the MJ family."),
  ("Can it convert a whole document?", "Yes, paste as much text as you like; long text is converted in a moment."),
  ("Is my text uploaded?", "No, the conversion runs in your browser.")],
 [("Bangla typing", "bangla-typing.html"), ("Word counter", "word-counter.html"), ("OCR", "ocr.html")])

G["bangla-typing.html"] = T(
 "Bangla Typing Online – English to Bangla Phonetic Keyboard (Avro Style) | DailyPdfLife",
 "Type Bangla with English letters: ami becomes আমি when you press space. Works on phones and computers with no keyboard to install, and copies as Unicode or Bijoy.",
 ("About Bangla typing", "<p>Phonetic typing lets you write Bangla the way you would write it in English letters in a text message, and turns each word into proper Bangla script. It uses the well-known Avro phonetic rules, so <b>ami tomake bhalobashi</b> becomes আমি তোমাকে ভালোবাসি. It is handy on a borrowed computer, on a phone without a Bangla keyboard, or when you need Bijoy text for an office document.</p>"),
 ("How to type", "<ol><li>Make sure <b>বাংলা</b> is selected and start typing in English letters.</li><li>Press space after each word; it changes into Bangla.</li><li>Switch to <b>English</b> to type an English word without it changing.</li><li>Tap <b>Copy</b> for Unicode, or <b>Copy as Bijoy</b> for SutonnyMJ.</li></ol>"),
 "Spelling tips",
 "<p>Capital letters choose the heavier sound: <b>t</b> is ত and <b>T</b> is ট, <b>n</b> is ন and <b>N</b> is ণ, <b>sh</b> is শ and <b>Sh</b> is ষ. A capital <b>O</b> makes the ো sign, as in <b>bhalObashi</b>. A full stop becomes দাঁড়ি (।). Your text is kept on this device, so it is still there if you leave the page by mistake.</p>",
 [("Do I need to install anything?", "No. It works in the browser on Android, iPhone and computers."),
  ("Why does a word come out wrong?", "Phonetic typing follows how a word is spelled in English letters. Try a capital letter for the heavier sound, or add o for the ো sign."),
  ("Can I get Bijoy text?", "Yes, tap Copy as Bijoy and paste into a document that uses SutonnyMJ.")],
 [("Unicode to Bijoy", "unicode-bijoy.html"), ("Word counter", "word-counter.html"), ("CV maker", "cv-maker.html")])

G["photo-signature-resizer.html"] = T(
 "Photo 300×300 & Signature 300×80 Resizer for Teletalk Job Forms (100 KB / 60 KB) | DailyPdfLife",
 "Resize your photo to 300×300 pixels under 100 KB and your signature to 300×80 pixels under 60 KB for Bangladesh government job and admission forms. Crop, clean and download as JPG.",
 ("About photo and signature sizes", "<p>Most Bangladesh government job applications are filled in on Teletalk sites, and they reject photos and signatures that are the wrong size. The usual rule is a colour photo of 300 × 300 pixels no larger than 100 KB and a signature of 300 × 80 pixels no larger than 60 KB. This tool cuts your pictures to exactly those sizes and keeps the file under the limit, and you can change the numbers if your circular asks for something different.</p>"),
 ("How to prepare them", "<ol><li>Choose a preset, or type the width, height and KB limit from your circular.</li><li>Choose your photo. Drag it and use Zoom so your face is in the middle with a little space above the head.</li><li>Sign on plain white paper with a dark pen, take a photo and choose it under Signature. Leave <b>Clean paper</b> on to make the background white and the ink dark.</li><li>Download each one and upload it to the form.</li></ol>"),
 "Tips",
 "<p>Use a recent photo with a plain light background and even light on your face. For the signature, fill the frame with your signature so it is not tiny inside the 300 × 80 box. Always read the circular: university admissions sometimes allow bigger files, and a few forms ask for different sizes. For passport and visa photos, use the <a href=\"passport-photo.html\">Passport photo</a> tool.</p>",
 [("What size is a Teletalk photo?", "Usually 300 × 300 pixels and up to 100 KB, in JPG."),
  ("What size is a Teletalk signature?", "Usually 300 × 80 pixels and up to 60 KB, in JPG."),
  ("Are my photo and signature uploaded?", "No, everything is done on your device.")],
 [("Passport photo", "passport-photo.html"), ("Resize image to KB", "image-to-kb.html"), ("Signature maker", "signature-maker.html")])

G["word-counter.html"] = T(
 "Word Counter – Count Words, Characters and Reading Time (Bangla, Arabic, English) | DailyPdfLife",
 "Count words, characters with and without spaces, sentences and paragraphs, see reading and speaking time and most used words, and change case or tidy spaces. Works with Bangla and Arabic.",
 ("About the word counter", "<p>Essays, job applications, social media posts and forms often have a word or character limit. Paste or type your text and every count updates as you write: words, characters with and without spaces, sentences, paragraphs, and how long it takes to read or say aloud. Words are counted properly in Bangla and Arabic as well as English.</p>"),
 ("How to use it", "<ol><li>Type or paste your text.</li><li>Read the counts at the top.</li><li>Use the buttons to change to UPPER, lower, Title or Sentence case, or to remove extra spaces and empty lines.</li><li>Tap Copy when you are done.</li></ol>"),
 "Good to know",
 "<p>Reading time assumes about 220 words a minute and speaking time about 140, which suits speeches and video scripts. The most used words list leaves out small common words so you can spot repetition. Your text stays on this device and is kept if you reload the page.</p>",
 [("Does it count Bangla words?", "Yes, words are split correctly in Bangla, Arabic and most other languages."),
  ("Does it count spaces as characters?", "Both counts are shown: with spaces and without."),
  ("Is my text saved online?", "No, it is only kept in this browser.")],
 [("Bangla typing", "bangla-typing.html"), ("Cover letter", "cover-letter.html"), ("OCR", "ocr.html")])

G["video-to-mp3.html"] = T(
 "Video to MP3 Converter – Extract Audio from MP4 Free, No Upload | DailyPdfLife",
 "Take the sound out of an MP4, MOV or WebM video and save it as an MP3 from 96 to 320 kbps, in stereo or mono, with optional start and end times. Runs on your phone, nothing is uploaded.",
 ("About Video to MP3", "<p>Keep the audio of a lecture, a waz, a song you recorded or a voice message from a video, without the large video file. The video is read on your own device, its sound is decoded and then saved as an MP3 that plays everywhere. You can cut it to just the part you need by typing a start and end time.</p>"),
 ("How to convert", "<ol><li>Choose a video or audio file.</li><li>Pick the quality: 128 kbps is good for speech and most music; 192 or 320 for the best sound.</li><li>Optionally type a start and end time in seconds.</li><li>Tap <b>Make MP3</b>, listen to it, and save it.</li></ol>"),
 "Tips",
 "<p>Mono halves the file size and is ideal for speech. Very long or very large videos need a lot of memory, so on a phone try clips under an hour. If a file's sound can't be read, it may use an unusual format; MP4 from phones and WhatsApp works best. Only convert recordings you own or have permission to use.</p>",
 [("Is the video uploaded?", "No, the conversion happens in your browser."),
  ("Which formats work?", "MP4, MOV and WebM from phones and cameras, and most audio files such as M4A, WAV and OGG."),
  ("Can I cut a part of the audio?", "Yes, enter the start and end time in seconds.")],
 [("Compress video", "compress-video.html"), ("ZIP files", "zip-files.html"), ("Compress image", "image-tools.html#compress")])

G["compress-video.html"] = T(
 "Compress Video Online – Reduce MP4 Size for WhatsApp and Email, No Upload | DailyPdfLife",
 "Make a video smaller by lowering it to 1080p, 720p, 480p or 360p with a lighter bitrate, so it fits WhatsApp, email or a form. Runs on your device; the original stays untouched.",
 ("About Compress video", "<p>Phone videos are often hundreds of megabytes, too big to send or upload. This tool plays your video through once and records a lighter copy at the size you choose, keeping the sound. 720p is sharp on a phone screen and usually several times smaller than the original.</p>"),
 ("How to compress", "<ol><li>Choose a video.</li><li>Pick a size: 720p for WhatsApp and most uses, 480p or 360p for the smallest file.</li><li>Choose the quality, and tick <b>Remove sound</b> if you don't need it.</li><li>Tap <b>Compress video</b> and keep the page open until it finishes.</li></ol>"),
 "Good to know",
 "<p>Because the video is played through while it is compressed, it takes about as long as the video lasts. On Chrome and Safari the result is MP4; some browsers save WebM, which plays in browsers, WhatsApp on Android and VLC. If the result is not much smaller, choose a lower size or Smaller file.</p>",
 [("Why does it take as long as the video?", "The browser records the video as it plays, which keeps everything on your device without uploading it."),
  ("Will the sound stay?", "Yes, unless you tick Remove sound."),
  ("Is my video uploaded?", "No, it never leaves your device.")],
 [("Video to MP3", "video-to-mp3.html"), ("Compress image", "image-tools.html#compress"), ("Compress PDF", "split-and-compress.html#compress")])

G["barcode-generator.html"] = T(
 "Barcode Generator – Code 128, EAN-13, UPC Labels Free (PNG, SVG, A4 PDF) | DailyPdfLife",
 "Make barcodes in Code 128, EAN-13, EAN-8, UPC-A, Code 39, ITF-14 and Codabar. Download as PNG or SVG, or turn a list of codes into a printable A4 sheet of labels.",
 ("About the barcode generator", "<p>Shops, warehouses and small businesses use barcodes for products, shelves and stock. EAN-13 is the usual code printed on retail products, Code 128 holds any letters and numbers and suits internal stock codes, and ITF-14 is used on outer cartons. This tool draws a sharp barcode you can print at any size and checks that the number fits the chosen type, including the check digit.</p>"),
 ("How to make barcodes", "<ol><li>Choose the barcode type.</li><li>Type the text or number.</li><li>Adjust bar width, height and colour, and choose whether to show the text below.</li><li>Download PNG for documents or SVG for printing and design.</li><li>For many labels, type one code per line and tap <b>Labels PDF</b>.</li></ol>"),
 "Tips",
 "<p>Print in black on white for the most reliable scanning, and don't make the bars too short. Real EAN-13 numbers for products sold in shops come from GS1, so don't invent one for retail; Code 128 is fine for your own stock codes. For links and contact details, use a <a href=\"qr-code.html\">QR code</a> instead.</p>",
 [("Which barcode should I use?", "EAN-13 for retail products with a GS1 number, Code 128 for your own stock codes and labels."),
  ("Why is my EAN-13 number rejected?", "It needs 12 digits (the 13th check digit is added) or 13 digits with the correct check digit."),
  ("Can I print many labels at once?", "Yes, put one code per line and download the A4 labels PDF.")],
 [("QR code", "qr-code.html"), ("Invoice & quotation", "invoice-maker.html"), ("ZATCA QR code", "zatca-qr.html")])

G["pdf-to-powerpoint.html"] = T(
 "PDF to PowerPoint Converter – PDF to PPTX Slides Free, No Upload | DailyPdfLife",
 "Turn a PDF into a PowerPoint file: each page becomes a slide that looks exactly like the PDF, and the page text is copied into the speaker notes. Works on phone and computer.",
 ("About PDF to PowerPoint", "<p>When you need to present a PDF, such as a report, a brochure or slides that were saved as PDF, PowerPoint is easier: you can add slides, reorder them and present with notes. This tool makes a .pptx file with one slide for each PDF page, sized to match the page, so nothing shifts. The text of each page is copied into the speaker notes, so you can reuse it.</p>"),
 ("How to convert", "<ol><li>Choose your PDF.</li><li>Pick the picture quality.</li><li>Choose whether to copy page text into the notes.</li><li>Tap <b>Make PowerPoint</b> and open the file in PowerPoint, Google Slides or Keynote.</li></ol>"),
 "Good to know",
 "<p>Each page is placed as a picture, which keeps the design exactly but means the words on the slide can't be edited directly. To change wording, copy it from the notes into a new text box, or use <a href=\"pdf-to-word.html\">PDF to Word</a> for editable text. Locked PDFs need to be unlocked first with <a href=\"unlock-pdf.html\">Unlock PDF</a>.</p>",
 [("Can I edit the text on the slides?", "The page is a picture; the text is in the speaker notes for copying."),
  ("Does it work with Google Slides?", "Yes, upload the .pptx to Google Slides and it opens normally."),
  ("Is my PDF uploaded?", "No, it is converted on your device.")],
 [("PowerPoint to PDF", "ppt-to-pdf.html"), ("PDF to JPG", "pdf-to-jpg.html"), ("PDF to Word", "pdf-to-word.html")])
