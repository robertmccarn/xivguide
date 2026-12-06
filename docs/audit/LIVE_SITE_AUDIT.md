# XIV Level 0 — Full Live Website Audit

**Audit date:** 2026-12-05 (America/Chicago)
**Production:** https://xivguide.robertmccarn.workers.dev/
**Observed production/main SHA:** `9499e19809ec3d1b2fd826c0506ce152cba9e1d5`
**Implementation branch:** `redesign/live-site-overhaul`

## Executive findings

- The hub exposes 19 page routes: homepage, Crafting hub, one published Carpenter guide, and 16 editorial research pages. All 19 returned HTTP 200 in direct browser navigation.
- The five expected production page templates are present. All 16 drafts visibly say `EDITORIAL DRAFT · VERIFICATION PENDING` and include a second warning at the end. No unverified draft was represented as a finished player-facing guide in the inspected pages.
- An initial `DOMContentLoaded`-timed browser sample recorded stylesheets before page loading settled. A follow-up waited for `networkidle` on all 19 production routes: every route had `/styles.css`; the first request returned 200 and subsequent conditional requests returned 304. No stylesheet request failed and no console errors were observed. No Cloudflare delivery failure was reproduced.
- Production Carpenter screenshots show the intended paper palette, but the old cascade creates concrete visual failures: the scope notice has dark text over a dark surface; route cards and tables become too narrow or clip text; dark fact cards retain unsuitable colors; pale text is difficult to read in quest cards. These are source CSS cascade/layout issues, not missing CSS.
- No image elements are used by the 19 rendered routes. Fonts are linked through Google Fonts; local and external stylesheet requests settled successfully during the complete production check.
- No duplicate IDs, broken in-page anchors, missing image elements, or document-level horizontal overflow were found in the sampled template checks. This does not assess every outbound URL.

## Route inventory

All listed routes returned HTTP 200 and browser `document.title` / H1 / description were observed across the route crawl. The browser canonicalized `.html`-less requests to the deployed static file routes; current hub links use the source `.html` paths. The routes were rendered at 1440×1000, 768×1024, and 390×844. `audit/screenshots/before/<route-slug>/{desktop,tablet,mobile}.png` contains one full-page capture per route and size (57 images total).

| Production URL path | Page type / template | Navigation entry | Content status | Result |
|---|---|---|---|---|
| `/` | Homepage / expedition landing | Root; global brand link | Intro, three principles, category cards, route outline, readiness note | 200; page-level width fits all viewports |
| `/crafting/` | Crafting library / class grid | Homepage Crafting card; page links | Eight classes, 16 research links, one published Carpenter link, draft notice | 200; hub route |
| `/crafting/carpenter/1-20.html` | Published guide / instructional long-form | Hub’s Published route card | Full route, materials, quests, vendor and materia sections | 200; visible source-level contrast and narrow-table issues |
| `/crafting/{carpenter,blacksmith,armorer,goldsmith,leatherworker,weaver,alchemist,culinarian}/1-20-research.html` | Editorial stem / verification checklist (8 routes) | Matching class card, 1–20 range | Research leads and outstanding verification tasks | 200; draft state visible |
| `/crafting/{carpenter,blacksmith,armorer,goldsmith,leatherworker,weaver,alchemist,culinarian}/20-35.html` | Editorial stem / bracket plan (8 routes) | Matching class card, 20–35 range | Research leads and outstanding verification tasks | 200; draft state visible |

**Total:** 19 unique page paths; 57 production viewport captures. The homepage has no separate Gathering, Combat, or Systems pages. Those cards and the “Explore the route” link point to `#coming-soon`, so they are placeholders within the existing homepage, not missing accessible page routes. No duplicate route surfaced in the hub crawl. `/sitemap.xml` returns 404. No other `.html` files exist outside these 19 source routes at the current checkout.

## Screenshots and visual audit

Screenshot root: [`../../audit/screenshots/before`](../../audit/screenshots/before/)

- Homepage: `home/{desktop,tablet,mobile}.png`
- Hub: `crafting/{desktop,tablet,mobile}.png`
- Published guide: `crafting-carpenter-1-20/{desktop,tablet,mobile}.png`
- Drafts: `crafting-<class>-<range>/{desktop,tablet,mobile}.png`

### Homepage

- Explorer’s Journal identity is immediately recognizable: parchment ground, forest header, Literata serif display text, DM Sans body copy, cartographic art built in markup/styles, and journal-style callouts.
- The large hero and four-card “Choose your path” section take considerable vertical space. Only Crafting points to a library; other categories route to the note rather than distinct destinations.
- At 768px the header wraps its primary CTA onto a second row. At 390px the menu stays in a horizontal row, leaving “Repository” partially clipped in the interactive capture. The route step numbers/icons visually overlap the decorative numbering in the narrow capture. Compare the [production homepage mobile capture](../../audit/screenshots/before/home/mobile.png) with the [redesigned homepage mobile capture](../../audit/screenshots/after/home/mobile.png): the redesign uses a two-column discovery grid and removes the duplicate-looking number treatment.

### Crafting hub

- It presents all eight crafters with range links and clearly differentiates the single published Carpenter path from research drafts.
- The stylesheet loaded in the settled production check. The eight class cards and their paired range actions form a clear directory; the main opportunity is to make published versus research routes easier to distinguish.
- The hub’s two-column class grid collapses cleanly to one column at phone width when CSS applies. The published route is presented as an additional full-width action in Carpenter’s card.

### Published Carpenter 1–20

- The production stylesheet loads, but overlapping global/template rules produce an unreadable scope notice, overly narrow route cards, and light table text on light rows in the captured mobile view.
- The stylesheet source contains legacy global dark surfaces and pale text rules that conflict with the journal paper palette. The captured notice and table cells show the practical result. Metadata pills are also low contrast on paper.
- At 390px the production route cards narrow their text into short stacked fragments. Three wide tables require horizontal scrolling and provide no visible scroll hint. The redesign retains contained scrolling and adds a cue. See [production Carpenter mobile capture](../../audit/screenshots/before/crafting-carpenter-1-20/mobile.png): the route cards become excessively narrow, the “Who this route assumes” notice is dark-on-dark, and white table text blends into the paper rows. The corresponding [redesigned Carpenter mobile capture](../../audit/screenshots/after/crafting-carpenter-1-20/mobile.png) shows stacked route cards and readable notice/card colors; table text remains within a horizontally scrollable table with a visible cue.
- At 768px, earlier local preview showed guild details squeezing into two columns. The working CSS now stacks that detail split under 900px.

### Editorial pages

- Editorial drafts use one consistent long-form template, with a top status banner and end warning. Paragraphs and lists are legible at phone width when local styles are present; wide tables are held inside `.table-wrap` scrollers.
- Research pages contain explicit checklists and uncertainty statements. Their copy must remain an editorial stem until the evidence requirements in the Project Bible are met.

## Technical investigation

### Browser/HTTP evidence

- All 19 routes returned HTTP 200 in direct route checks. Production `/styles.css` returned HTTP 200 when fetched directly, and `sitemap.xml` returned 404.
- The production browser diagnostic run recorded no duplicate IDs, broken fragment links, failed image elements (zero `<img>` elements), or page-level overflow at the desktop viewport check. Each route has a distinct title and description.
- The first stylesheet inventory was sampled at `DOMContentLoaded` and was too early to establish delivery. The settled rerun waited for `networkidle` on every route and observed the local stylesheet on all 19 pages, with HTTP 200/304 responses and no failed requests. This audit does not establish a production CSS delivery defect.
- No JavaScript is used by the pages. The settled route crawl reported no browser console errors, failed network requests, or failed stylesheet loads. The browser audit did not measure Core Web Vitals or audit outbound links exhaustively.
- Performance vitals (LCP/CLS) were not measured; there are no content images or application JavaScript bundles in the observed pages. External Google Fonts are the only observed third-party rendering dependency.

### Source/configuration comparison

- Local working `HEAD` and fetched production `main` SHA match exactly before this redesign (`9499e198...`). The source contains one `styles.css`; the homepage and hub link it via `/styles.css`, published Carpenter also links it, and draft HTML includes Google Fonts plus `/styles.css`.
- `styles.css` has accumulated multiple generations of global dark styles, journal overrides, published page exceptions, and repeated media rules. This lets specificity and source order produce page-family differences. A specific old global `.notice` style has dark translucent background; its journal override changes background, but old foreground remains a high-contrast failure.
- Production contains no route-local image dependencies. There is no `sitemap.xml`. No deployment manifest/config identifies the exact Cloudflare serving pipeline in the HTML evidence. The exact Cloudflare cache or deployment cause cannot be proven from browser output alone. Current settled browser evidence identifies source cascade/layout problems. No Cloudflare edge/deployment fault was reproduced; account-level cache/deployment metadata was not available.
- No canonical tags were found on sampled pages. The titles and descriptions are unique and descriptive.

## Root causes and impact

1. **CSS cascade and guide readability (high):** legacy global rules conflict with the journal page palette. Replace the accumulated cascade with scoped, coherent page-family rules and correct contrast/layout.
2. **Navigation state clarity (medium):** home category links return to the general availability note. Keep those links clearly marked in research and link directly to the available Carpenter route.
3. **Long-guide wayfinding (medium):** add an on-page contents navigation with existing section anchors.
4. **Missing sitemap/favicon (low):** `/sitemap.xml` and `/favicon.ico` return 404; no favicon element exists in the observed head.

## Prioritized recommendations

### P0 — reliable reading and assets

- Consolidate to explicit template scopes (`.home-page`, `.crafting-page`, `.guide-page`, `.editorial-page`) and a single token set; remove duplicate legacy styles and page-specific overrides.
- Keep the single root stylesheet path consistent across all static page templates.
- Correct guide text, badge, notice, callout and table contrast. Keep focus outlines and visible link affordance.
- Add persistent screenshot/route QA for every route and screen size. Use local `file://`-independent static HTTP preview.

### P1 — guide library and reader wayfinding

- Give homepage one clear guide-discovery action and identify what is published versus being researched. Existing placeholders may remain, but they should be visibly “in research” and not imply a navigable guide.
- Keep eight-class hub; strengthen status labels and move the published Carpenter path to the first clear action. Maintain the sixteen draft pages and their pending status.
- Add accessible, visible contents links for the published guide; keep them wrapping on small screens and preserve every section anchor.
- Retain table wrappers and add a visible horizontal-scroll cue at phone widths. Keep material and quest data untouched.

### P2 — release quality

- Add sitemap and favicon only after content/base-path and brand asset conventions are decided. Add canonical tags if Cloudflare’s domain is the preferred canonical host.
- Validate WCAG AA contrast and measure LCP/CLS with a browser performance trace.
- Verify every external factual link and current game patch separately; this audit does not constitute editorial verification of game facts.

## Redesign design system specification

The finalized component system, token values, page architecture and viewport rules are recorded in [`REDESIGN_SPECIFICATION.md`](REDESIGN_SPECIFICATION.md).

## Implementation summary

- Implemented on branch `redesign/live-site-overhaul`, based on production `main` SHA `9499e19809ec3d1b2fd826c0506ce152cba9e1d5`.
- Replaced the accumulated, conflicting stylesheet with one compact, unified journal design system. Retained the original forest-and-paper identity while unifying colors, type, page family components, and breakpoints.
- Added a clear published Carpenter route link on home; labelled planned category cards “in research”; added an accessible contents nav and skip links. Preserved all current route paths, page titles/descriptions, and all published/draft prose.
- Captured 57 production “before” and 57 local redesign “after” screenshots in `audit/screenshots/before/` and `audit/screenshots/after/`, at the specified viewport sizes.
- Local Playwright verification: 19 routes × 3 sizes = 57 HTTP 200 page loads; the local stylesheet loaded, and no document-level overflow occurred at 1440, 768, or 390px. All 19 pages have skip links, a main landmark, and labelled primary navigation. All 16 editorial routes retained their draft markers. All 19 discovered internal page destinations returned 200; duplicate IDs were absent. One tablet capture had two Google Fonts file requests fail; the system font fallback rendered successfully.
- `git diff --check` passes. See [`SCREENSHOT_COMPARISON.md`](SCREENSHOT_COMPARISON.md) for the capture index and visual review notes.
- No deployment or merge was performed.

## Remaining limitations

- No live Cloudflare account/deployment metadata was available; this audit did not reproduce a delivery failure.
- LCP/CLS, exhaustive external-link checks, formal screen-reader review and exhaustive page-wide contrast audit remain outstanding.
- `capture_live.py` and `live_diagnostics.py` are audit utilities; they do not change production.
