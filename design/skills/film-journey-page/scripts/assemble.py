# Template build step. Joins a-head.html, b-body.html and c-script.html from SRC, injects SRC/film.js at /*FILM_DATA*/,
# writes OUT/index.html (assets are read from OUT/assets/), and with --standalone FILE also writes one .html with
# every assets/*.jpg inlined as a data URI.
# Usage: python3 assemble.py SRC OUT [--standalone FILE]
import base64,os,re,sys
src,out=sys.argv[1],sys.argv[2]
html=''.join(open(os.path.join(src,f)).read() for f in ('a-head.html','b-body.html','c-script.html'))
html=html.replace('/*FILM_DATA*/',open(os.path.join(src,'film.js')).read())
os.makedirs(out,exist_ok=True)
open(os.path.join(out,'index.html'),'w').write(html)
print(len(html)//1024,'KB page')
if '--standalone' in sys.argv:
  dest=sys.argv[sys.argv.index('--standalone')+1]
  full=html
  for p in sorted(set(re.findall(r'assets/[\w/.-]+\.jpg',html))):
    full=full.replace(p,'data:image/jpeg;base64,'+base64.b64encode(open(os.path.join(out,p),'rb').read()).decode())
  open(dest,'w').write(full)
  print(os.path.getsize(dest)//1024,'KB standalone')
