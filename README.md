# XIV Level 0

A beginner-first guide to **Final Fantasy XIV**, written for someone starting from absolutely nothing.

## Mission

Help a player progress from a fresh character and a fresh account into a confident, self-sufficient FFXIV player. Guides assume the reader:

- Is starting at level 1 on a brand-new character.
- Has no gil, gear, mounts, unlocks, retainers, or established characters to rely on.
- Has no experienced friend supplying items, money, or shortcuts.
- May be playing on the Free Trial, or on a newly purchased full account.
- May know nothing about FFXIV terminology, systems, or progression.

**Editorial rule: assume nothing.** Explain what to do, where to go, how to unlock it, what it costs, and whether it is available on the Free Trial. Clearly distinguish Free Trial limitations from full-account options. Never assume access to paid expansions, market-board purchases, player-to-player trading, or resources a fresh account would not have.

The intended journey starts with a true beginner and builds understanding step by step: character creation, first quests, combat and jobs, main scenario progression, systems and unlocks, gear, gil, travel, duties, and eventually broader play.

There is no published guide content yet. This repository currently provides only the static-site foundation.

## Cloudflare Pages

Connect this GitHub repository to Cloudflare Pages.

- **Production branch:** `main`
- **Framework preset:** None
- **Build command:** Leave empty
- **Build output directory:** `/` (repository root)
- **Root directory:** `/`

Cloudflare Pages serves `index.html` directly. No build step is required.

## Local preview

Serve the repository root with any static file server:

```bash
python -m http.server 8000
```

Then visit http://localhost:8000.
