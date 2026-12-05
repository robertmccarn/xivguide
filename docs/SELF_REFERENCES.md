# Self-References and Repository Map

This document explains how project documents refer to one another. It is an index and navigation aid; it does not override the Project Bible.

## Canonical references

| Document | Purpose | Authority |
|---|---|---|
| [Project Bible](PROJECT_BIBLE.md) | Mission, player assumptions, content priorities, research and editorial standards | Canonical project policy |
| [Agent Instructions](../AGENTS.md) | Instructions for AI agents and contributors | Must follow the Project Bible |
| [Repository README](../README.md) | Public-facing project summary and site setup | Summary only; must agree with the Bible |
| [Crafting guide stems](guides/crafting/README.md) | Editorial index and shared verification standards for all eight Disciples of the Hand | Working guide content; not publication-ready |
| [Carpenter 1–20 source notes](sources/carpenter-1-20.md) | Evidence, quest material arithmetic, and route decisions for the first crafting guide | Guide-specific research |

## Published guide entry points

- [Crafting hub](../crafting/index.html) — Explorer's Journal index for all eight crafting classes and both editorial ranges.
- [Carpenter 1–20](../crafting/carpenter/1-20.html) — first published class route.

## Integrated editorial pages

All sixteen editorial stems now have matching site pages. These pages retain their research content and are explicitly labelled verification pending; they are not verified player-facing walkthroughs.

| Class | Levels 1–20 research draft | Levels 20–35 research draft |
|---|---|---|
| Carpenter | [Page](../crafting/carpenter/1-20-research.html) | [Page](../crafting/carpenter/20-35.html) |
| Blacksmith | [Page](../crafting/blacksmith/1-20-research.html) | [Page](../crafting/blacksmith/20-35.html) |
| Armorer | [Page](../crafting/armorer/1-20-research.html) | [Page](../crafting/armorer/20-35.html) |
| Goldsmith | [Page](../crafting/goldsmith/1-20-research.html) | [Page](../crafting/goldsmith/20-35.html) |
| Leatherworker | [Page](../crafting/leatherworker/1-20-research.html) | [Page](../crafting/leatherworker/20-35.html) |
| Weaver | [Page](../crafting/weaver/1-20-research.html) | [Page](../crafting/weaver/20-35.html) |
| Alchemist | [Page](../crafting/alchemist/1-20-research.html) | [Page](../crafting/alchemist/20-35.html) |
| Culinarian | [Page](../crafting/culinarian/1-20-research.html) | [Page](../crafting/culinarian/20-35.html) |

## Core terms

- **Fresh character/account:** A new character with no inherited resources or established-character assistance.
- **MSQ:** Main Scenario Quest progression. The default route assumes the player advances the MSQ normally.
- **MSQ-paced level:** The MSQ has progressed at least as far as the class/job level covered by the guide. This is a planning assumption, not a claim that every class/job and MSQ quest has identical level numbers.
- **Flagship content:** Crafting and gathering guides, which are the project's primary content focus.
- **Optional accelerator:** A useful route, system, consumable, or unlock that is not required to complete the core route.
- **Fresh-account acquisition path:** A way for the reader to obtain a required item or unlock using only resources and systems reasonably available to the stated fresh-character progression.

## Cross-reference rules

1. Link to the Project Bible when explaining a global assumption; do not copy a competing version of the policy into a guide.
2. Link to Agent Instructions for repository workflow and contribution rules.
3. Link to this file when a contributor needs the canonical document map or terminology.
4. Guide pages should link to relevant prerequisite guides and explain the prerequisite in context. A link alone is not enough when the reader needs to know why the prerequisite matters.
5. Use relative links inside repository documentation.
6. When renaming or moving a canonical document, update this map, the README, and all inbound links.
7. Avoid circular references that force readers to chase documents for basic instructions. Each document should be useful on its own for its stated purpose.
8. The Project Bible is the policy source of truth; this map is not a second policy source.

## Content relationships

A typical crafting or gathering guide may depend on:
- The relevant class unlock and class quest guide.
- A gathering guide for raw materials.
- A crafting guide for intermediate materials.
- An MSQ/unlock guide for gated locations or systems.
- A Free Trial/account limitations reference.

Document these dependencies explicitly. Do not assume that a reader has completed a linked guide unless the prerequisite is part of the stated baseline.

## Updating this map

When adding a canonical project document:
1. Add it to the canonical references table.
2. State whether it is policy, procedure, reference data, or guide content.
3. Link to it from the README if it is useful to contributors or readers.
4. Keep the Project Bible as the sole source of global editorial policy.
