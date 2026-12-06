# XIV Level 0 — Redesign Test Results

**Checked:** 2026-12-05 (America/Chicago)
**Production baseline:** `main` at `9499e19809ec3d1b2fd826c0506ce152cba9e1d5`
**Target branch:** `redesign/live-site-overhaul`

## Automated checks

- `python audit/test_redesign.py` — passed. The local static server served 19 routes at 1440×1000, 768×1024, and 390×844 (57 route/viewport runs and 57 screenshots). All page loads returned HTTP 200.
- Route inventory and metadata comparison against the production baseline — 19/19 routes, title/description metadata and pre-existing content IDs retained. Non-home content text comparison passed 18/18; only the homepage has intentional availability labels and a direct published-guide action.
- Internal page destinations — 19/19 returned HTTP 200. Internal fragments — 33/33 resolved. No duplicate IDs.
- Browser run — no console errors, page-level failures, local asset failures, or document horizontal overflow. The local stylesheet loaded on each route. Two optional Google Fonts CSS requests failed on home tablet/mobile captures; system fallback rendered successfully. Production network-idle checks had Google Fonts and local stylesheets load across all 19 routes.
- Accessibility assertions — all routes expose a skip link, main landmark, labelled primary navigation, named links/buttons, and valid heading sequence. All 16 editorial routes retain both draft warnings. Reduced-motion setting was emulated. All routes could reach the skip link with keyboard focus.
- At mobile width, the Carpenter table scroller received keyboard focus after 17 Tabs; ArrowRight moved its scroll position from 0 to 40px while the document remained within the viewport.
- Selected theme contrast pairs were calculated from implemented colors: body text/paper 11.29:1; muted text/paper 5.10:1; link/paper 5.23:1; scope note 5.14:1; table body 5.72:1; header navigation 11.29:1; header action 8.84:1; contents navigation 10.35:1; draft status 6.94:1; fact-card support 9.87:1; footer support 9.84:1. These representative pairs exceed WCAG AA text contrast thresholds; this is not an exhaustive automated contrast audit.
- HTML validation — passed with `html-validate` 11.25.0. The repository’s lower-case doctype/void-tag style conventions and native-element preference rules were disabled; remaining validator rules passed.
- `git diff --check` — passed.

## Visual review and limitations

All 19 routes have production and redesign full-page screenshots at each requested viewport. Reviewed representative before/after home mobile, redesign home desktop, crafting hub desktop, and Carpenter guide mobile captures. The Carpenter guide at phone width now stacks route cards, uses readable notice/table colors, wraps the contents links, and contains wide-table scrolling. Production-before captures document the original clipping and low-contrast table/notice treatment.

Core Web Vitals were not measured. External links were not exhaustively requested. No formal screen-reader session or complete page-wide WCAG audit was performed. No published gameplay instructions were fact-checked or edited as part of the visual redesign.

## Reproduction

From the repository root, run `python -m http.server 8765` in one terminal and `python audit/test_redesign.py` in another. HTML validation command:

`npx --yes html-validate --rule=doctype-style:off --rule=void-style:off --rule=prefer-native-element:off index.html (Get-ChildItem crafting -Recurse -Filter *.html | ForEach-Object { $_.FullName })`
