import os, json, hashlib, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','site'))
files=sorted(f for f in os.listdir('.') if f.endswith(('.html','.js','.css','.svg','.webmanifest')) and f not in ('sw.js','ads.js','404.html') and not re.match(r'^(bn|ar|hi|ur)(\.html$|-)',f) and not re.match(r'^lang-(ar|hi|ur)\.js$',f))
files+=['icon-192.png','apple-touch-icon.png','logo.png']
h=hashlib.sha1(b''.join(open(f,'rb').read() for f in files)).hexdigest()[:10]
s=open('sw.js').read()
s=re.sub(r'const VERSION = "dpl-[0-9a-f]+";','const VERSION = "dpl-%s";'%h,s)
s=re.sub(r'const CORE = \[.*?\];','const CORE = %s;'%json.dumps([('./' if f=='index.html' else f[:-5]) if f.endswith('.html') else f for f in files]),s,flags=re.S)
open('sw.js','w').write(s); print(len(files),h)
