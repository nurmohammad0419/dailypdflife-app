"""Tell Bing (and other IndexNow search engines) about pages that changed.
Run after a deploy: python3 scripts/indexnow.py [all | url ...]"""
import json, re, sys, urllib.request, os
KEY = "f497026ff086d2c8bca035067fb79162"
site = os.path.join(os.path.dirname(__file__), "..", "site")
urls = sys.argv[1:]
if not urls or urls == ["all"]:
    urls = re.findall(r"<loc>(.*?)</loc>", open(os.path.join(site, "sitemap.xml")).read())
body = json.dumps({"host": "dailypdflife.com", "key": KEY,
                   "keyLocation": "https://dailypdflife.com/%s.txt" % KEY, "urlList": urls[:10000]}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"})
try:
    r = urllib.request.urlopen(req, timeout=30); print(r.status, len(urls), "urls sent")
except Exception as e:
    print("failed:", e)
