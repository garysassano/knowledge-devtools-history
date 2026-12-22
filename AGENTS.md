# Maintaining developer tool histories

Read [plan.md](plan.md) and the target topic before editing. Close the gaps listed there as official evidence becomes available.

- Keep tool selection in each topic README and narrative in history.md. Record platform support in the DEaC adoption matrix.
- Link dates to official sources only: project or vendor announcements, release records, changelogs, docs and press releases. Never link personal blog posts. Label previews, releases, acquisitions, renames and shutdowns precisely. Preserve uncertainty and attribute interpretations.
- When a tool is renamed, use the current name everywhere, record the former name and rename date, and keep the original first-release date.
- When adding or removing a tool or category, update the counts, scope and gaps in plan.md and the root README.
- Keep personal preferences and setup commands out. This repository explains what happened and what suits which case; the maintainer’s own choices and project setup live elsewhere.
- Update “Using this to choose a tool” in the root README when a new turning point adds or contradicts a pattern.
- Verify current availability before recommending tools. A historical adoption record can outlive the product.
- Keep prose unwrapped. Run `biome check --write .`, `scripts/check-docs.py` (links, headings and table order) and `git diff --check`. Inspect diagrams when changed. CI runs the same checks.
