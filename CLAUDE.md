# CLAUDE.md — working conventions for bigsmall

Read this first in every session, then `docs/STATE.md`, its "Pick up here" above all. Then `docs/PLAN.md` for context, `docs/LEARNINGS.md`'s topic index for known gotchas (and the entries touching your files), `docs/ARCHITECTURE.md` before touching code, `docs/DEPLOYMENT.md` before anything about hosting or domains, `docs/SEO.md` before adding a page, and `docs/RESEARCH.md` before sourcing a figure or a fact.

## The project in one paragraph

bigsmall is a static, client-side unit converter: web first, responsive, installable as a PWA later. The user types a number, a unit, or both into one box and sees the value in every unit of its category in a table under it, which is also where units are picked (ADR 0012, ADR 0013). There is no database and no server. The conversion engine is pure TypeScript in `packages/core`; the UI is an Astro site in `apps/web` whose islands are written against the React API and run on Preact through `preact/compat` (ADR 0007). Details in `docs/PLAN.md`.

## Current status (2026-10-21)

- **Where it stands.** Milestones 0 (setup), 1 (core engine), and 2 (smart input) are complete; milestone 3, the complete converter, is under way (`docs/PLAN.md` §13). Milestone 2's five-person usability test is set aside until the product gains traction; friends' feedback rounds give the signal for now (`docs/research/usability-test-1.md`).
- **What is live, and the converter as it stands:** `docs/STATE.md` ▸ "Current status".

## Pick up here

`docs/STATE.md` ▸ "Pick up here": what is next, what is open with Sean, the trials and their reverting commits. Kept current at every save and tidy (the `save` skill); history goes in the findings log.

## Non-negotiables

<!-- rules: 1 -->

_Read when a unit, core code, a component, a page, a behavior or a dependency is added or changed, when a decision is made or a gotcha is found, and before a push._

- **BS1. Our own product, every number checked.** Other converter sites are references, used freely: our units, names, grouping, and wording may match theirs, word for word. The concept, UX, design, and code are ours. Every factor and formula is checked on our own against the standard that defines it (NIST / BIPM first), wherever it was found, and every unit cites that standard (ADR 0020). A fact no standard defines (a cup of flour) is decided by the written rule in `docs/RESEARCH.md`, by the fact's kind, and held to its sources by a test (ADR 0022). _Applies when a unit, a factor, a formula or a fact is added or changed, and when another converter site is used as a reference._ (2026-10-15; was rule 1)
- **BS2. The core does the math and knows nothing of the page; the UI does no math and imports only from @bigsmall/core.** `packages/core` has zero runtime dependencies and never imports from the DOM, React or Preact, Astro, or `apps/web`. The UI never contains conversion math and imports only from `@bigsmall/core`. (ADR 0003) _Applies when code or a dependency is added to `packages/core`, or code to the UI._ (2026-10-06; was rule 2)
- **BS3. No one-off values.** Colors, type, radii, shadows, and motion come from semantic tokens through the Tailwind bridge (`bg-canvas`, `text-ink`, `rounded-md`...). No raw hex, rgb, px radii, or literal durations inside components. A new visual need means a new token in every theme, documented in `docs/DESIGN-SYSTEM.md`. `pnpm lint` runs a token guard that rejects raw values; when it flags one, use an existing token or bring the proposed new token to Sean in chat first. _Applies when a visual value is written in a component._ (2026-10-06; was rule 3)
- **BS4. No one-off components.** Check `apps/web/src/components` first. Extend rather than fork. Every component appears in `/dev/gallery`. _Applies when a component is needed._ (2026-10-06; was rule 4)
- **BS5. TSX for interaction, Astro for structure.** Anything the user interacts with is a TSX component written against the React API (imports from `'react'`), which runs on Preact through `preact/compat` (ADR 0007): work that must happen before the next key goes in a layout effect, and the first client render matches the server's. Astro files only scaffold pages and static content. Exceptions: the header menus (theme picker, keyboard shortcuts map) are plain HTML driven by the inline script in `Base.astro`, so they work before any bundle loads and add none (ADR 0002, re-examination), and so are the page's toolbars and the arrows between its planes (ADR 0014); and the wordmark at play is an Astro `<script>` (`lib/wordmark-motion.ts`) that loads with the page and runs only once the heading is hovered or tapped. _Applies when a page or an interactive part is built._ (2026-10-06; was rule 5)
- **BS6. Accessibility is a requirement.** Keyboard-operable, visible focus, labelled, 44 px targets, works at 320 px and 400 % zoom, respects reduced motion. Every theme passes the contrast test. Playwright runs axe on every page, the converter in every theme, and a keyboard walk checks that every Tab stop shows focus. _Applies when anything a visitor sees or operates is built or changed._ (2026-10-06; was rule 6)
- **BS7. Budgets are tests.** Lint, format, types, unit tests, build, the bundle budget, the SEO contract (`docs/SEO.md`), and the browser suite all gate a push: `pnpm check` before every push, the browser suite when behavior changed, and the same jobs in Actions when someone starts them (Sean, 2026-10-18; until then every push ran them and Vercel waited). Lighthouse budgets join at milestone 5. _Applies before a push._ (2026-10-06; was rule 7)
- **BS8. Behavior is specified before it is built.** A UI behavior change updates `docs/UX-SPEC.md` in the same change. _Applies when a UI behavior changes._ (2026-10-06; was rule 8)
- **BS9. Decisions are recorded.** Anything you would explain twice becomes an ADR in `docs/decisions/`. _Applies when a decision is made that would be explained twice._ (2026-10-06; was rule 9)
- **BS10. Learnings are logged.** A gotcha, workaround, or best practice found during work gets a dated entry in `docs/LEARNINGS.md` in the same change. _Applies when a gotcha, a workaround or a best practice is found._ (2026-10-06; was rule 10)
- **BS11. A tool takes its newest major whose peers are satisfied, and every pin or override is written down with its reason.** Newest tool majors whose peers are satisfied; pins and overrides are documented with reasons. Never drop accessibility tooling to make an upgrade work. (ADR 0005) _Applies when a tool or a dependency is added or upgraded._ (2026-10-06; was rule 11)

## Working habits

How work is checked, not limits on what to try: labs, trials, and experiments stay welcome (Sean, 2026-10-15).

- **Verify on the built site.** Motion, CSS, and anything the minifier rewrites are checked on `pnpm build` and its preview, not only the dev server.
- **Measure, never count.** Decide and test by a box's measured size and each theme's fonts, never a character count, a breakpoint standing in for width, or a number tuned to one machine.
- **Commit on the gate's exit status.** `pnpm check && git commit …`, never `;` (the `ship` skill).
- **Gauge the context at every close** (Sean, 2026-10-21): where the session stands is said after each ship or report, and a big task is chunked into phases that each close cleanly. Sean's standing rules S61 and S62 say it for every project since; this repo's words, as written: `docs/PLAYBOOK.md` ▸ "Working habits, in full".

## Commands

```bash
pnpm dev            # Astro dev server for apps/web (new Tailwind classes missing from a long-running one: re-save src/styles/global.css, docs/LEARNINGS.md)
pnpm build          # static site to apps/web/dist
pnpm bundle         # gzipped size of what the converter page ships (bundle:check enforces the budget)
pnpm test           # all Vitest projects (core + web)
pnpm e2e            # Playwright + axe (first time: pnpm --filter @bigsmall/web exec playwright install chromium webkit)
pnpm e2e:preview    # the browser suite against a build on astro preview :4322, when a dev server holds 4321 (pnpm build first)
pnpm preview        # astro preview of the build on :4322
pnpm seo:check      # the SEO contract every page in the sitemap meets (part of check)
pnpm lint
pnpm format         # or format:check
pnpm typecheck      # tsc for core, astro check for web
pnpm check          # lint + format check + typecheck + test + build + bundle check + SEO contract + the kit's shape check: the check before a push
pnpm --filter @bigsmall/web brand   # redraw the icons and the link preview image from the Daylight tokens
```

## Recipes

The steps of each are in `docs/PLAYBOOK.md` ▸ "Recipes": add a unit; add a brand's shoe chart; research a figure or a category; add a component; add a theme; add a page; add a keyboard shortcut; add a header menu; add a UI delay; change the icon or the link preview; ship; orchestrate; save; retire a lab; tidy up.

## How the docs and skills evolve

`docs/PLAYBOOK.md` ▸ "How the docs and skills evolve": every note has one home, a change carries its docs in the same commit, and the routines a session runs are skills.

## Where this project differs from the kit

`docs/PLAYBOOK.md` ▸ "Where this project differs from the kit": each difference with its reason.

## Commits

Conventional Commits: `feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`, `perf:`, `a11y:`, and `style:` for a visual trial, "(trial)" in its subject. Optional scope: `feat(core): add dry volume units`. Keep commits small and focused, each committed on the gate's exit status (Working habits).

## Profile (read by the global skills)

The kit (`~/Projects/claude-kit`, github.com/reelatlas/claude-kit) installs
global `orchestrate`, `tidy`, `ship`, `save`, `research-practice`, and the
sandbox skills, and this repo uses them; the block below is what they read.
`research` (`.claude/skills/research/`) is a project skill of its own: it
decides figures by kind (ADR 0022), beside the kit's `research-practice`
for practices.

```
gate: pnpm check
format: pnpm format
e2e: pnpm build && pnpm e2e:preview
e2e-when: a change to behavior or look
deploy: push main deploys bigsmall.work (Vercel); GitHub Actions by hand only
branch: main, no PRs
commits: Conventional Commits; a visual trial is style: with "(trial)" in its subject
tidy-base: git log --grep='(tidy)' -1 --format=%H
tidy-checklist: docs/TIDY-CHECKLIST.md
practices: docs-and-hygiene, testing-gates-and-shipping, frontend-and-design-system, backend-and-data (data sourcing only: every unit and table with its cited source in packages/core; no server, no database)
homes:
  spec: docs/UX-SPEC.md
  design: docs/DESIGN-SYSTEM.md
  design-inventory: docs/DESIGN-INVENTORY.md
  architecture: docs/ARCHITECTURE.md
  testing: docs/TESTING.md
  decisions: docs/decisions/
  learnings: docs/LEARNINGS.md
  findings: docs/research/findings-0-first-pass.md
  plan: docs/ROADMAP.md (the order and status; docs/PLAN.md is the project plan the items come from)
  state: docs/STATE.md
  playbook: docs/PLAYBOOK.md
  rules: CLAUDE.md "Non-negotiables"
  research: docs/research/
parts: apps/web/src/components/*.tsx; apps/web/src/components/*.astro; apps/web/src/features/**/*.tsx; apps/web/src/features/**/*.astro; apps/web/src/layouts/Base.astro; apps/web/src/pages/*.astro
tokens: apps/web/src/styles/global.css, apps/web/src/styles/themes/daylight.css, apps/web/src/styles/themes/midnight.css, apps/web/src/styles/themes/sakura.css, apps/web/src/styles/themes/neo-noir.css, apps/web/src/styles/themes/hardhat.css, apps/web/src/styles/themes/theorem.css, apps/web/src/lib/themes.ts
env: export PATH="/c/Users/seanr/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Program Files/GitHub CLI:$PATH"
shell: Git Bash on the Windows PC, zsh on the Mac
```
