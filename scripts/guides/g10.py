# Guide text, part 10 (January 2027 tools: photo editor, AI picture maker, phone to computer)
from g4 import T
G = {}

G["photo-editor.html"] = T(
 "Free Online Photo Editor – Adjust, Filters, Crop, Text",
 "Edit a photo in your browser: brightness, contrast, colour, warmth, sharpen and vignette, one-tap Auto fix, filters, crop to 1:1, 4:3, 9:16 or A4, rotate, resize and add Bangla, Arabic or English text. Nothing is uploaded.",
 ("About the photo editor", "<p>This is a simple all-in-one photo editor for the everyday jobs: making a dark phone photo brighter, fixing colours that look too yellow or too blue, cropping a picture for Facebook, WhatsApp or a form, turning it the right way up and writing a few words on it. Every change is made on your own device, so private photos stay private. You can undo any step, and hold <b>Before / after</b> to compare with the original.</p>"),
 ("How to edit a photo", "<ol><li>Tap <b>Open photo</b> and choose a picture from your phone or computer.</li><li>On <b>Adjust</b>, tap <b>Auto fix</b> or move the sliders: brightness, contrast, saturation, warmth, shadows, highlights, sharpen and vignette.</li><li>On <b>Filters</b>, pick a look such as Vivid, Warm, Black &amp; white or Sepia.</li><li>On <b>Crop</b>, choose a shape, tap <b>Start cropping</b>, drag the box and tap <b>Apply crop</b>. Turn, flip or resize here too.</li><li>On <b>Text</b>, type your words, tap <b>Add text</b> and drag the text where you want it. Change the size, colour, outline and box.</li><li>Choose JPG, PNG or WebP, add a size limit in KB if a website asks for one, and tap <b>Save photo</b>.</li></ol>"),
 "Tips",
 "<p>Shadows brings back faces in dark photos without making the sky white; Highlights does the opposite for bright skies. A little Sharpen (20 to 40) makes text and edges crisp, but too much adds grain. For passport and visa photos use the <a href=\"passport-photo.html\">Passport photo</a> tool, which checks the head size for you, and for an exact file size use <a href=\"image-to-kb.html\">Resize image to KB</a>.</p>",
 [("Is my photo uploaded?", "No. The photo is edited inside your browser and never leaves your device."),
  ("Can I write in Bangla or Arabic?", "Yes. Type in any language; Bangla and Arabic letters are joined correctly."),
  ("Can I undo a change?", "Yes, use Undo and Redo, or Start again to go back to the photo as it was."),
  ("Does it lower the quality?", "Photos up to 4096 pixels on the long side are kept at full size. Choose PNG for no quality loss.")],
 [("Passport photo", "passport-photo.html"), ("Photo enhancer", "photo-enhancer.html"), ("Text on photo", "text-on-photo.html")])

G["ai-image.html"] = T(
 "AI Picture Maker – Make Images from Text (Bangla or English) Free",
 "Describe a picture in English or Bangla and get an AI-made image in about ten seconds: photos, illustrations, cartoons, posters and more. Free, with no sign-up.",
 ("About the AI picture maker", "<p>Write what you want to see, such as <i>a cup of tea on a wooden table by a window</i> or <i>সবুজ ধানক্ষেতের মাঝে একটি গ্রামের বাড়ি</i>, and the AI draws a new picture for you. It is useful for social media posts, shop banners, school projects, greeting cards and ideas for a design. Descriptions in Bangla and Arabic are turned into English first, so you can write in the language you are most comfortable with.</p>"),
 ("How to make a picture", "<ol><li>Type a description of the picture. Say what is in it, where it is and what the light is like.</li><li>Pick a style if you like: Photo, Illustration, Cartoon, 3D, Watercolour or Poster.</li><li>Tap <b>Make picture</b> and wait about ten seconds.</li><li>Tap the picture to save it, or tap <b>Edit</b> to add text or crop it in the photo editor.</li></ol>"),
 "Tips for better pictures",
 "<p>Short, clear descriptions work best: the main thing first, then the place, the colours and the light. Add details like <i>close-up</i>, <i>from above</i> or <i>evening</i>. AI is weak at writing long words inside a picture, so add text afterwards in the <a href=\"photo-editor.html\">Photo editor</a>. Pictures of real, named people and anything sexual, violent or hateful are refused.</p>",
 [("Is it free?", "Yes. You can make a few pictures a minute. The site shares a daily limit, so if it is used up, try again the next day."),
  ("Is my description stored?", "No. It is sent to our server to make the picture with Cloudflare Workers AI and is not saved."),
  ("Can I use the pictures for my shop or page?", "You can use them for everyday things like posts and banners. Check that a picture doesn't look like someone else's logo or artwork before you use it commercially."),
  ("Why was my description refused?", "Descriptions that ask for sexual, violent or hateful content, or pictures of real people, are not made.")],
 [("Photo editor", "photo-editor.html"), ("Meme maker", "meme-maker.html"), ("Remove background", "remove-bg.html")])

G["receive-files.html"] = T(
 "Send Files from Phone to Computer with a QR Code – No App, No Cable",
 "Scan a QR code with your phone and send photos, PDFs and documents straight to this computer in seconds. No app, cable, email or WhatsApp needed. Files are encrypted on the phone.",
 ("About phone to computer", "<p>Getting a photo or PDF from a phone onto a computer usually means a cable, email or WhatsApp Web. This tool does it with one scan: the computer shows a QR code, the phone scans it, and whatever you choose on the phone appears on the computer a moment later. It is ideal for print and photocopy shops, where customers can send their documents to the shop computer without sharing their number or logging in anywhere, and for moving your own photos to your laptop.</p>"),
 ("How to send files", "<ol><li>Open this page on the computer. A QR code appears.</li><li>On the phone, open the camera and point it at the code, then tap the link.</li><li>On the phone, tap <b>Choose files</b> or <b>Take a photo</b>. Each file is sent straight away.</li><li>On the computer, tap <b>Open</b> next to a file to see it, download it, print it or send it on.</li><li>When a customer is done, press <b>New code</b> so the next person gets their own code.</li></ol>"),
 "Privacy",
 "<p>Files are locked (encrypted) on the phone with a key that exists only inside the QR code, and pass through our server to the computer without being stored. The server sees only scrambled data. Keep the page open on both devices until the files arrive. Large videos take longer on a slow connection; photos and PDFs arrive in seconds.</p>",
 [("Do I need to install an app?", "No. The phone's camera and browser are enough, on Android and iPhone."),
  ("Do both devices need the same Wi-Fi?", "No. Any internet connection works, including mobile data."),
  ("Is there a size limit?", "There is no fixed limit, but very large files such as long videos take time. Keep both pages open until it finishes."),
  ("Can someone else send me files?", "Only someone who scans your current code. Press New code after each customer.")],
 [("Iqama & document copy", "document-copy.html"), ("Scan to PDF", "scan-to-pdf.html"), ("JPG to PDF", "jpg-to-pdf.html")])
