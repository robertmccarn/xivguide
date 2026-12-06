from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = 'http://127.0.0.1:8765'
ROOT = Path('audit/screenshots/after')
CLASSES = ['carpenter', 'blacksmith', 'armorer', 'goldsmith', 'leatherworker', 'weaver', 'alchemist', 'culinarian']
ROUTES = ['/','/crafting/','/crafting/carpenter/1-20.html'] + [f'/crafting/{job}/{level}' for job in CLASSES for level in ('1-20-research.html','20-35.html')]
VIEWPORTS = [('desktop',1440,1000),('tablet',768,1024),('mobile',390,844)]
errors=[]
font_fallbacks=[]

with sync_playwright() as playwright:
    browser=playwright.chromium.launch(headless=True)
    page=browser.new_page()
    for route in ROUTES:
        slug='home' if route=='/' else route.strip('/').replace('.html','').replace('/','-')
        for label,width,height in VIEWPORTS:
            page.set_viewport_size({'width':width,'height':height})
            failed=[]
            failed_handler=lambda request, bucket=failed: bucket.append(request.url)
            page.on('requestfailed', failed_handler)
            response=page.goto(BASE+route,wait_until='domcontentloaded',timeout=10000)
            page.wait_for_function("document.querySelector('link[href=\\\"/styles.css\\\"]')?.sheet !== null",timeout=5000)
            details=page.evaluate('''()=>({
              title:document.title,
              width:innerWidth,
              docWidth:document.documentElement.scrollWidth,
              localCss:[...document.styleSheets].filter(sheet=>sheet.href?.endsWith('/styles.css')).length,
              skip:!!document.querySelector('.skip-link[href="#main"]'),
              main:!!document.querySelector('main#main'),
              nav:!!document.querySelector('nav[aria-label="Main navigation"]'),
              draft:!!document.querySelector('.draft-status'),
              ids:[...document.querySelectorAll('[id]')].map(node=>node.id)
            })''')
            shot=ROOT/slug/f'{label}.png'
            shot.parent.mkdir(parents=True,exist_ok=True)
            page.screenshot(path=str(shot),full_page=True)
            problems=[]
            if response is None or response.status!=200: problems.append(f'page status {response.status if response else 0}')
            if details['localCss']!=1: problems.append(f'local stylesheet count {details["localCss"]}')
            if details['docWidth']>width: problems.append(f'horizontal overflow {details["docWidth"]}>{width}')
            if not details['skip'] or not details['main'] or not details['nav']: problems.append('missing keyboard/navigation landmark')
            if len(details['ids'])!=len(set(details['ids'])): problems.append('duplicate IDs')
            if failed:
                font_errors=[url for url in failed if 'fonts.googleapis.com' in url or 'fonts.gstatic.com' in url]
                other_errors=[url for url in failed if url not in font_errors]
                if font_errors: font_fallbacks.append((route,label,font_errors))
                if other_errors: problems.append('failed requests: '+', '.join(other_errors))
            if route.endswith(('1-20-research.html','20-35.html')) and not details['draft']: problems.append('draft label missing')
            if problems: errors.append((route,label,problems))
            page.remove_listener('requestfailed', failed_handler)
    # Check every root-relative page target discovered on the rendered pages.
    targets=set()
    for route in ROUTES:
        page.goto(BASE+route,wait_until='domcontentloaded')
        for href in page.locator('a[href^="/"]').evaluate_all('(nodes)=>nodes.map(node=>node.getAttribute("href").split("#")[0])'):
            if href: targets.add(href)
    bad_targets=[]
    for target in sorted(targets):
        result=page.request.get(BASE+target)
        if result.status!=200: bad_targets.append((target,result.status))
    browser.close()

print(f'Routes: {len(ROUTES)}; viewport runs: {len(ROUTES)*len(VIEWPORTS)}; screenshots: {sum(1 for _ in ROOT.rglob("*.png"))}')
print(f'Internal destinations checked: {len(targets)}; failed: {bad_targets}')
print(f'Page/viewport failures: {errors}')
print(f'External font requests with system fallback: {font_fallbacks}')
if errors or bad_targets: raise SystemExit(1)
