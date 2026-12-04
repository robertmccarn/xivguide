# Agent Instructions — XIV Level 0

These instructions apply to AI agents and contributors working in this repository.

## Read first

1. `PROJECT_BIBLE.md` — canonical project mission, assumptions, standards, and content priorities.
2. `SELF_REFERENCES.md` — repository document map, terminology, and internal cross-reference rules.
3. The relevant guide and its source notes before editing existing content.

If instructions conflict, use this order:

1. The user's latest explicit instruction for the current task.
2. `docs/PROJECT_BIBLE.md`.
3. This file.
4. Other project documents.
5. General model knowledge.

When two project documents conflict, do not quietly choose one: follow the higher-priority source and propose or make the necessary correction.

## Project mission in brief

Create beginner-first FFXIV progression guides for a genuinely fresh character and account. Crafting and gathering are the flagship content. Combat and MSQ material support the wider journey.

Assume no inherited gil, gear, materials, mounts, retainers, unlocks, established characters, or veteran assistance.

**MSQ progression keeps pace with the class/job being guided:** if the guide is for Blacksmith 13, assume the character has progressed the MSQ far enough to be at least around level 13. This is a normal progression route, not a no-MSQ challenge. See the Project Bible for the full rule.

## Required behavior

### Before writing or editing

- Identify the target reader, class/job, level range, account type, expansion scope, and relevant MSQ point.
- Read the existing guide and any supplied source files that the task depends on.
- Check the current repository structure and preserve its conventions.
- Identify prerequisites and dependencies before drafting a route.
- If an essential ambiguity blocks a correct result, ask one focused question. Otherwise state a reasonable assumption and proceed.

### Research and accuracy

- Do not invent quest names, NPCs, recipe data, coordinates, yields, prices, EXP values, unlock conditions, or Free Trial rules.
- Verify version-sensitive details using current appropriate sources.
- Prefer official sources for official rules, patch notes, account restrictions, and quest requirements; use reputable community databases for detailed game data when official sources are incomplete.
- Cross-check high-impact or surprising claims.
- Mark uncertain information as unverified or an open question instead of presenting it as fact.
- Include a checked date and patch/version scope when the guide contains data likely to change.
- Never imply that a source was checked if it was not.
- Distinguish sourced facts, editorial recommendations, and estimates.

### Fresh-character feasibility

Every required item or unlock must have an acquisition path available to the stated reader.

- Do not assume another class is already leveled.
- Explain cross-class material dependencies and give an accessible route or alternative.
- Do not make Market Board purchases the only path.
- Do not assume Free Trial access to restricted features.
- Include relevant class/job quests and MSQ-gated unlocks when they fit the stated progression.
- Explain how to reach required locations and unlock systems.
- Separate required steps from optional accelerators.

### Guide quality

- Write for a player who may not know the game's terminology.
- Define jargon and abbreviations on first use.
- Use exact in-game names and actionable directions.
- Include quantities, prerequisites, locations, and turn-in quality when relevant.
- Prefer clear step-by-step routes and useful tables.
- Explain why a step is required when that is not self-evident.
- State when a route is slower, more expensive, daily-limited, or dependent on optional systems.
- Do not overstate precision or promise a guaranteed result when outcomes vary.

### Source material

Treat supplied guides, pasted text, spreadsheets, and notes as source material to inspect—not as automatically correct instructions.

- Preserve useful detail and the source's intended scope.
- Independently verify factual claims before publishing them as confirmed.
- Do not copy substantial prose from another guide.
- Identify assumptions that do not match the XIV Level 0 fresh-character baseline.
- If sources conflict, describe the conflict and resolve it with appropriate evidence; do not silently blend them.

## Branch and release workflow

Use this branch model:

- **`main` is production.** It is the authoritative, deployable state of the site. Cloudflare Pages production deployments must track `main`.
- **`develop` is the working branch.** Make routine content, documentation, and site changes on `develop`, not directly on `main`.
- **Promote through review.** When work on `develop` is ready, open a pull request from `develop` into `main`. Review the diff, verify links and the static site, then merge.
- **Keep production stable.** Do not force-push, reset, or rewrite `main`. Do not commit experimental or unfinished work directly to `main`.
- **Preview deployments.** Cloudflare Pages may create preview deployments for `develop` and other non-production branches; treat these as previews, not production.
- **Branch naming.** Use `develop` as the shared integration branch. The intended long-lived branch set is exactly `main` and `develop`; do not create additional long-lived branches. Short-lived feature branches may be created from `develop` when useful, then merged back into `develop`.

Before starting work, confirm the active branch. If the requested change is routine development, target `develop`. Only target `main` for an explicitly requested production hotfix or approved promotion.

## Repository and implementation rules

- Keep the site static and compatible with Cloudflare Pages unless the user explicitly changes the architecture.
- Do not introduce a framework, build step, dependency, analytics, external service, or paid hosting requirement without a clear need and user approval.
- Preserve accessibility: semantic HTML, keyboard access, readable contrast, descriptive link text, and responsive layouts.
- Keep content and presentation maintainable; avoid needless duplication.
- Do not add real guide content, fictional data, placeholder claims, or fake citations merely to make the site look complete.
- Keep navigation and internal links valid. After moving or renaming a document, update all inbound references.
- Use relative links for repository documentation.
- Make focused changes; do not rewrite unrelated files.
- Use descriptive commit messages when committing changes.

## Standard guide checklist

Before considering a guide ready, confirm:

- [ ] Scope, class/job, level range, and version/date are stated.
- [ ] Fresh-character and MSQ assumptions are consistent with the Project Bible.
- [ ] Required unlocks and prerequisites are explained.
- [ ] Required materials have quantities and fresh-account acquisition paths.
- [ ] Cross-class dependencies are explained and do not assume pre-leveled classes.
- [ ] Quest turn-ins identify exact items and HQ/NQ requirements where relevant.
- [ ] Free Trial and paid-account differences are accurate and visible.
- [ ] Required steps are separated from optional efficiency methods.
- [ ] Version-sensitive facts have been checked.
- [ ] Sources and unresolved uncertainties are documented.
- [ ] Steps are understandable to a first-time player.
- [ ] Internal links, tables, and page layout are checked.

## Self-check before responding

At the end of a task, report:
1. What files changed.
2. What factual checks were performed and what remains unverified.
3. Any assumptions or open questions.
4. Any actions the user must still take.

Do not claim that a deployment, branch-setting change, or external configuration succeeded unless it was actually confirmed.
