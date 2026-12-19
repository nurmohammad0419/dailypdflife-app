# Guide text, part 8 (Arabic PDF translator, December 2026)
from g4 import T
G = {}

G["translate-arabic-pdf.html"] = T(
 "Translate Arabic PDF to English or Bangla Free – Letters, Contracts, Notices | DailyPdfLife",
 "Translate an Arabic PDF or a photo of an Arabic letter into English or Bangla, side by side with the original. Reads scanned pages too. Download the translation as PDF or text.",
 ("About the Arabic PDF translator", "<p>Workers in Saudi Arabia and the Gulf often receive papers only in Arabic: a salary certificate, a work contract, a notice from Jawazat or the labour office, a bank letter or a fine. This tool reads the Arabic in your PDF, or in a photo of the page, and translates it into English or Bangla. The Arabic and the translation are shown side by side, paragraph by paragraph, so you can see which line says what. Scanned pages are read with OCR first. You can correct the translation by tapping on it, then download it as a PDF or a text file.</p>"),
 ("How to translate an Arabic PDF", "<ol><li>Choose your Arabic PDF, or a clear photo of the page.</li><li>Pick <b>English</b> or <b>বাংলা</b>.</li><li>For a long PDF, choose which pages to translate (up to 10 at a time).</li><li>Tap <b>Translate</b>. Text pages take a few seconds; scanned pages take a little longer.</li><li>Check the result, then tap <b>Download PDF</b> or <b>Download text</b>. Choose <b>Arabic and translation</b> to keep both in the file.</li></ol>"),
 "Check before you rely on it",
 "<p>This is a machine translation. It is good for understanding what a letter is about, but it can get names, numbers and legal words wrong. Always compare dates, amounts, Iqama numbers and names with the original. For a contract, a court or police paper, or anything you will sign, have the translation checked by a person who knows Arabic, or use a certified translator when an office asks for an official translation. If the Arabic on the left looks broken, turn on <b>Read every page as a scan</b> and translate again. Your file stays on your device; only the text read from it is sent to our translation service on Cloudflare to be translated, and it is not saved.</p>",
 [("Is it free?", "Yes. There is a daily limit for the whole site; if it is reached, try again the next day."),
  ("Can it read a scanned PDF or a photo?", "Yes, scanned pages and photos are read with OCR (text recognition) before they are translated. A sharp, straight photo gives the best result."),
  ("Is the translation official?", "No. It helps you understand the document. Government offices and courts usually need a translation from a certified translator."),
  ("Is my document uploaded?", "The file itself stays on your device. Only the text read from it is sent to be translated, and it is not stored."),
  ("Which languages can it translate into?", "English and Bangla. It works best on Arabic, but pages that mix Arabic and English are fine too.")],
 [("OCR", "ocr.html"), ("PDF to text", "pdf-to-text.html"), ("Scan to PDF", "scan-to-pdf.html")])
