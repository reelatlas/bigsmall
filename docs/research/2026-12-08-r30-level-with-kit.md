# bigsmall level with the kit (claude-kit R30), 2026-12-08

One pass on sean-m1 while I slept, on `main`, by an agent of the kit's session. Docs, the design system's shape, and three comments in code: no behavior, no look, no public-facing text. Every push deployed bigsmall.work, and the built site is byte for byte the same after each (52 files of `apps/web/dist`, sha256 before the first commit and after the last that touched a source file).

- **Depth:** standard (a 179,022-byte doc to cut and prove; the repo already had the kit's shape).
- **Lineup:** one agent did all of it and started no others, as its brief said. So nothing here was read by a blind checker: see "What stands behind it".
- **The brief:** `~/Projects/claude-kit/docs/runs/2026-12-08-r30/brief.md`.
- **Beside this record,** in `docs/research/2026-12-08-r30/`: the split's script (`design-doc-split.py`).

## What was done

| Piece                                                                                                                                                                                                                                               | Commit               |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------- |
| Sync: in sync with `origin/main`, tree clean, nothing to pull                                                                                                                                                                                       | none                 |
| The lessons check-in: no entry was new since the audit of 2026-12-05; 21 older entries gained the id of the kit rule drawn from them (K145 three, F114 three, F112 six, F113 four, F79 three, F67 two)                                              | `97c7e35`            |
| The design doc under its number: `docs/DESIGN-SYSTEM.md` from 179,022 bytes to 23,436 (its rule: 24,000). It keeps every section's name and every bold lead another file cites; the text as it stood is in eleven parts under `docs/DESIGN-SYSTEM/` | `83c11c4`            |
| The inventory, written from the code by the kit's script: `docs/DESIGN-INVENTORY.md`, 62 parts and the tokens by role. The Profile gained `parts:` and `homes.design-inventory`, and `tokens:` names the six theme files                            | `83c11c4`            |
| Citations re-pointed (twelve lines, each one that named content the short doc no longer holds), and seven pointers at the non-negotiables by their old numbers now say BS3, BS7, BS8                                                                | `83c11c4`            |
| The kit's list of 2026-12-07 (roadmap R91) read row by row and closed; `docs/PLAYBOOK.md` ▸ "Where this project differs from the kit"; R92 and R93 on the roadmap; four lessons logged; the state home and the findings log                         | `4bf606e`            |
| This record                                                                                                                                                                                                                                         | this record's commit |
| The log's `Tidied:` mark, an area's (`docs`). The `Audited:` mark was not moved: no blind checker read tonight's four entries, so they stay "since the audit" for the next one                                                                      | the commit after it  |

**The split, proven.** `python3 -I docs/research/2026-12-08-r30/design-doc-split.py prove` reads the old doc from git at `97c7e35` and holds three things: the parts' line ranges cover lines 2 to 400 once each; each part's body is byte for byte those lines; line 1, the title, is the new doc's line 1. It prints `held word for word: 400 of 400 lines (399 in 11 parts, 1 in docs/DESIGN-SYSTEM.md)` and `ok`.

**What the short doc is.** The old doc's lines were paragraphs (400 lines for 179,022 bytes, the longest about 3,600 characters), so no line could be kept as it was: the short doc was written fresh, a rule a bullet, under the old headings and bold leads. It is the session's condensation of my rules, and I have not read it: call 9.

**The design system's step** (kit frontend F107). The system is at the third step: tokens named by role and a guard on raw values (the first), named parts, an inventory and the doc (the second), six themes with the theme test and the gallery (the third). The one foundation it lacks is named text styles (call 1).

## My calls

1. **Named text styles** (kit frontend F4; roadmap R92). No text style has a name: type is three face tokens and Tailwind's size utilities, set in 55 class lists in 17 distinct sets of size, weight and face. Where: `docs/DESIGN-INVENTORY.md` ("No named text styles"); the sets are below. Keeping it: the kit's shape check says so at every session's start and fails nothing. Changing it: every class list that sets type wears a named style and the guard refuses a bare size; the pixels stay the same only if each name is exactly today's utilities, so merging two sets is a change of value and a second call. **Recommended:** name them as its own piece after the strings pass (R1), in `recipes.ts`, the eight sets below that are not a ladder's step each getting a name I pick; nothing merged.

   | Today, as written                       | Class lists | Where (first files)                             |
   | --------------------------------------- | ----------- | ----------------------------------------------- |
   | `text-sm`                               | 23          | Calculator, ConversionTable, Converter          |
   | `text-xs`                               | 6           | CategoryMenu, Formulas, SettingsPanels          |
   | `text-base`                             | 6           | recipes (the text fields), wordmark             |
   | `text-sm font-medium`                   | 4           | recipes (`PANEL_TITLE` and its kin), SystemRows |
   | `text-sm font-numeric`                  | 3           | ConversionTable                                 |
   | `text-xs font-medium`                   | 2           | Formulas (the tags), recipes                    |
   | `text-lg font-numeric`                  | 1           | Calculator (the keys)                           |
   | `text-xs font-numeric`                  | 1           | Keycap                                          |
   | `text-xl font-semibold font-display`    | 1           | recipes (`SECTION_HEADING`)                     |
   | The two type ladders' steps, eight sets | 8           | recipes (`NUMBER_SIZES`, `WORDMARK_SIZES`)      |

   Answered 2026-12-08: go with the recommendation. Nothing is built: it waits for the strings pass (R1), then is its own piece (R92), in `recipes.ts`, the eight sets that are not a ladder's step each with a name I pick, nothing merged. R92's line on the roadmap says so.

2. **The pressed state** (kit frontend F80; roadmap R93). Before: every `Button` fades to 80 % while held (`active:opacity-80`, `apps/web/src/components/Button.tsx:39`). After, if I change it: the press takes a color derived in the bridge, as the hover has since 2026-10-18 (`accent-hover`, `accent-soft-hover`), its contrast pair in the theme test. Keeping it: the label fades with its fill for as long as a button is held; the hover at 90 % once measured 4.19:1 in one theme, and the press at 80 % was not measured tonight. **Recommended:** change it, as a `style:` trial in a commit of its own, after the press is measured in every theme; the cost is a pressed tone for each fill in `DERIVED_COLORS`.

   Answered 2026-12-08, in my words: "i dont udnerstand this? what is bad about keeping it? the 80% press while held helps indicate somehting is happening? if anythign can put this on a roadmap to explore". Read as: the press stays exactly as it is, and no code changed. R93 stays on the roadmap as an exploration, not a change owed, and its line says its first step is measuring the pressed contrast in every theme. The kit's session explains the call to me.

3. **BS2's headline is a label** (`CLAUDE.md:25`; milestone 5b's call 10). Before: `**BS2. Core/UI boundary.**` After, proposed: `**BS2. The core does the math and knows nothing of the page; the UI does no math and imports only from @bigsmall/core.**` The body under it stays as it is. Keeping it: where a rule is handed to a session by its headline alone, this one says no rule. **Recommended:** the proposed sentence, or mine.

   Answered 2026-12-08: go with the recommendation, the proposed sentence. Done in `c48d57f`; the body under it is as it was.

4. **BS11's headline is a label** (`CLAUDE.md:34`). Before: `**BS11. Modern where compatible.**` After, proposed: `**BS11. A tool takes its newest major whose peers are satisfied, and every pin or override is written down with its reason.**` The same reason. **Recommended:** the proposed sentence, or mine.

   Answered 2026-12-08: go with the recommendation, the proposed sentence. Done in `c48d57f`; the body under it is as it was.

5. **The browser suite did not run.** Where: `pnpm build && pnpm e2e:preview` on sean-m1. What refused: `Executable doesn't exist at ~/Library/Caches/ms-playwright/chromium_headless_shell-1243`; this Mac holds Chromium build 1228 and no WebKit, and all 376 tests of the two Chromium projects failed at launch. What getting in takes: `pnpm --filter @bigsmall/web exec playwright install chromium webkit`, a download, which was not made without me. In its place: the built site's 52 files are the same before and after. **Recommended:** install at my next session here and run the suite once; nothing tonight could have changed its answer.

   Answered 2026-12-08: go with the recommendation. Installed with the command above: 354.5 MiB downloaded (Chrome for Testing 153, build 1243, 182.1; its headless shell, 94.3; WebKit 26.6, build 2359, 78.1), 861 MiB on disk in `~/Library/Caches/ms-playwright`; build 1228 stays beside it, 536 MiB, untouched. The suite then stopped where it had the night before, and the browsers were only half of why: Astro 7 sends `astro preview` to the background in an AI agent's shell, and Playwright reads its server as exited early (the lesson of 2026-12-08 in `docs/LEARNINGS.md`). With `--ignore-lock` in both Playwright configs (`3771195`) it ran once: 430 tests, 360 passed, 5 failed, 65 skipped, 8.7 minutes. Every failure is on desktop Chromium (182 passed there); the phone on Chromium (143), the phone on WebKit (32) and desktop WebKit (3) are clean. The five alone, right after: 2 passed (the Hidden list's Done, the gallery's axe pass) and 3 timed out at 30 s again (the sketchbook's reach, the chip's name, the long number), with this Mac's load average at 237 and three other sessions working. Nothing was changed for them. Their output as printed: `docs/research/2026-12-08-r30/browser-suite.txt`.

   On a quiet machine, the same afternoon (14:54, load average 6.45 by `uptime`, against 237): the three alone on desktop Chromium all passed, in 3.4 s, 3.8 s and 5.6 s against a limit of 30 (`e2e/table.spec.ts:1909`, `e2e/table.spec.ts:934`, `e2e/sketchbook.spec.ts:654`; 3 passed, 7.4 s). The timeouts were the machine's load; no test was changed, and with the two that passed alone earlier, each of the five has passed once.

6. **`CLAUDE.md` stands at 97 %** (11,685 of 12,000 bytes; tonight's lines cost 628: the Profile's three, and the pointer at where this project differs from the kit). Before: BS5 holds about 1,500 bytes of exceptions in the rule itself (`CLAUDE.md:28`). After, proposed: BS5 keeps its first two sentences and ends "Exceptions: `docs/ARCHITECTURE.md` ▸ 'Conventions'", where the exceptions move word for word. It rewrites a rule, so it is mine (milestone 5b's call 9). **Recommended:** yes, at my next edit of that file; until then one more Profile line fits and little else.

   Answered 2026-12-08: go with the recommendation, and now, not at my next edit of the file. Done in `9953756`: the exceptions are in `docs/ARCHITECTURE.md` ▸ "Conventions", word for word, and BS5 keeps its first two sentences and the pointer. Proven by `python3 -I docs/research/2026-12-08-r30/bs5-move.py`: the moved text is in its new home once, byte for byte, and gone from the rule; each file is otherwise its old self. One figure above was wrong: the exceptions measured 435 bytes, one line, not about 1,500 (the rule's whole line was 903). So `CLAUDE.md` stands at 11,488 of 12,000 bytes, 96 %: the move gave back 382, and the two longer headlines of calls 3 and 4 cost 185.

7. **Worth adding? A test that holds the design doc's code names to the code.** Tonight a script read the 206 names the short doc gives in backticks against the source: 199 were found, and seven are a pattern or a thing the doc says is never written (`MENU_*`, `aria-*`, `not-allowed`, `var(--token)`, `<Name>.astro`, a commit, a file at the root). Keeping it by hand: the tidy checklist's line asks for it at each tidy. **Recommended:** yes, about thirty lines in `apps/web/test/`, at the tidy over the shoe stretch (R2); a renamed recipe then fails the gate until the doc follows.

   Answered 2026-12-08: go with the recommendation. Nothing is built now: the test is written at the tidy over the shoe stretch, and R2's line on the roadmap carries it.

8. **My card in idea-pad names the old state home.** Where: `~/Projects/idea-pad/ideas/bigsmall.md`, its front matter. Before: `state: CLAUDE.md`. After: `state: docs/STATE.md` (where the state moved on 2026-12-07). Its `repo`, `stage` (live) and `url` are true. It is another repo's file, so it was not touched. **Recommended:** the one line, at idea-pad's next session.

   Answered 2026-12-08: go with the recommendation. Handed over to idea-pad's session by the kit's session, since the card is that repo's file; nothing of it is in this repo's tree, and the card was not read back from here.

9. **The short doc's wording is the session's.** Where: `docs/DESIGN-SYSTEM.md`, 235 lines. Each bullet condenses a paragraph of mine, and no second reader checked one against the other. Most condensed, so first to read: "Responsive layout" (15,772 bytes to 2,322), "Lists" (11,483 to 1,568), "Motion" (7,115 to 1,511), "Fluid shells" (6,555 to 948). **Recommended:** I read it once with `docs/DESIGN-SYSTEM/` beside it; a bullet that says a rule wrong is fixed there, the long form being what I wrote.

   Answered 2026-12-08: go with the recommendation. Nothing to build: it is my read, `docs/DESIGN-SYSTEM.md` with `docs/DESIGN-SYSTEM/` beside it, the four sections above first.

## The kit's list (roadmap R91), row by row

`~/Projects/claude-kit/docs/runs/2026-12-07-milestone-6/sweep/bigsmall/gaps.md`, read against the files as they stand.

| Row                                                            | Standing                                                                                                                         |
| -------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| F1, prototype labs on dev pages                                | Kept, a difference on purpose (`docs/PLAYBOOK.md`); my rule S51 says the same, and each lab has a retirement condition           |
| F4, no named text styles                                       | Mine: call 1, R92                                                                                                                |
| F5, the gallery written by hand from the real components       | Kept, a difference on purpose (`docs/PLAYBOOK.md`): it is where every theme is checked by eye and by axe                         |
| F16, the sketches' own colors                                  | Kept: artwork, said in the doc ("The sketchbook")                                                                                |
| F16, the Flip button's particles                               | Kept: artwork, said in the doc ("Motion")                                                                                        |
| F18, the mark's mint                                           | Follows the rule already: the value carries its comment (`apps/web/scripts/brand-assets.mjs:21`), why and that no theme holds it |
| F30, "the one named spacing token" where there were two        | Closed in `83c11c4`: the short doc names both, the frame and the section step                                                    |
| F30, the guard's header and the bridge's comment said "rule 3" | Closed in `83c11c4`: BS3, and `recipes.ts` with them                                                                             |
| F31, the inventory had no level and no status                  | Closed in `83c11c4`: the script reads a level for each part; a status is a roadmap item, never a column (F31)                    |
| F31, the parts under `features/` had no row                    | Closed in `83c11c4`: every part in the ten files is a row                                                                        |
| F80, the pressed state as an opacity                           | Mine: call 2, R93                                                                                                                |
| No level words                                                 | Closed in `83c11c4`: the inventory states each part's level; no doc does (F106)                                                  |
| `Tabs`, `CategoryTiles`, `SiteFooter` not settled by the file  | The script reads each as an atom, built from no other part                                                                       |
| Two batches in no index                                        | Closed before this pass (`9efd744`): both are rows of `docs/research/EXPERIMENTS.md`                                             |
| The five things it does that the practice does not say         | Nothing owed; the kit's to weigh                                                                                                 |

## Left as written, each with what would bring it back

- **The tidy over the shoe stretch (R2)** was not run. Tonight's tidy walked the docs and the design system's shape, and scanned all 193 source files for an export nothing uses (none; two are the theme test's contract, one is Astro's route). The product's code since the last tidy (the kids' charts, the range fix) waits for R1, as the roadmap has it and as the `tidy` skill says of a wording pass. Trigger: R1 closes.
- **R90, the roadmap taking the name `docs/PLAN.md`:** 128 lines of pointers, "when I am next in the project" by its own words. Trigger: my next session here.
- **Older Promoted lines and the findings log** cite sections of the design doc as they stood. Not edited: every name they use is still a heading or a bold lead of the doc, and a note at the head of `docs/LEARNINGS.md` says where the text as it stood is. Trigger: none.
- **Research docs that say "`CLAUDE.md`'s recipes"** (`docs/research/feedback-1.md`, `organization-lab.md`): history, left. The living index (`docs/research/labs/README.md`) names the playbook now.
- **`apps/web/test-results/`** (1.5 MB, ignored by git), left by the suite's failed run. Not deleted: git does not hold it. The next run of the suite writes over it.
- **The figures the site states** were not re-sourced, and none met on the way looked wrong.
- **The three near their numbers:** `docs/DESIGN-SYSTEM.md` at 98 % (when it next grows, the dev pages' roster or the list of token names moves first), `CLAUDE.md` at 97 % (call 6), `docs/STATE.md` at 94 % (tonight's paragraph goes once I have read this).

## Lessons, `kit: pending`

Four, each an entry of 2026-12-08 in `docs/LEARNINGS.md` with its home here.

1. **A doc cut to its size keeps every name a citation uses, collected by a script, so a citation by name needs no edit.** The case: 284 citations in 70 files, 51 distinct names, none lost; twelve lines re-pointed, each a citation of content. Proposed home: kit docs D8 (refines: the forwarding stub is the kept name, checked by a script).
2. **A table kept current is not history: it stays out of a part moved word for word.** The case: the dev pages' roster, which a recipe edits and the split's proof would then have failed. Proposed home: kit frontend F108 (refines: what a log may hold).
3. **A size rule counts a table's padding.** The case: three sections with a small table each, 5,759 bytes once the formatter had padded them; as lists, 2,500. Proposed home: kit pitfalls ▸ prettier (new), near kit docs D39.
4. **A file a script writes and a part moved word for word fail a format check, and both are named in its ignore file in the same commit.** The case: `docs/DESIGN-INVENTORY.md` as written is not in Prettier's style. Proposed home: the `lessons` skill §1 step 5 and kit frontend F31 (refines).

## The kit's rules this pass leaned on

- **Applied by the session:** S2, S6, S7, S24, S26, S57, S62, S64, S67; D6, D8, D12, D14, D17a, D39, D40, D46, D48, D50; F30, F31, F32, F106, F107, F108; T49, T52, T53, T58, T59, T65, T71, T83, T84; W7.
- **Read, and left for me:** F4 (call 1), F80 (call 2).
- **Now named by this repo's lessons** (the check-in's pointers): K145, F112, F113, F114, F79, F67, beside F60.
- **Followed by the code and the docs, as the kit's sweep read them:** F14, F15, F16, F17, F18, F19, F20, F23, F24, F25, F26, F27, F29, F33, F34, F35, F36, F37, F38, F40, F41, F42, F45, F46, F49, F57, F64, F65, F70, F76, F81. Not F80 (call 2), not F5 and F1 (differences on purpose).

## Where the kit fell short

- **`inventory.py` reads no text style in a repo that sets type by utility classes.** Its line: `No named text styles: no rule sets a font size.` What is true: 55 class lists set a size, in `.ts`, `.tsx` and `.astro` files it does not read for type. And the shape check's F4 line can be cleared only by a stylesheet class or a font shorthand in a token, which a Tailwind repo would not write: F4 has no form for one (a named recipe would be it).
- **`inventory.py` could not read the file `tokens:` names first as the contract.** Its line: `Named by tokens: and not read: apps/web/src/lib/themes.ts`. That file holds the token contract as a list of names and the contrast pairs, the values being the themes' CSS.
- **Three roles misread from names.** `--shape-sm`, `--shape-md`, `--shape-lg` are radii and read as `size` ("shape" is not one of its words); `--page-frame` is the page's spacing and reads as `other`; `--side-track` is a grid track and reads as `size`.
- **Each export of the icon file is a part:** 18 of the 62 rows are `apps/web/src/components/icons.tsx`. The table kept by hand had one row for it.
- **`tokens:` takes paths, not globs:** six theme files cost 250 bytes of a `CLAUDE.md` held to 12,000.
- **The inventory as written fails Prettier,** and nothing says to name it in a repo's format-ignore file (lesson 4).
- **F108 and the brief speak of history.** Most of this doc was not history but the long form of rules still in force, with living tables inside (the roster). "History moves word for word to a log" gave no word for either (lesson 2). The brief's "the new doc is made from the old file's own lines" cannot be done where a line is a paragraph; the script it points to moves every line and writes the doc fresh, which is what was done.
- **`upkeep.py` reads tonight as the tidy.** After the first commit with `(tidy)` in its subject it printed `tidy: 0 finished pieces and 0 working days since the tidy of 2026-12-08`, as wave 1 found. The mark written tonight is an area's, which resets nothing by the skill's words, yet with no other mark the tool falls back to the subject. So the shoe stretch's code reads as tidied and is not: R2 holds it.
- **The `tidy` skill has no word for a tidy asked of a repo whose roadmap holds its own tidy behind a wording pass.** The session took the area that pass does not touch.
- **The `lessons` skill's step 1a and the brief's note disagree with the card.** The note says the cards have no `state` path; this one has, and it is stale (call 8).
- **Two rows of the sweep read as gaps and are the rule followed:** F18 (the mint has the comment the rule asks for) and F1 (the nearest rule is S51, which the repo follows).
- **A machine's Playwright browsers behind the repo's are found only by running the suite** (call 5); nothing at a session's start says so.
- **konomi's split script, lifted:** the base commit, the doc's path, the folder, the table of parts and the header's words were changed; `write` and `prove` not at all.

## What stands behind it

- **Checked, by number.** The split: 400 of 400 lines, 179,022 bytes, by the script's proof. The short doc: 23,436 bytes by `project-shape.py --sizes`. The 51 names other files cite in the doc: all 51 found in it by a script. Its 206 backticked names: 199 found in the source (call 7). The built site: 52 files, sha256 the same before `83c11c4` and after `4bf606e`. The inventory: `inventory.py --check` exits 0. The five line citations in the experiments index: each new line read and found to be the cited one. The gate (`pnpm check`): green before every commit. Its last lines at this record's commit, the kit's shape step: `ok   the repo has the kit's shape: profile, learnings, roadmap`, then two `DUE` lines that fail nothing, the named text styles (call 1) and the four lessons that wait for the kit.
- **Not read back.** What Vercel served after each push (no fetch of bigsmall.work was made). The short doc against its long form by anyone but its writer (call 9). The 120 lines of the learnings log that cite the design doc, one by one: they resolve by name, and none was read against the short doc's bullet. Tonight's four lessons by a blind checker.
- **Not run.** The browser suite (call 5).
- **One thing the session did that I should know.** The suite's first run left an `astro preview` listening on port 4322 (it started inside that run, 05:24:14, on a port read free a minute before, and Playwright said its server "exited early"); the second run used it, and the session then stopped it by its port's listener. It was seen once and not reproduced: whether `pnpm e2e:preview` leaves its server behind on this Mac is open until the suite runs here again.
- **Only my eye.** The wording of the short doc's rules; BS2 and BS11; the names of the text styles; whether a press should look different.

## My answers, carried out (2026-12-08)

A session in this repo, the afternoon of the same day, from my answers as pasted (`~/Projects/claude-kit/docs/runs/2026-12-08-r30/answers.md`). Each answer is the "Answered" line under its call above.

| Call                                | Standing                                                                          | Commit                  |
| ----------------------------------- | --------------------------------------------------------------------------------- | ----------------------- |
| 1, named text styles                | Waiting for the strings pass (R1); R92                                            | this section's commit   |
| 2, the pressed state                | Kept as it is, no code changed; R93 an exploration, measuring first               | this section's commit   |
| 3, BS2's headline                   | Done                                                                              | `c48d57f`               |
| 4, BS11's headline                  | Done                                                                              | `c48d57f`               |
| 5, the browser suite                | Done: installed and run once, 360 of 430 passed, 5 failed, 65 skipped             | `3771195`, and this one |
| 6, BS5's exceptions                 | Done, proven word for word                                                        | `9953756`               |
| 7, a test of the design doc's names | Waiting for the tidy over the shoe stretch; R2 carries it                         | this section's commit   |
| 8, my card in idea-pad              | Handed to idea-pad's session; the card read `state: docs/STATE.md` that afternoon | none here               |
| 9, the short doc's wording          | Mine to read; nothing to build                                                    | none                    |

**New for me from it.**

1. **Three browser tests time out on desktop Chromium on this Mac** (`e2e/sketchbook.spec.ts:654`, `e2e/table.spec.ts:934`, `e2e/table.spec.ts:1909`), twice, each at its 30 s limit, each a loop over every theme. The machine was under a load average of 237 both times, and the same tests on the phone's Chromium passed. Not shown: whether they pass on a quiet machine. **Recommended:** run the three alone once nothing else is working (`pnpm build`, then `pnpm --filter @bigsmall/web exec playwright test --config playwright.preview.config.ts --last-failed`), before any test is touched; a limit is raised only if they time out there too. Closed the same afternoon: all three passed alone at a load average of 6.45, each under 6 s (the line under call 5); no test was changed.
2. **The older Chromium, build 1228, is still in Playwright's cache** (`~/Library/Caches/ms-playwright/chromium-1228` and `chromium_headless_shell-1228`, 536 MiB). This repo no longer asks for it; another repo's Playwright may. **Recommended:** leave it.
3. **One figure of call 6 was wrong, and the room it buys is small.** `CLAUDE.md` went from 97 % to 96 % (11,685 to 11,488 bytes): the move gave back 382, the two headlines cost 185. **Recommended:** nothing now; the next thing to leave that file, when it is needed, is the Profile's six theme paths (250 bytes; "Where the kit fell short" above).

**What stands behind it.** Checked, by number: the move of BS5's exceptions (the script's five lines, all `ok`); the gate, green before each of the four commits; the suite's counts, read from Playwright's summary and counted by project from its lines; each Playwright config run before the flag (stopped, a server left on its port) and after (ran, the port read free). Not read back: what Vercel served after the push; idea-pad's card beyond its one line. Not run: the dev-server suite whole (`pnpm e2e`), one smoke test of it only. Only my eye: the short design doc (call 9).
