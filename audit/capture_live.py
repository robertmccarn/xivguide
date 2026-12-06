from pathlib import Path
from playwright.sync_api import sync_playwright
base='https://xivguide.robertmccarn.workers.dev'; outdir=Path('audit/screenshots/before')
classes=['carpenter','blacksmith','armorer','goldsmith','leatherworker','weaver','alchemist','culinarian']
routes=['/','/crafting/','/crafting/carpenter/1-20.html']+[f'/crafting/{c}/{level}' for c in classes for level in ('1-20-research.html','20-35.html')]
views=[('desktop',1440,1000),('tablet',768,1024),('mobile',390,844)]
with sync_playwright() as p:
 b=p.chromium.launch(headless=True); page=b.new_page()
 for route in routes:
  slug='home' if route=='/' else route.strip('/').replace('.html','').replace('/','-')
  for name,w,h in views:
   path=outdir/slug/f'{name}.png'
   if path.exists() and path.stat().st_size>1000: continue
   page.set_viewport_size({'width':w,'height':h})
   try:
    r=page.goto(base+route,wait_until='domcontentloaded',timeout=12000)
    page.wait_for_timeout(200)
    page.screenshot(path=str(path),full_page=True,timeout=12000)
    z=page.evaluate('''()=>({title:document.title,w:innerWidth,doc:document.documentElement.scrollWidth,css:[...document.styleSheets].map(s=>s.href||'inline'),draft:!!document.querySelector('.draft-status')})''')
    print(f"{r.status if r else 0}\t{route}\t{name}\tcss={len(z['css'])}\toverflow={z['doc']>z['w']}\tdraft={z['draft']}",flush=True)
   except Exception as e: print('ERROR',route,name,str(e)[:150],flush=True)
 b.close()
print('files',sum(1 for _ in outdir.rglob('*.png')),flush=True)
