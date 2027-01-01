# Roadmap

Owner: Sean. Started 2026-10-06. Goal: a static, client-side unit converter, one box and its table, launched on bigsmall.work with its pair pages.

MVP: the converter as it is live, its shoe size and cooking facts researched again, every word reviewed, easy to use for everyone, and its first search pages up. An item tagged `mvp` is needed for it, `assess` is mine to judge first, and no tag means after it.

The order work is taken in. An item keeps its id for good (`R1`, `R2`, …); a learning, a decision, a research pass, or a commit that comes from it names the id, so each can be found from the other. No dates ahead. An idea not chosen for the project yet is not here: it is on the project's card in idea-pad. Where things stand today is `CLAUDE.md` ▸ "Pick up here"; my notes and what changed for them are the findings log. What each item is and why is the project plan (`docs/PLAN.md`, its §2 and §13), which keeps its section numbers because 128 lines in the docs cite them; this file is the order and the status. Built 2026-12-05 from the repo's state of 2026-10-21, so an item may already be done: I check that when I am next in the project.

## Now

In work this stretch; few enough to finish.

- **R1 Shoe size strings and states** `mvp`: every string of every Shoe size state, from the published inventory (`docs/research/strings-1.md`), my rewrite and then the words applied by key. Done when: my rewrite is applied by key, the tests pin the words, and the practices that carry over are confirmed (the doc's §6).
- **R2 Tidy over the shoe stretch** `mvp`: one tidy over the sources pass's build, the kids' charts, the range fix, and the strings, the category's close before the next area. With it, a test of about thirty lines in `apps/web/test/` that holds the code names the design doc gives in backticks to the code, so a renamed recipe fails the gate until the doc follows (my yes, 2026-12-08; `docs/research/2026-12-08-r30-level-with-kit.md`, my call 7). Done when: the tidy pass is in the findings log, its calls are put to me, and that test is in the gate.

## Next

Ready to start, in order (`docs/research/demand-map-1.md` §5, the order after my yeses).

- **R3 What follows Shoe size**: my call between the demand map's queue (R4 onward) and the second batch of brands (R13). Done when: I have picked and the pick is in Now.
- **R4 The five defined-fact categories**: Data rate, Frequency (rpm inside it), Density, Flow, and Acceleration (the demand map's decision 1). Done when: each is in core with every unit cited and its golden rows, and live.
- **R5 Blood sugar**: glucose, then HbA1c, NGSP's equation held in one direction and the other derived. Done when: it is live with its units cited.
- **R6 The start and the menu at 23**: the flat 23 with the folded sections (my yes, the ninety-seventh pass). Done when: built and tried by me on my phone.
- **R7 The pair page template and the hubs** `mvp`: one static page per popular unit pair, opening the converter on its pair, its description reviewed by me, the breadcrumb a quiet line on pair pages and hubs (`docs/SEO.md` §5). For the MVP, about ten popular pairs (my call, 2027-01-01); the rest are R8. Done when: the template and the hubs are live on bigsmall.work and meet the SEO contract.
- **R8 The batch**: the batch in the demand map's order (§5), after the pair template. Done when: the batch the doc names is live.
- **R9 The second accuracy audit**: every factor checked blind against its standard again, once the demand map's categories land. Done when: its record is written and every disagreement is settled.
- **R10 Launch (M5)**: SEO pair pages, analytics, a PWA manifest and offline, the domain, Lighthouse gates passing; then, just before launch, the manual passes once (VoiceOver on my iPhone and NVDA from a checklist to write, the keyboard and zoom passes scripted, every string of every state read with me, the loading and failed lines first) and the full tidy. Done when: the Lighthouse gates pass, the manual passes are done, and v1 is on bigsmall.work.
- **R90 The roadmap takes the name `docs/PLAN.md`**: in the other repos the roadmap is `docs/PLAN.md`; here that name is the project plan, cited by section number in 128 lines. One commit, when I am next in the project: `git mv docs/PLAN.md docs/PROJECT.md`, `git mv docs/ROADMAP.md docs/PLAN.md`, every `PLAN.md §` pointer rewritten to `PROJECT.md §` (`git grep -n 'PLAN\.md'`; the research files' claim tables included, `scripts/bundle-size.mjs`'s comment too), the Profile's `plan:` line back to `docs/PLAN.md`, `pnpm format && pnpm check`. Done when: the gate is green and `git grep 'ROADMAP.md'` finds nothing.
- **R94 Shoe sizes researched again** `mvp` (my call, 2027-01-01): the shoe facts read again with the newer research method and wider sources, to see whether the logic is still sound. Done when: every scale and brand chart is confirmed, corrected, or marked as an estimate, in a research record of its own.
- **R95 Cooking researched again** `mvp` (my call, 2027-01-01): the same pass over Cooking's ingredients and measures. Done when: every figure is confirmed, corrected, or marked as an estimate, in a research record of its own.
- **R96 Values and units read together** `mvp` (my call, 2027-01-01): a row's value sits at the far left and its unit at the far right; try bringing them closer to the middle so they read as one. Done when: I have compared it with today's on my phone and on a desktop, and picked.
- **R97 Every other word reviewed** `mvp` (my call, 2027-01-01): the strings outside Shoe size (R1), read with me. Done when: my words are applied and the tests hold them.
- **R98 The About page tidied** `mvp` (my call, 2027-01-01). Done when: I have signed it off on my phone and on a desktop.
- **R99 The accessibility checks** `mvp` (my call, 2027-01-01): the keyboard, zoom, contrast and screen reader passes of R10, taken before the rest of the launch. Done when: each pass is run and what it found is fixed.

## Later

Wanted, not shaped yet.

- **R11 The complete converter (M3)**: the long line of categories, each stretch of it a Now item of its own. Done when: the common categories and the first specialty ones are in and specialty categories load on demand.
- **R12 Themes (M4)**: `midnight`, `sakura`, `neo-noir`, `hardhat`, and `theorem` designed and polished, fonts and decoration; two neutral defaults plus the aesthetic themes, the choice persisting. Done when: each is polished and I sign it off.
- **R13 The second batch of shoe brands**: brands past the first twenty, by the same waves, before which the charts moved into a fetched file. Done when: the batch is in the charts file, checked as the first was.
- **R14 Brand rows, the open asks**: a `women` word with a genderless scale (`eu 39 women`), hiding a brand's row (each brand a line in Edit and Hidden, a Brands switch in Units) and the same for Cooking's ingredients, and Converse's Standard table. Done when: each is built or set aside by me.
- **R15 Shoe widths and the rest of the brands' data**: ball widths per size, the Brazil, Mexico, and China columns, Mondopoint's width as its second number. Done when: a demand check has placed it and I have decided.
- **R16 Apparel sizing**: categories on EN 13402 inside bigsmall after the shoe brands ship, by the same waves, with pair pages on the search demand; a product of its own only on traction. Done when: a demand check has placed it in the queue.
- **R17 Many more categories and units**: the catalog's specialty groups (`docs/UNITS-CATALOG.md` §3), each category's data loaded on demand against its own budget, every unit cited. Done when: each group has become a Now item.
- **R18 Currency**: live rates from an API, still no database. Done when: built and live.
- **R19 Cooking's later pieces**: the metric cup and spoons, the way of filling the cup as a choice beside the ingredient, weights rounded to the gram, more ingredients as people ask (`docs/UX-SPEC.md` §14). Done when: each is built or dropped.
- **R20 Mixed fractions and parentheses**: a whole number followed by a fraction (`3 1/4`) while `3 cups` still finds its unit, parentheses after a number meaning times (`2(3)`), and more calculator keys. Done when: the box reads them as `docs/UX-SPEC.md` §14 says.
- **R21 Compounds, the rest**: arithmetic on compounds, the rounding-step toggle for fractional inches, and the calculator's `′ ″` keys. Done when: each is built or dropped.
- **R22 Keeping the math**: the expression written (`2 × 3/4 + 1`) kept on screen with its value beside it, a fraction shown as typed. Done when: I have chosen a setting, a key, or a tape, and it is built.
- **R23 Every category at once**: every category as a collapsible section under the box. Done when: its showing, its size on a phone, and its cost are worked out and I decide.
- **R24 Favorites** (Mike's idea): a starred unit or category in a favorites bar for a one-tap pick. Done when: what a tap does and how many fit on a phone are worked out and I decide.
- **R25 Pace, the rest**: a swimmer's pace per 100 m, a rower's per 500 m, and converting by time. Done when: each is built or dropped.
- **R26 Grouping categories**: a way to group categories past fifteen (common, mechanics, cooking, digital). Done when: a grouping is chosen and built.
- **R27 Sections within a category, and their filters**: how a topic's own sections (Pace, As a change) are grouped and switched beside the systems'. Done when: the shape is decided and built.
- **R28 Categories with a second value**: oven temperatures with gas marks and fan ovens, download time, price per unit, print size at a resolution. Done when: each is weighed by demand and built or dropped.
- **R29 Standard or specialty, re-weighed**: a finer split, a standard unit starting hidden, and how Units would show it. Done when: I decide; until then the tiers stand as the sixty-first pass set them.
- **R30 Multiples beside the values** (Dan's idea): ½×, 2×, 4×, 8× or recommended values beside a value, any one able to become the box's. Done when: a column, a row, or a setting is chosen and built.
- **R31 Choosing the sort**: by size, by system, alphabetically, or favorites first, remembered. Done when: where the choice lives is decided and it is built.
- **R32 Templates of settings**: named sets of settings to switch between. Done when: built or dropped.
- **R33 Analytics and monitoring, the rest**: real-user speed (Core Web Vitals), search performance, and optionally errors and uptime, each script counted against the budget. Done when: each is on or dropped.
- **R34 Agents that build**: the orchestrate shape on a bounded build task (a planner's brief, builders with the gate as their check, one merge). Done when: one such run is recorded.
- **R35 Show custom hidden units**: whether it stays once visitors know Custom. Done when: I decide.
- **R36 The reorder keys shown**: how to show Alt+↑ ↓, out of the shortcuts map for now. Done when: I decide and it is built.
- **R37 The wordmark lab retired**: its fit check rebuilt as a test of its own first, then the lab retired by the recipe. Done when: the lab is retired.
- **R38 A way to the gestures on a phone**: a tool at the toolbar's end on a touch screen opening the shortcuts map with a Touch section. Done when: I say whether I want it, and it is built or dropped.
- **R39 Keyword Planner**: after the pair pages, ads after launch. Done when: the demand check is run with it.
- **R40 One seam recipe**: the Move menu and `SegmentedControl` reconcile their selectors and share a `SEAM` recipe. Done when: one recipe draws both seams.
- **R41 The calculator on SidePanel**: the calculator builds on `SidePanel` once its own keys fit beside a panel's. Done when: it does.
- **R42 Core's public API**: the exports the web never imports kept as API or trimmed. Done when: each is decided.
- **R43 Search's tier escalation removed**: the escalation and `SearchResponse.escalated`, which nothing reads. Done when: both are gone.
- **R44 Gallery samples still missing**: the calculator showing "Too large", the matches with no match and with only hidden matches. Done when: the gallery shows them.
- **R45 Tests still missing**: the focus walk with every panel open, a row past 1e15 rounding Up and Down, Ctrl/⌘+C with text selected, blocked storage, the Other switch, the shortcuts map's rows, tapping the wordmark, settings kept out of the URL and the undo history. Done when: each has its test.
- **R46 One turning chevron**: one recipe with the rotation at the call site, 16 px its own size. Done when: every chevron uses it.
- **R47 The shoe and brand spec's sentences without a test**: each a line in the state tests or the brand test. Done when: each has its line, at the next brand pass that touches it.
- **R48 The labs' shared controls**: `Toggle`, `Choice`, the shared Settings panel, `literal()` into `src/pages/dev/_lab/controls.tsx`. Done when: both labs use them.
- **R49 The labs' shared class lists**: the ten class strings both labs write by hand, beside `HEADING`, `FIELD`, and `CHECK`. Done when: both labs read them from one place.
- **R50 The wordmark lab's saved settings**: loaded without a setState in an effect, as `SketchbookLab.tsx` does. Done when: the lint passes with no exception.
- **R51 One name for the shipped settings**: the two `SHIPPED` and the second `DEFAULTS` named apart. Done when: each name means one thing.
- **R52 The lab's reduced-motion preview**: Flip's particles stilled with the tiles. Done when: `burst.ts` reads the preview.
- **R53 The lab's saved-settings migration tested**: version 1 to 2 in `load()`. Done when: a test holds it.
- **R54 A budget for the About page**: measured once, then I set the budget. Done when: the gate enforces it.
- **R55 The matches' line and the table's foot on one spacing**: measured in every theme, one recipe for both. Done when: both read one recipe and a test measures them.
- **R57 The container tokens named once**: each width and the panel's width named in one place. Done when: a change to one cannot miss the other.
- **R58 One `units/constants.ts`**: the defining constants each cited once and read by every unit file. Done when: no constant is repeated.
- **R59 An `exactForm` on units**: a unit carries its exact form, so the formulas page and the unit cannot drift. Done when: `formulas.ts` reads it.
- **R60 The unit `note` field**: shipped with unit notes or dropped. Done when: decided and done.
- **R61 One-user recipes kept as families**: `CONVERTER_MAIN`, `CONVERTER_FOOT`, `FIELD_LABEL`, and `TEXT_AREA`, kept on purpose. Done when: the next full tidy confirms or folds them.
- **R63 Comment lines past 100 characters**: the 31 one-line docblocks rewrapped as each file is next edited. Done when: none is left.
- **R65 The gallery's weight in WebKit**: a lighter gallery, the table samples once with a theme switch or fewer rows. Done when: the gallery's smoke tests run within the default budgets.
- **R92 Named text styles** (kit:F4; kit:R30, 2026-12-08): type is three face tokens and Tailwind's size utilities, set in 55 class lists in 17 distinct sets of size, weight and face (nine of them the two type ladders' steps); no style has a name, and the kit's shape check says so at every start. Naming them is a change to every class list that sets type, checked by shots before and after, and which styles there are and what they are called is my call (`docs/research/2026-12-08-r30-level-with-kit.md`, my call 1). My answer, 2026-12-08: as recommended, its own piece after the strings pass (R1), in `recipes.ts`, the eight sets that are not a ladder's step each with a name I pick, nothing merged. Done when: every class list wears a named style, the guard refuses a bare size, and the built pages measure the same.
- **R93 The pressed state, an exploration** (kit:F80; kit:R30, 2026-12-08): a button fades to 80 % while held (`active:opacity-80`, `Button.tsx`), where the hover moved from an opacity to a color derived in the bridge on 2026-10-18 for its label's contrast. A change of look, so mine (the same record, my call 2). My answer, 2026-12-08: kept exactly as it is, the fade while held says something is happening; no code changed, and nothing is owed. To explore, when I choose: the first step is measuring the pressed contrast in every theme (each fill's label at 80 %, as the theme test reads a pair), and a derived tone is weighed only on what that reads. Done when: the press is measured in every theme and I have kept it on the reading, or it takes a derived tone in every theme, its pair in the theme test.

## Parked

Set aside, each with what would bring it back.

- **R56 CSS anchor positioning**: the category menu's popover, the stuck section names, and the side cell placed by hand from measurements. Trigger: every engine the site supports has `anchor()` and `position-anchor`.
- **R62 One `--side-top`**: one variable for the side cell's top and its card's room. Trigger: R56, which retires it either way, or the next edit of `TableLayout.tsx`.
- **R64 findings-friends-1's open questions**: two ask about the second box retired with ADR 0013. Trigger: the five-person test is next planned (R66).
- **R66 The five-person usability test**: friends' feedback rounds give the signal for now. Trigger: the product gains traction.
- **R67 A native wrapper (Capacitor)**: the PWA covers the app ambition. Trigger: the PWA proves insufficient.
- **R68 Viewing distance and ergonomics**: not now; whether it is a conversion at all. Trigger: a demand check by the demand map's method.
- **R69 Out of scope**: time zones and calendar math, decibels, number-base conversion, and "fun" units, each a different kind of tool. Trigger: people ask after launch.

## Done

Newest first, one line each.

- 2026-12-08 **R91 The design system against the kit's read**: every row of the kit's list closed, kept as a difference with its reason (`docs/PLAYBOOK.md`, "Where this project differs from the kit"), or mine to call (R92, R93); the design doc under its number and the inventory written from the code (`docs/research/2026-12-08-r30-level-with-kit.md`).
- 2026-10-21 **R70 Kids' shoe charts**: one per brand, composed from its age bands and split at the restart (ADR 0031).
- 2026-10-21 **R71 The shoe sources pass**: the brands' own rules, the labs' measurements, and the label-grid override (ADR 0030; `docs/research/shoe-sizes-3.md`).
- 2026-10-20 **R72 Brands' shoe charts**: a brand's chart as the second value, the charts fetched as JSON once Shoe size opens (ADR 0028, ADR 0029).
- 2026-10-20 **R73 Shoe sizes**: ISO/TS 19407's scales over Mondopoint, written to the half size (ADR 0027).
- 2026-10-19 **R74 Compound quantities**: `5'11`, `11 st 4`, `1h30` read as one, feet and inches typed any way people write them (ADR 0026).
- 2026-10-19 **R75 The demand map**: three waves and the seven decisions settled (`docs/research/demand-map-1.md`).
- 2026-10-19 **R76 Search Console and Bing**: both watch bigsmall.work, with the technical basics (`docs/DEPLOYMENT.md`, "Search"; `docs/SEO.md`).
- 2026-10-16 **R77 Cooking by ingredient** (ADR 0021).
- 2026-10-16 **R78 Pace in Speed**: min/km and min/mi in a Pace section of their own.
- 2026-10-16 **R79 Every formula on the About page**: generated from core's own unit data.
- 2026-10-15 **R80 Settings**: Units and Display as side panels, presets and Custom, the systems reordered by dragging, all remembered in this browser (ADR 0018).
- 2026-10-15 **R81 Analytics**: Umami Cloud (ADR 0019).
- 2026-10-15 **R82 The first accuracy audit**: every factor checked blind against its standard (`docs/research/accuracy-audit-1.md`).
- 2026-10-08 **R83 The smart input spike (M2)**: smart search across every category; code done 2026-10-06, closed with the five-person test set aside (R66).
- 2026-10-08 **R84 Every unit, no modes** (ADR 0016).
- 2026-10-07 **R85 Live on bigsmall.work**: `v0.1.0` for friends' feedback (ADR 0008).
- 2026-10-07 **R86 One box and its table**: the table is the unit list, everything reachable by tapping (ADR 0012, ADR 0013).
- 2026-10-06 **R87 The core engine (M1)**: eight categories, the parser, search, the formatter, golden and round-trip tests.
- 2026-10-06 **R88 The calculator, arithmetic in the box, shareable URLs, and Copy URL**.
- 2026-10-06 **R89 Setup (M0)**: tooling, the repo on GitHub, the workspace, CI, and the docs skeleton.

## Where each old item went (not part of the roadmap)

| old heading or item                                                                                                    | id                        |
| ---------------------------------------------------------------------------------------------------------------------- | ------------------------- |
| §2 v1 ▸ One box and its table                                                                                          | R86                       |
| §2 v1 ▸ Smart search                                                                                                   | R83                       |
| §2 v1 ▸ Manual selection                                                                                               | R86                       |
| §2 v1 ▸ Calculator                                                                                                     | R88                       |
| §2 v1 ▸ Every unit, no modes                                                                                           | R84                       |
| §2 v1 ▸ Themes                                                                                                         | R12                       |
| §2 v1 ▸ Shareable URLs                                                                                                 | R88                       |
| §2 v1 ▸ Pages for search                                                                                               | R7                        |
| §2 v1 ▸ Fast, accessible, responsive                                                                                   | R10                       |
| §2 Later ▸ PWA                                                                                                         | R10                       |
| §2 Later ▸ Currency                                                                                                    | R18                       |
| §2 Later ▸ Cooking's later pieces                                                                                      | R19                       |
| §2 Later ▸ Expression input, the rest of it                                                                            | R20                       |
| §2 Later ▸ Native wrapper (Capacitor)                                                                                  | R67                       |
| §2 Explorations ▸ Every category at once                                                                               | R23                       |
| §2 Explorations ▸ Favorites                                                                                            | R24                       |
| §2 Explorations ▸ Settings: what shows and how it looks (built)                                                        | R80                       |
| §2 Explorations ▸ Pace, and conversions by time                                                                        | R78 (built), R25 (open)   |
| §2 Explorations ▸ Fractional feet and inches                                                                           | R74 (built), R21 (open)   |
| §2 Explorations ▸ Writing fractions and parentheses                                                                    | R20                       |
| §2 Explorations ▸ Grouping categories                                                                                  | R26                       |
| §2 Explorations ▸ Sections within a category, and their filters                                                        | R27                       |
| §2 Explorations ▸ A planner and agents that build                                                                      | R34                       |
| §2 Explorations ▸ Categories with a second value                                                                       | R28 (Cooking built: R77)  |
| §2 Explorations ▸ Standard or specialty, re-weighed                                                                    | R29                       |
| §2 Explorations ▸ Keeping the math                                                                                     | R22                       |
| §2 Explorations ▸ Multiples beside the values                                                                          | R30                       |
| §2 Explorations ▸ A Custom preset in Units                                                                             | R80 (built), R35 (open)   |
| §2 Explorations ▸ Ordering the sections by dragging                                                                    | R80 (built), R36 (open)   |
| §2 Explorations ▸ Choosing the sort                                                                                    | R31                       |
| §2 Explorations ▸ Shoe widths and the rest of the brands' data                                                         | R15                       |
| §2 Explorations ▸ Apparel sizing                                                                                       | R16                       |
| §2 Explorations ▸ Viewing distance and ergonomics                                                                      | R68                       |
| §2 Explorations ▸ Saved settings and templates                                                                         | R80 (built), R32 (open)   |
| §2 Explorations ▸ Many more categories and units                                                                       | R17                       |
| §2 Explorations ▸ Search visibility (SEO)                                                                              | R7, R76                   |
| §2 Explorations ▸ Analytics and monitoring                                                                             | R81 (built), R33 (open)   |
| §2 Explorations ▸ The formulas on the About page                                                                       | R79                       |
| §2 Hygiene ▸ One seam recipe                                                                                           | R40                       |
| §2 Hygiene ▸ The calculator on SidePanel                                                                               | R41                       |
| §2 Hygiene ▸ Core's public API                                                                                         | R42                       |
| §2 Hygiene ▸ Search's tier escalation                                                                                  | R43                       |
| §2 Hygiene ▸ Gallery samples still missing                                                                             | R44                       |
| §2 Hygiene ▸ Tests still missing                                                                                       | R45                       |
| §2 Hygiene ▸ One turning chevron                                                                                       | R46                       |
| §2 Hygiene ▸ The shoe and brand spec's smaller sentences without a test                                                | R47                       |
| §2 Hygiene ▸ The labs' shared controls                                                                                 | R48                       |
| §2 Hygiene ▸ The labs' shared class lists                                                                              | R49                       |
| §2 Hygiene ▸ The wordmark lab's saved settings                                                                         | R50                       |
| §2 Hygiene ▸ One name for the shipped settings                                                                         | R51                       |
| §2 Hygiene ▸ The lab's preview of reduced motion                                                                       | R52                       |
| §2 Hygiene ▸ The lab's saved-settings migration                                                                        | R53                       |
| §2 Hygiene ▸ A budget for the About page                                                                               | R54                       |
| §2 Hygiene ▸ The matches' line and the table's foot                                                                    | R55                       |
| §2 Hygiene ▸ CSS anchor positioning                                                                                    | R56                       |
| §2 Hygiene ▸ The container tokens read twice                                                                           | R57                       |
| §2 Hygiene ▸ One units/constants.ts                                                                                    | R58                       |
| §2 Hygiene ▸ An exactForm on units                                                                                     | R59                       |
| §2 Hygiene ▸ The unit note field                                                                                       | R60                       |
| §2 Hygiene ▸ One-user recipes kept as families                                                                         | R61                       |
| §2 Hygiene ▸ One --side-top                                                                                            | R62                       |
| §2 Hygiene ▸ Comment lines past 100 characters                                                                         | R63                       |
| §2 Hygiene ▸ findings-friends-1's open questions                                                                       | R64                       |
| §2 Hygiene ▸ The gallery's weight in WebKit                                                                            | R65                       |
| §2 Out of scope                                                                                                        | R69 (clothing sizes: R16) |
| §13 M0 Setup                                                                                                           | R89                       |
| §13 M1 Core engine                                                                                                     | R87                       |
| §13 M2 Smart input spike                                                                                               | R83, R66                  |
| §13 M3 Complete converter                                                                                              | R11                       |
| §13 M4 Themes                                                                                                          | R12                       |
| §13 M5 Launch                                                                                                          | R10                       |
| CLAUDE.md Pick up here ▸ 1, the strings pass and the tidy after it                                                     | R1, R2                    |
| CLAUDE.md Pick up here ▸ 1, then the demand map's queue (§5 order)                                                     | R3 to R10                 |
| CLAUDE.md Pick up here ▸ 2, open items that are work (brand rows, the wordmark lab, the gestures map, Keyword Planner) | R14, R37, R38, R39        |
| CLAUDE.md Pick up here ▸ 3, toward v1                                                                                  | R7, R9, R10               |
| CLAUDE.md Pick up here ▸ 5, the five-person test                                                                       | R66                       |
