# XIV Level 0 — Redesign Changelog

**Date:** 2026-12-05
**Branch:** `redesign/live-site-overhaul`
**Baseline:** production `main` SHA `9499e19809ec3d1b2fd826c0506ce152cba9e1d5`

## Site implementation

- Replaced the accumulated global/override stylesheet with one responsive Explorer’s Journal system for the homepage, crafting library, published guide, and editorial templates.
- Updated homepage availability labels and added a direct link to the published Carpenter route. Retained the existing eight class entries and all 19 route paths.
- Added consistent skip links, main landmarks, labelled navigation, breadcrumb/related-navigation names, and keyboard-accessible labelled table scrollers. Improved mobile touch target height and focus visibility.
- Preserved page titles, descriptions, route IDs, guide prose, published content, and all editorial draft labels/warnings. No guide facts or editorial claims were added or revised.
- Added repeatable Playwright route/viewport checks and audit documentation.

## Evidence package

- Organized 57 production captures under `audit/screenshots/before/<route>/<viewport>.png` and captured 57 redesign renders under `audit/screenshots/after/<route>/<viewport>.png`.
- Added live inventory/technical findings, design specification, test results, and before/after index in `docs/audit/`.
- Local font requests remain progressive enhancement; no package, framework, build process, analytics, or service dependency was introduced.

No production deployment or merge was performed.
