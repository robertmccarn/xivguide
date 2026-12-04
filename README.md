# XIV Level 0

Beginner-first Final Fantasy XIV progression guides for a genuinely fresh character and account, with **crafting and gathering as the flagship focus**.

## Project mission

Help a new player become capable and self-sufficient without assuming inherited gil, gear, materials, mounts, retainers, unlocks, established characters, or help from veteran players.

The default route assumes normal MSQ progression: the Main Scenario Quest has advanced at least as far as the class or job level covered by a guide. A Blacksmith guide for level 13, for example, may assume the character has progressed the MSQ to at least around level 13. This is not a no-MSQ challenge.

Guides explain prerequisites, where to go, what to unlock, required materials and how to obtain them, step-by-step progression, and Free Trial versus paid-account differences. Other crafting and gathering classes are not assumed to be leveled.

## Project documentation

- [Project Bible](docs/PROJECT_BIBLE.md) — mission, canonical player assumptions, content priorities, research and editorial standards.
- [Agent Instructions](AGENTS.md) — instructions for AI agents and contributors.
- [Self-References and Repository Map](docs/SELF_REFERENCES.md) — canonical document index, terminology, and cross-reference rules.

## Site status

The static site now includes a Crafting hub and its first detailed route: [Carpenter levels 1–20](crafting/carpenter/1-20.html). The remaining seven crafter guides are planned and will be added as they are researched and verified.

## Cloudflare Pages

Connect this GitHub repository to Cloudflare Pages.

- **Production branch:** `main`
- **Framework preset:** None
- **Build command:** Leave empty
- **Build output directory:** `/` (repository root)
- **Root directory:** `/`

Cloudflare Pages serves `index.html` directly. No build step is required.

## Local preview

```bash
python -m http.server 8000
```

Then visit http://localhost:8000.
