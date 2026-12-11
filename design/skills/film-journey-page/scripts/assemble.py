# Template build step: joins template/a-head.html, b-body.html, c-script.html, injects film.js at /*FILM_DATA*/,
# writes site/index.html and a standalone .html with every assets/*.jpg inlined. Edit the three paths for a new page.
import base64,os,re
S='/mnt/project-files/champions-island-page/src/'
html=open(S+'a-head.html').read()+open(S+'b-body.html').read()+open(S+'c-script.html').read()
film=open('/home/user/island/build/film.js').read()
html=html.replace('/*FILM_DATA*/',film)
open('/home/user/island/site/index.html','w').write(html)
# standalone: inline every assets/ path as a data URI
def uri(p):
  return 'data:image/jpeg;base64,'+base64.b64encode(open('/home/user/island/'+p,'rb').read()).decode()
paths=sorted(set(re.findall(r'assets/[\w/.-]+\.jpg',html)))
out=html
for p in paths: out=out.replace(p,uri(p))
os.makedirs('/mnt/project-files/champions-island-page',exist_ok=True)
open('/mnt/project-files/champions-island-page/champions-island.html','w').write(out)
print(len(paths),'assets', len(html)//1024,'KB page', os.path.getsize('/mnt/project-files/champions-island-page/champions-island.html')//1024,'KB standalone')
