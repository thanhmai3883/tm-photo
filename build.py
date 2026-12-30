"""Build TM Photo from the official photobaer 0.7.0 release. Python 3."""
import hashlib, json, shutil, zipfile, struct, zlib, re
from pathlib import Path
src=Path("release.zip")
assert hashlib.sha256(src.read_bytes()).hexdigest()=="370f9fb54bf2a34003465c230306e992c2fcaf885a9b7b4b803e8c1696c798f9"
assert zipfile.ZipFile("upstream.zip").comment==b"766e90cf63a952cf50f396b433e384f45ba5eb36"
out=Path('public')
out.mkdir(exist_ok=True)
with zipfile.ZipFile(src) as z:
 for name in z.namelist():
  if name.startswith(('assets/','fonts/')) or name in ('index.html','sw.js','manifest.webmanifest','precache.json','licenses/third-party.txt'):
   z.extract(name,out)
repo='https://github.com/thanhmai3883/tm-photo'
def edit(path,func):
 p=out/path
 p.write_text(func(p.read_text()))
def html(s):
 return '''<!doctype html><html lang="en"><head><meta charset="utf-8">
 <meta name="viewport" content="width=device-width, initial-scale=1">
 <title>TM Photo</title><meta name="theme-color" content="#16181b">
 <link rel="manifest" href="./manifest.webmanifest"><link rel="icon" href="./favicon.png">
 <link rel="apple-touch-icon" href="./icon-192-v2.png">
 '''+'\n'.join(l for l in s.splitlines() if 'type="module"' in l or 'rel="modulepreload"' in l or 'rel="stylesheet"' in l)+'''
 </head><body style="background:#16181b;color:#eee"><div id="root">TM Photo…</div></body></html>'''
edit('index.html',html)
def app(s):
 for a,b in [('),`photobaer`]', '),`TM Photo`]'),('alt:`photobaer`','alt:`TM Photo`'),(' - photobaer`',' - TM Photo`'),('About photobaer','About TM Photo'),('photobaer on GitHub','TM Photo on GitHub'),('https://github.com/IT-BAER/photobaer`',repo+'`'),('© 2026 IT-BAER ·','TM Photo · photobaer © 2026 IT-BAER ·'),('photobaer.isolationReload','tmphoto.isolationReload')]:
  s=s.replace(a,b)
 for page in ['terms','privacy','impressum','licenses']:
  s=s.replace('href:`/'+page+'/`','href:`./info.html#'+page+'`')
 return s.replace('tK(location.origin)','tK(location.origin+location.pathname.replace(/\\/$/,""))')
edit('assets/index-sdw56yFJ.js',app)
edit('manifest.webmanifest',lambda s:s.replace('"photobaer"','"TM Photo"'))
edit('precache.json',lambda s:s.replace('.well-known/security.txt','info.html'))
edit('sw.js',lambda s:s.replace('photobaer-e3d4c25d38902daa','tm-photo-'+hashlib.sha256(Path('build.py').read_bytes()).hexdigest()[:16]).replace('if (k !== CACHE && k !== MODELS)',"if (k.startsWith('tm-photo-') && k !== CACHE)").replace("if (req.method !== 'GET'", "if (!req.url.startsWith(self.registration.scope) || req.method !== 'GET'"))
# Original TM monogram, drawn on a 32-unit grid.
def chunk(k,b):
 return struct.pack('>I',len(b))+k+b+struct.pack('>I',zlib.crc32(k+b))
def pixel(x,y):
 t=5<=x<15 and 10<=y<13 or 9<=x<12 and 13<=y<23
 m=16<=x<28 and 10<=y<23 and (x<19 or x>=25 or 0<=y-10-(6-abs(x-22))*1.35<4)
 return b'\x60\xe1\xc9' if t or m else b'\x11\x21\x32'
for file,n in [('icon-192-v2',192),('icon-512-v2',512),('icon-maskable-512-v2',512),('logo-light',128),('favicon',32)]:
 b=b''.join(b'\0'+b''.join(pixel(x*32/n,y*32/n) for x in range(n)) for y in range(n))
 (out/(file+'.png')).write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',n,n,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(b))+chunk(b'IEND',b''))
for f in ['LICENSE','upstream.zip','build.py']:
 shutil.copy(f,out/f)
(out/'info.html').write_text(f"""<!doctype html><meta charset=utf-8><title>TM Photo</title>
<style>body{{font:17px/1.6 system-ui;max-width:700px;margin:6vh auto;padding:1em;background:#16181b;color:white}}a{{color:#60e1c9}}</style>
<a href="./">← TM Photo</a><h1 id="impressum">TM Photo</h1>
<p>Independent adaptation of photobaer 0.7.0 © 2026 IT-BAER. Modified 2026-12-31 for GitHub Pages with new branding, scoped cache cleanup and local source links.</p>
<h2 id="licenses">Source &amp; licenses</h2>
<a href="upstream.zip">Complete upstream source</a> · <a href="build.py">Changes and build script</a> · <a href="{repo}">Build instructions</a> · <a href="LICENSE">AGPL-3.0-only</a> · <a href="licenses/third-party.txt">Third-party notices</a>
<h2 id="privacy">Privacy</h2>Documents are processed in the browser. Autosaved data can persist on this device. GitHub Pages serves the site. Optional downloads and integrations may contact external services.
<h2 id="terms">Terms</h2>Distributed under the GNU AGPL v3 without warranty. Keep backup copies of original documents.""")
# Route external image files to Place Embedded before the window-level Open handler.
# These bindings are for the pinned 0.7.0 release only. Fail closed on bundle changes.
def drop_images(s):
 anchor='className:`app screen-${se}`,'
 assert s.count(anchor)==1 and 'q.call(`placeSmart`' in s and 'function is(e,t){let n=Di.current' in s
 return s.replace(anchor,anchor+r"""
 onDropCapture: event => {
   if (!J || !event.target.closest('.stage,.layers-panel')) return;
   const files = Array.from(event.dataTransfer.files);
   if (!files.length || !files.every(f => /\.(png|jpe?g|jfif|webp|bmp|gif|avif|ico)$/i.test(f.name)
       || /^image\/(png|jpeg|webp|bmp|gif|avif)$/i.test(f.type))) return;
   event.preventDefault();
   event.stopPropagation();
   if (Li.current) { Y('Finish the current transform before dropping an image.'); return; }
   const root = event.currentTarget;
   if (root.dataset.placing) return;
   root.dataset.placing = '1';
   (async () => {
     try {
       for (const file of files) {
         if (Di.current?.key !== J.key) return;
         const above = Ki.current?.id ?? 0;
         let success = false;
         await $('Placing ' + file.name + '…', async () => {
           const result = await q.call('placeSmart',above,file,false,null);
           success = true;
           return result;
         }, Zo);
         if (!success) break;
       }
     } finally { delete root.dataset.placing; }
   })().catch(error=>Y(error.message));
 },
 """)
old='index-sdw56yFJ.js'
edit('assets/'+old,drop_images)
entry=out/'assets'/old
new='index-'+hashlib.sha256(entry.read_bytes()).hexdigest()[:16]+'.js'
entry.rename(entry.with_name(new))
for name in ['index.html','precache.json']:
 edit(name,lambda s:s.replace(old,new))
edit('info.html',lambda s:s.replace('local source links','local source links and drag-to-place image layers'))
for f in json.loads((out/'precache.json').read_text()):
 assert (out/f).is_file(),f
assert 'type="module"' in (out/'index.html').read_text()
