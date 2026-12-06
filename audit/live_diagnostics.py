from pathlib import Path
from playwright.sync_api import sync_playwright
base='https://xivguide.robertmccarn.workers.dev'; routes=['/','/crafting/','/crafting/carpenter/1-20.html']+[f'/crafting/{c}/{l}' for c in ['carpenter','blacksmith','armorer','goldsmith','leatherworker','weaver','alchemist','culinarian'] for l in ['1-20-research.html','20-35.html']]
with sync_playwright() as p:
 b=p.chromium.launch(headless=True);page=b.new_page(viewport={'width':1440,'height':1000});bad=[]
 for r in routes:
  page.goto(base+r,wait_until='domcontentloaded',timeout=12000)
  d=page.evaluate('''()=>({url:location.href,title:document.title,css:[...document.styleSheets].map(x=>x.href||'inline'),fonts:document.fonts.status,ids:[...document.querySelectorAll('[id]')].map(e=>e.id),links:[...document.querySelectorAll('a[href]')].map(a=>a.href),imgs:[...document.images].map(i=>({src:i.currentSrc,ok:i.complete&&i.naturalWidth>0}))})''')
  dup=len(d['ids'])!=len(set(d['ids'])); missing=[u for u in d['links'] if u.startswith(base) and '#' in u and not page.locator('#'+u.split('#')[-1]).count()]
  imgs=[i for i in d['imgs'] if not i['ok']]
  print(f"{r}\t{d['title']}\tcss={len(d['css'])}\tfonts={d['fonts']}\tduplicateIds={dup}\tbrokenAnchors={len(missing)}\tbadImages={len(imgs)}")
 b.close()
