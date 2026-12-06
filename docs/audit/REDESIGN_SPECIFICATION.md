# XIV Level 0 — Explorer’s Journal Redesign Specification

**Prepared:** 5 December 2026
**Production baseline:** `main` at `9499e19809ec3d1b2fd826c0506ce152cba9e1d5`
**Implementation branch:** `redesign/live-site-overhaul`

## Design goals

Preserve the Explorer’s Journal identity and make the available guides easier to find, scan, and read. The site remains static and dependency-free. Content accuracy, publication state, routes, titles, and descriptions are preserved. Navigation and layout should work without JavaScript and adapt to narrow screens without document-level horizontal scrolling.

## Information architecture

1. **Home:** Introduce the fresh-character promise, provide the primary guide-library action, show the published Carpenter route, summarize the broad progression journey, and mark unready subject areas as in research.
2. **Crafting library:** Present all eight Disciples of the Hand in a consistent two-column class directory. Each class card links to its two editorial ranges. Carpenter’s published 1–20 route is surfaced as a separate, clearly labelled action. A visible note explains that research drafts are not verified instructions.
3. **Published guide:** Keep the route in a focused reading column. Preserve its original text and section IDs. Add an “On this page” link row, a prominent scope/assumptions note, distinct milestone cards, and horizontally scrollable tables with a phone-width scroll cue.
4. **Editorial research pages:** Preserve every existing research stem. The top status and bottom warning remain explicit, and the range links make sibling drafts easy to reach.

## Visual system

### Identity

The journal keeps its parchment ground, deep forest masthead, gold rule, cartographic illustration, field-note callouts, and restrained class-specific accents. Decorative elements support hierarchy but do not carry the only meaning.

### Typography

| Use | Typeface | Typical scale |
|---|---|---|
| Display titles and section headings | Literata, Georgia fallback | 2–5.6rem, responsive |
| Paragraphs, labels, controls | DM Sans, system fallback | 0.72–1.2rem |
| Long-form body | DM Sans | 1rem equivalent, line-height 1.7–1.8 |
| Tables and metadata | DM Sans | 0.75–0.9rem |

Google Fonts remain progressive enhancement; system fonts preserve a usable layout when the font service is unavailable.

### Color tokens

| Token | Value | Use |
|---|---|---|
| Forest 950 | `#102f29` | Header, major dark surfaces, primary text accent |
| Forest 900 | `#173e33` | Navigation bars, table headers |
| Forest 800 | `#245644` | Primary action |
| Forest 700 | `#356e55` | Links and secondary action |
| Paper | `#f4f0df` | Site background |
| Paper raised | `#fbf8eb` | Long-form draft surface |
| Paper deep | `#e7dfc8` | Section background |
| Ink | `#20362d` | Main text |
| Muted | `#59695d` | Supporting text on paper |
| Gold | `#c4a35e` | Borders and dividers |
| Gold light | `#e0c98d` | Dark-surface accent |

Link and body colors remain distinct from their paper backgrounds. Keyboard focus uses a visible 3px outline. Draft state uses an amber label and explanatory copy, never color alone.

## Component library

- **Site header:** brand lockup, compact global navigation, one page-specific action; navigation wraps into its own horizontally accessible row on phones.
- **Primary action:** forest button with visible label and gold offset accent.
- **Field note:** paper inset with gold left rule and concise status/assumption text.
- **Guide card:** category accent, number, title, description, clear availability state, and destination cue.
- **Craft class card:** class identity and two range actions; published guide action spans the card when available.
- **Draft status:** high-contrast “EDITORIAL DRAFT · VERIFICATION PENDING” marker plus a full warning near the content end.
- **Reading metadata:** compact rounded tokens with readable forest text on sage fill.
- **Route/milestone card:** numbered, semantic lists with consistent alignment and spacing.
- **Quest card:** distinct level tag, quest title, hand-in summary, and reference action.
- **Fact card:** forest surface for a short named place/vendor fact.
- **Data table:** semantic table in a keyboard/pointer-scrollable wrapper. Phone layouts show a scroll hint.
- **On-this-page links:** visible, wrap-capable guide anchors without hiding section headings.
- **Footer:** consistent brand, attribution, and repository link.

## Viewport behavior

| Width | Layout behavior |
|---|---|
| Desktop (1440px) | Two-column home hero; four home category cards; two-column class library; two-column Carpenter milestone groups; readable long-form max width; persistent desktop guide anchor bar. |
| Tablet (768px) | Home hero stacks; category cards use two columns; class cards use two columns; guide fact splits stack; navigation wraps; long-form content stays in one reading column. |
| Mobile (390px) | Compact two-column home discovery cards; one-column crafting class cards; stacked hero and route section; all guide anchor links wrap into view; tables scroll inside their wrappers; no document-level horizontal overflow. |

At 370px and below the home discovery cards use one column. Reduced-motion preferences disable smooth scrolling and transitions.

## Technical constraints

- Static HTML and one root `styles.css`; no framework, build system, analytics, or JavaScript requirement.
- All 19 current route paths remain in place.
- Preserve SEO title and description values; no factual guide prose or draft status is changed by this redesign.
- Use absolute root paths for site navigation because the production host serves a root-based static site.
- Run route and viewport checks against a local HTTP server, not `file://`.

## Implementation notes

- At phone widths the guide contents links wrap and become static so they do not obscure the reading area; the persistent anchor bar is limited to wider desktop layouts.
- Table wrappers expose keyboard focus with a visible outline, group semantics, and an accessible scroll label. On narrow screens they contain horizontal table scrolling.
- Global navigation links have a minimum 40px touch height on mobile.
- The implementation retains static HTML/CSS and adds no packages, build step, JavaScript, or external service.