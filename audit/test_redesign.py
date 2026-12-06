from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
import subprocess

from playwright.sync_api import sync_playwright

BASE_URL = "http://127.0.0.1:8765"
PRODUCTION_BASE = "9499e19809ec3d1b2fd826c0506ce152cba9e1d5"
SCREENSHOT_ROOT = Path("audit/screenshots/after")
VIEWPORTS = [("desktop", 1440, 1000), ("tablet", 768, 1024), ("mobile", 390, 844)]
errors = []
warnings = []
font_fallbacks = []


def git(*args):
    return subprocess.check_output(["git", *args], text=True, encoding="utf-8").strip()


class PageFacts(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.description = ""
        self.ids = []
        self.in_title = False
        self.in_main = False
        self.ignored = 0
        self.parts = []

    def handle_starttag(self, tag, items):
        attrs = dict(items)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "title":
            self.in_title = True
        if tag == "meta" and attrs.get("name", "").lower() == "description":
            self.description = attrs.get("content", "")
        if tag == "main":
            self.in_main = True
        if tag == "nav" and "guide-contents" in attrs.get("class", "").split():
            self.ignored += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if tag == "main":
            self.in_main = False
        if tag == "nav" and self.ignored:
            self.ignored -= 1

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.in_main and not self.ignored and data.strip():
            self.parts.append(" ".join(data.split()))


def parse_page(html):
    parser = PageFacts()
    parser.feed(html)
    parser.close()
    return parser


def baseline_html(path):
    return subprocess.check_output(
        ["git", "show", f"{PRODUCTION_BASE}:{path.as_posix()}"]
    ).decode("utf-8-sig")


def route_path(path):
    if path.as_posix() == "index.html":
        return "/"
    if path.name == "index.html":
        return "/" + path.parent.as_posix() + "/"
    return "/" + path.as_posix()


# Derive routes from the production baseline tree rather than assuming the count.
base_files = [
    item for item in git("ls-tree", "-r", "--name-only", PRODUCTION_BASE).splitlines()
    if item.endswith(".html") and (item == "index.html" or item.startswith("crafting/"))
]
BASE_ROUTES = {route_path(Path(item)): item for item in base_files}
current_files = {
    route_path(path): path.as_posix()
    for path in [Path("index.html"), *Path("crafting").rglob("*.html")]
}
if set(BASE_ROUTES) != set(current_files):
    errors.append(("inventory", f"baseline/current route mismatch {set(BASE_ROUTES) ^ set(current_files)}"))

content_compared = 0
for route, source_path in BASE_ROUTES.items():
    old = parse_page(baseline_html(Path(source_path)))
    new = parse_page(Path(current_files.get(route, source_path)).read_text(encoding="utf-8-sig"))
    if (old.title, old.description) != (new.title, new.description):
        errors.append((route, "title/description differs from production baseline"))
    if not set(old.ids).issubset(new.ids):
        errors.append((route, f"baseline IDs removed: {set(old.ids) - set(new.ids)}"))
    if len(new.ids) != len(set(new.ids)):
        errors.append((route, "duplicate IDs"))
    # Homepage availability copy intentionally changed; the other content is retained.
    if route != "/":
        if old.parts != new.parts:
            errors.append((route, "unexpected text change outside the new contents navigation"))
        else:
            content_compared += 1

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=True)
    page = browser.new_page()
    internal_targets = set()
    fragments = []
    keyboard_checked = set()
    console_errors = []

    for route in sorted(BASE_ROUTES):
        slug = "home" if route == "/" else route.strip("/").replace(".html", "").replace("/", "-")
        for label, width, height in VIEWPORTS:
            page.set_viewport_size({"width": width, "height": height})
            failed, console, bad_responses = [], [], []
            failed_handler = lambda request, bucket=failed: bucket.append(request.url)
            console_handler = lambda message, bucket=console: bucket.append(message.text) if message.type == "error" else None
            response_handler = lambda response, bucket=bad_responses: bucket.append((response.url, response.status)) if urlparse(response.url).netloc == "127.0.0.1:8765" and response.status >= 400 else None
            page.on("requestfailed", failed_handler)
            page.on("console", console_handler)
            page.on("response", response_handler)
            response = page.goto(BASE_URL + route, wait_until="domcontentloaded", timeout=12000)
            page.wait_for_function('document.querySelector(\'link[href="/styles.css"]\')?.sheet !== null', timeout=7000)
            detail = page.evaluate("""() => ({
              title: document.title,
              width: innerWidth,
              docWidth: document.documentElement.scrollWidth,
              css: [...document.styleSheets].filter(s => s.href?.endsWith('/styles.css')).length,
              imgs: [...document.images].map(i => ({ok: i.complete && i.naturalWidth > 0, alt: i.hasAttribute('alt')})),
              skip: !!document.querySelector('.skip-link[href="#main"]'),
              main: !!document.querySelector('main#main'),
              nav: !!document.querySelector('nav[aria-label="Main navigation"]'),
              draft: !!document.querySelector('.draft-status'),
              draftAtTop: !!document.querySelector('.editorial-topline .draft-status'),
              draftWarningAtEnd: !!document.querySelector('main article + .editorial-warning'),
              h1Count: document.querySelectorAll('h1').length,
              publishedRoute: !!document.querySelector('.published-route[href="/crafting/carpenter/1-20.html"]'),
              heads: [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].map(h => Number(h.tagName[1])),
              unnamed: [...document.querySelectorAll('a,button,input,select,textarea')].filter(e => !(e.innerText || e.getAttribute('aria-label') || e.getAttribute('title') || (e.tagName === 'INPUT' && e.labels?.length))).map(e => e.outerHTML.slice(0,100)),
              tableRegions: document.querySelectorAll('.table-wrap[role="group"][tabindex="0"][aria-label]').length,
              tableCount: document.querySelectorAll('.table-wrap').length,
              links: [...document.querySelectorAll('a[href]')].map(a => a.href),
              fontSans: document.fonts.check('16px "DM Sans"'),
              fontSerif: document.fonts.check('16px "Literata"')
            })""")
            if response is None or response.status != 200:
                errors.append((route, label, f"page HTTP {response.status if response else 0}"))
            if detail["css"] != 1:
                errors.append((route, label, "root stylesheet missing"))
            if detail["docWidth"] > width:
                errors.append((route, label, f"document overflow {detail['docWidth']}>{width}"))
            if not detail["skip"] or not detail["main"] or not detail["nav"]:
                errors.append((route, label, "skip link, main landmark, or labelled primary nav missing"))
            if detail["imgs"] and any(not image["ok"] or not image["alt"] for image in detail["imgs"]):
                errors.append((route, label, "broken image or missing alt"))
            if detail["unnamed"]:
                errors.append((route, label, f"unnamed interactive elements {detail['unnamed']}"))
            if any(after - before > 1 for before, after in zip(detail["heads"], detail["heads"][1:])):
                errors.append((route, label, f"heading level jump {detail['heads']}"))
            if detail["tableRegions"] != detail["tableCount"]:
                errors.append((route, label, "table scroll region is not keyboard labelled"))
            if route.endswith(("1-20-research.html", "20-35.html")) and not detail["draft"]:
                errors.append((route, label, "editorial draft label missing"))
            if route.endswith(("1-20-research.html", "20-35.html")) and (not detail["draftAtTop"] or not detail["draftWarningAtEnd"]):
                errors.append((route, label, "draft status or end warning missing/misplaced"))
            if detail["h1Count"] != 1:
                errors.append((route, label, f"expected one H1, found {detail['h1Count']}"))
            if route == "/crafting/" and not detail["publishedRoute"]:
                errors.append((route, label, "published Carpenter route not distinguished in library"))
            if not detail["fontSans"] or not detail["fontSerif"]:
                warnings.append((route, label, "web font unavailable; system fallback remains defined"))
            if failed:
                font_failed = [url for url in failed if "fonts.googleapis.com" in url or "fonts.gstatic.com" in url]
                other_failed = [url for url in failed if url not in font_failed]
                if font_failed:
                    font_fallbacks.append((route, label, font_failed))
                if other_failed:
                    errors.append((route, label, f"failed requests {other_failed}"))
            if console:
                console_errors.extend((route, label, message) for message in console)
            if bad_responses:
                errors.append((route, label, f"local failed responses {bad_responses}"))

            if route not in keyboard_checked:
                page.keyboard.press("Tab")
                focus = page.evaluate("""() => ({skip: document.activeElement.matches('.skip-link'), outline: getComputedStyle(document.activeElement).outlineStyle, width: parseFloat(getComputedStyle(document.activeElement).outlineWidth)})""")
                if not focus["skip"] or focus["outline"] == "none" or focus["width"] < 2.5:
                    errors.append((route, "keyboard", "first Tab does not reveal skip link and visible focus outline"))
                for _ in range(5):
                    page.keyboard.press("Tab")
                    valid = page.evaluate("!!document.activeElement && document.activeElement.matches('a,button,input,select,textarea,body')")
                    if not valid:
                        errors.append((route, "keyboard", "Tab sequence landed on unexpected target"))
                        break
                keyboard_checked.add(route)

            for href in detail["links"]:
                parsed = urlparse(href)
                if parsed.netloc == "127.0.0.1:8765":
                    target = parsed.path or route
                    internal_targets.add(target)
                    if parsed.fragment:
                        fragments.append((route, target, parsed.fragment))
            if label == "mobile":
                output = SCREENSHOT_ROOT / slug / f"{label}.png"
                output.parent.mkdir(parents=True, exist_ok=True)
                page.screenshot(path=str(output), full_page=True)
            page.remove_listener("requestfailed", failed_handler)
            page.remove_listener("console", console_handler)
            page.remove_listener("response", response_handler)

        for label, width, height in VIEWPORTS[:2]:
            page.set_viewport_size({"width": width, "height": height})
            page.goto(BASE_URL + route, wait_until="domcontentloaded")
            page.wait_for_function('document.querySelector(\'link[href="/styles.css"]\')?.sheet !== null', timeout=7000)
            output = SCREENSHOT_ROOT / slug / f"{label}.png"
            output.parent.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=str(output), full_page=True)

    for destination in sorted(internal_targets):
        result = page.request.get(BASE_URL + destination)
        if result.status != 200:
            errors.append(("internal navigation", f"{destination} returned {result.status}"))
    for source, target, fragment in sorted(set(fragments)):
        page.goto(BASE_URL + target, wait_until="domcontentloaded")
        if not page.evaluate("id => !!document.getElementById(id)", fragment):
            errors.append((source, f"broken fragment {target}#{fragment}"))

    # Keyboard-only horizontal table use on mobile: Tab to the table group, then scroll with an arrow key.
    mobile_guide = browser.new_page(viewport={"width": 390, "height": 844})
    mobile_guide.goto(BASE_URL + "/crafting/carpenter/1-20.html", wait_until="domcontentloaded")
    mobile_guide.wait_for_function('document.querySelector(\'link[href="/styles.css"]\')?.sheet !== null', timeout=7000)
    found_table = False
    for _ in range(100):
        mobile_guide.keyboard.press("Tab")
        if mobile_guide.evaluate("document.activeElement.matches('.table-wrap[role=\"group\"][tabindex=\"0\"]')"):
            found_table = True
            break
    if not found_table:
        errors.append(("keyboard table navigation", "could not Tab to the published guide's table region"))
    else:
        before = mobile_guide.locator(".table-wrap").first.evaluate("element => element.scrollLeft")
        mobile_guide.keyboard.press("ArrowRight")
        after = mobile_guide.locator(".table-wrap").first.evaluate("element => element.scrollLeft")
        if after <= before:
            errors.append(("keyboard table navigation", "ArrowRight did not scroll the focused table"))

    reduced = browser.new_page(reduced_motion="reduce", viewport={"width": 390, "height": 844})
    reduced.goto(BASE_URL + "/", wait_until="domcontentloaded")
    reduced.wait_for_function('document.querySelector(\'link[href="/styles.css"]\')?.sheet !== null', timeout=7000)
    motion = reduced.evaluate("getComputedStyle(document.documentElement).scrollBehavior")
    if motion != "auto":
        errors.append(("reduced motion", f"scroll behavior is {motion}"))
    browser.close()


def luminance(color):
    values = [int(color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
    values = [value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4 for value in values]
    return 0.2126 * values[0] + 0.7152 * values[1] + 0.0722 * values[2]


def contrast(foreground, background):
    high, low = sorted((luminance(foreground), luminance(background)), reverse=True)
    return (high + 0.05) / (low + 0.05)


PAIRS = {
    "body text on paper": ("#20362d", "#f4f0df"),
    "muted text on paper": ("#59695d", "#f4f0df"),
    "link on paper": ("#356e55", "#f4f0df"),
    "scope note text": ("#4f6255", "#e9e4d2"),
    "table body text": ("#4f6255", "#f4f0df"),
    "header navigation": ("#e4e5d7", "#102f29"),
    "header action": ("#102f29", "#e0c98d"),
    "contents navigation": ("#f2f0e3", "#173e33"),
    "draft status": ("#62431f", "#f0e1c2"),
    "fact card supporting text": ("#d1d8cd", "#102f29"),
    "footer supporting text": ("#d0d8cb", "#102f29"),
}
contrast_results = {name: round(contrast(*colors), 2) for name, colors in PAIRS.items()}
for name, ratio in contrast_results.items():
    if ratio < 4.5:
        errors.append(("contrast", f"{name} is {ratio}:1 (below 4.5:1 normal-text threshold)"))

print(f"Production baseline: {PRODUCTION_BASE}")
print(f"Inventory routes: {len(BASE_ROUTES)}; title/description and prior IDs checked on all routes")
print(f"Non-home page content comparisons (new Carpenter contents links excluded): {content_compared}/{max(0,len(BASE_ROUTES)-1)}")
print(f"Browser viewport runs: {len(BASE_ROUTES) * len(VIEWPORTS)}; screenshots: {sum(1 for _ in SCREENSHOT_ROOT.rglob('*.png'))}")
print(f"Internal destinations: {len(internal_targets)}; fragments: {len(set(fragments))}")
print(f"Keyboard routes: {len(keyboard_checked)}; reduced motion: {motion}")
print(f"Measured contrast ratios: {contrast_results}")
print(f"Local web-font fallback cases: {font_fallbacks}")
print(f"Console errors: {console_errors}")
print(f"Failures: {errors}")
if errors:
    raise SystemExit(1)
