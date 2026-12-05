# Research: how a fact is sourced, decided, and checked

The method behind every number and every word of fact in bigsmall: a factor, an ingredient's cup, a unit's name, a size table; and, since 2026-10-19, behind every practice we adopt, a way of doing something, researched in layers (§8). `CLAUDE.md`'s first rule says every number is checked on our own; this is how, by the kind of fact, so the same steps decide the next category and re-open a figure a visitor questions. The `research` skill (`.claude/skills/research/`) runs these steps; ADR 0022 records the decision; `docs/research/cooking-2.md` is the worked example.

## 1. Three kinds of fact

Decide the kind first; it decides everything after.

| Kind             | What it is                                                                                    | Examples                                                                             | How it is decided                                                                                                                                                                                                                                                                                                                                                                                            |
| ---------------- | --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Defined**      | A standard, a law, or a specification defines it                                              | the inch, the pound, the US cup, the calorie, the knot, a paper size                 | One source, the one that defines it: recomputed from it and cited to it, exact where the definition is exact (ADR 0020; `docs/UNITS-CATALOG.md` §2). A second source is a cross-check, never a vote: two sources are never averaged. Where standards differ, the one that governs the use (NIST Handbook 44 and SP 811 for US customary, the SI Brochure for SI, the 1959 agreement for the yard and pound). |
| **Measured**     | No standard defines it; it is a property of a material or a practice, known only by measuring | a cup of flour in grams, a liquid's density, a cooking yield, a pace's typical range | The rule in §2: a screen for which measurements count, their median, the field's strongest source as the anchor; a figure that follows from physics computed from it.                                                                                                                                                                                                                                        |
| **Conventional** | A body or a trade agrees a table, which can differ by body, brand, or region                  | shoe, ring, and clothing sizes, wire and screw gauges, oven marks                    | The body's own table, cited to it. Where bodies differ, each is listed under its name and none is averaged; the visitor's region picks the default and the others stay reachable. A table with no body behind it (a brand's chart) is named as the brand's. Shoe sizes are the worked example (docs/research/shoe-sizes-1.md, ADR 0027).                                                                     |

A fact can be of two kinds at once: the cup is defined (236.5882365 mL, from the inch), what fills it is measured. Split it, and decide each part by its kind.

## 2. Measured facts: the rule

1. **The quantity, exactly.** What is measured and under what condition, as the people who use the figure mean it: a cup filled the way a US recipe means it (spooned, packed, by the stick, poured), a density at the temperature of use, a yield for a stated cut and method. Another condition's figure is recorded and named where it matters, never mixed in.
2. **Which figures count: the screen.** A figure counts when its source measured it, by that condition, of that food or material, and we read it on the source's own page. Recorded but set aside, each with its reason: another method or condition; a label (grams rounded on a serving of a few grams, some fixed by the FDA's reference amounts); a compilation or a repeat (a database row with its method unstated, a table that averages other tables, a guide that copies a database); a figure for another food or form; one not shown to be measured; one quoted secondhand; one we could not read.
3. **Each source once.** Its chart where it has one, else the middle of its figures. A prolific source is still one kitchen.
4. **The figure is their median**, rounded to the precision the data have (the gram for a cup), a half to the even digit (ISO 80000-1); a source's range counts at its middle. The median gives each independent measurement one vote and shrugs off an outlier; a mean would follow the outlier, and numeric weights would be our judgment dressed as arithmetic (§2.9).
5. **Thin data.** With fewer than three counted, the anchor (§2.7) decides where it measured the quantity; otherwise the median of what there is, and the figure is marked thin in the research doc, first in line to re-measure (§5).
6. **Physics first.** Where the quantity follows from a measured physical property (a liquid's weight from its density), it is computed from that property's reference, at the condition of use, and hand measurements are recorded as a check, never counted: they run short in known ways (a cup filled by hand to the line weighs 1 to 7% less than its density says).
7. **The anchor.** The strongest source in the field, the one that states its method, how many it measured, and how much they varied (for cups, USDA's measured-cup study of 1969). It does two jobs: it decides thin data, and it validates the median: a figure must lie within two of the anchor's own standard deviations of the anchor's figure, or the disagreement is named and explained (a product that changed, a convention the trade counts by). A test holds every figure to this, so a new source cannot pull a figure past the anchor unnoticed.
8. **The spread** is the lowest and highest figure counted, shown wherever the figure is.
9. **Why not weights.** Weighting sources numerically (a lab study 3, a kitchen 1) needs each source's uncertainty, which only the anchor reports; the rest would be our guess, and a formula over guesses claims a precision the data do not have. Quality enters twice instead: through the screen, which decides what is in, and through the anchor, which decides thin data and questions the result. Where that is not enough, the answer is a measurement of our own (§5), not a heavier weight.

**Tiers**, for the screen and the anchor: A, lab studies with method, count, and variance; B, practitioners who measure and state their method (test kitchens, authors who weigh); C, makers' own measures of their own products. All three count once each; only A anchors.

## 3. What a source is

- **Read on its page**: the exact words, the URL, the date read, kept with the figure (a CSV of findings per reviewer). A scanned report is read from its page images where text extraction is unsure; a data file from the file, traced to its samples.
- **Leads, not sources**: an answer from a search assistant or an AI tool, another converter's figure, a forum, a reviewer's notes, a quote of a book on a blog. A lead names a source to go and read; it is never cited as the source. Sean's cross-checks from other tools are weighed the same way, and the verdict on each is recorded where the work lives.
- **Textbooks** (_The Book of Yields_, _The Professional Chef_) count only when read and cited by page.
- **Standards bodies** for defined facts: NIST, BIPM, ISO, IEC, the CFR, Codex Alimentarius, the body that owns a conventional table.
- **Safety.** Downloads go in their own folders outside the repo, scripts in another; readers run with `python -I`; nothing personal (an email address, a name) ever goes in a request, a header, or a form (a research agent once did, and the request failed).

## 4. The process

What the `research` skill runs, for a new category or figure, and for re-opening one.

1. **Scope and classify** (§1): the facts in scope and the kind of each, said in a line before gathering.
2. **Gather.** For a whole category, or a figure many conversions rest on: two reviewers, blind to each other and to our figures, each recording every figure found with its source's words, URL, date, and stated condition. For one figure: one reviewer, then a checker. For a conventional fact from one body's table (shoe sizes, 2026-10-20): the table transcribed from the standard's own pages into the data file, and a checker transcribing the same pages blind, the two compared cell by cell.
3. **Screen** (§2.2) every figure found, counted or set aside, each with its reason, kept in the research folder.
4. **Decide** by the rule, in a data file that holds the figures and the rule as code (`figures.py`), from which the code and the docs are written (`write_ingredients.py`, `write_doc.py`); never by hand in two places.
5. **Check.** A third reader checks every citation against the source itself, not the reviewers' notes; corrections go into the data file and regenerate everything.
6. **Test.** Core's tests recompute each figure from its sources by the rule and hold it to the anchor; a defined fact gets its golden row.
7. **Document**, each in its home: the research doc (`docs/research/<topic>-N.md`: the rule as applied, the figures and how each was reached, what changed and why, the check, the sources considered and set aside, how to re-open), an ADR for a decision, `docs/UX-SPEC.md` where words on screen change, `docs/UNITS-CATALOG.md`, `docs/LEARNINGS.md`, the findings log. The About page shows the sources from the data.
8. **Ship** on the gate.

### How the work is split: an orchestrator and its agents

The method runs as one orchestrator and a few agents, each with one job and none of the others' context (Cooking's figures ran this way on 2026-10-16). It is the first worked piece of the wider goal in `docs/PLAN.md` §2, "A planner and agents that build".

- **The orchestrator** (the session) writes the brief: the facts in scope, the kind of each, the condition fixed, the output's shape (a findings file, and a CSV with a row per figure: source, the figure as given, the figure in our unit, the condition the source states, URL, exact words, date read), and the safety rules below. It never gathers itself, so it stays blind too; it screens, decides by the rule in the data file, and writes the code and the docs from it.
- **Two reviewers**, in parallel, from the same brief, each in a scratch folder of its own, told nothing of the other or of our figures (the brief names the things and the condition, never a number), each ending with its own estimate and why, so the orchestrator sees where judgment diverged before the rule decides.
- **One checker**, after the reconciliation, given only the citations as the docs will print them (`citations.json`), told to read each source itself and never the reviewers' notes, reporting row by row: confirmed, confirmed with a correction, could not reach, wrong (`check.csv`, `check.md`). Figures the reviewers found but did not cite go through the screen afterwards.
- **Handoffs are files, not conversation**: each agent's result is read from its folder; the orchestrator keeps what the record needs in `docs/research/<topic>-N/` and drops the downloads.
- **Safety, in every brief**: downloads in their own folders and scripts elsewhere, readers run with `python -I`; nothing personal (an email address, a name) in any request, header, or form; no bot check or paywall bypassed, a source behind one is "could not reach".
- **Cost**: the checker alone took about 0.7 million tokens over 255 tool calls. A category's worth of figures earns a pair of reviewers and a checker; one figure takes one reviewer and the checker.
- **The data file, where a pass gathered figures** (`brands.py`, 2026-10-20): it reads every keeper by its values, one parser for every notation the sources print, compares over the range people use, and writes the doc's table between markers, so a correction regenerates the record and nothing is typed twice. Live reads of charts the record already holds are compared cell by cell first (`sources.py`, shoe-sizes-3's Table 5), so a re-scan is never run on a hunch.

Run in waves, the kit's `orchestrate` skill arranges who does what; what it reads from here is below (moved from the project's old copy of that skill, 2026-12-05).

**What a brief reads, by job.** Sections, not whole docs, so an agent is not drowned:

| Job                                 | Read                                                                                                                                                                                                                   |
| ----------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A figure or a size table            | docs/RESEARCH.md §1 to §4; the category's catalog section (docs/UNITS-CATALOG.md); the research doc of the nearest precedent (docs/research/cooking-2.md §1 to §2)                                                     |
| A practice: design, interaction, IA | docs/RESEARCH.md §8; the UX-SPEC section the practice touches; docs/PLAN.md §2's bullet on it; our own evidence in docs/research/findings-friends-1.md                                                                 |
| Search and pages                    | docs/SEO.md; docs/research/seo-1.md's section on the question                                                                                                                                                          |
| A build piece                       | CLAUDE.md's non-negotiables and recipes; docs/ARCHITECTURE.md's rows for the files; the UX-SPEC section; docs/DESIGN-SYSTEM.md's pattern for the part; docs/TESTING.md's row for the spec file; the kit's `ship` skill |

**Cost precedents here**, for a wave's estimate (the actuals of each wave are in its pass's doc):

- Cooking's checker, no `check` notes: 0.7 million tokens, 255 calls.
- Five research workers at 150 calls: 1.5 to 2.5 million.
- The demand map's two checkers, 81 rows with `check` notes (2026-10-19): 0.54 million, 100 calls (44 rows of web quotes and probes in 37 calls; 37 rows of standards with a scanned PDF in 63).
- The brands' charts' three checkers, 287 cells and claims (2026-10-20): 0.76 million, 110 calls (105 rows over 19 pages in 31; 68 rows over 16 pages and files in 34; 114 rows against 95 local screenshots, texts, and PDFs in 45).
- So a checker over cells is budgeted by its pages and screenshots, about two calls a page and one a screenshot, never by its rows.
- A wave of two checkers' reports cost the orchestrator about 230 thousand tokens of context, a report landing twice: once as the reply, once as the save of it.

**Context-gauge estimates against the measured figure** (the gauge corrects the estimate each time; the close gives the estimate alone, one line):

- The demand map's wave 2 close: high by a factor of two (a smaller window assumed).
- Its wave 3 close: 35 % estimated, 38 % measured.
- The sources pass before its wave 3 (2026-10-21): 76 to 80 % estimated, 67 % measured; the next one low by as much.

## 5. Re-opening a figure

- **When:** a visitor reports a different figure (once the site takes feedback; the report is a lead, its source found and screened like any other); a new measurement appears (USDA's Foundation Foods releases are re-read by `usda_portions.py`); a product changes (a new grind, a new kind of leavener); a figure marked thin.
- **How:** one figure at a time, by the same steps: screen, read, add to the data file, regenerate; the test says what the figure becomes. The change and its reason go in the research doc or a later `<topic>-N.md`.
- **Measuring it ourselves**, where the sources cannot settle it, makes us a source counted like any other, if it is done as a source would: an instrument reading finer than the figure's precision, checked against a known reference (a 0.1 g scale and a known weight; a dry measuring cup checked by the water it holds level-full, replaced if more than 2% off); the stated condition followed to the letter; ten measurements from a fresh package; the mean, the standard deviation, the brand, and the date recorded. Ours never outranks the anchor; it counts once.

## 6. Adapting the rule to a new category

Ask, in order, and write the answers at the top of the category's research doc:

1. Does a standard define it? Then it is defined, and §1's first row is the whole method.
2. Does it follow from a physical property with a reference (a density, a heat of combustion)? Then compute it from the reference at the condition of use (§2.6).
3. Is it a trade's or a body's table? Then it is conventional: which bodies, and which is the visitor's default.
4. What condition must be fixed for the figure to mean one thing (temperature, fill, grade, cut)?
5. Which source is the field's anchor, and does it report its variance? Without one, the median stands alone and thin data stay thin until we measure.
6. What precision do the data have? Round to it.
7. What varies by region, and which region is the default?

A change the rule needs for a category is written in that category's research doc; a change that holds in general is written here and recorded as an amendment to ADR 0022.

## 7. Files

- `docs/research/<topic>-N.md`: one doc per topic and round; a later round supersedes an earlier one with a note at its top, and the earlier one stays as the record.
- `docs/research/<topic>-N/`: the data file and its rule, the generators, each reviewer's findings and figures, the check, the extractions, and a worker's scripts where they show how a pass measured (tooling, not product code: the lint leaves them alone). Downloads are not kept.
- `packages/core`: the data the generators write, the tests that hold it to its sources.

## 8. A practice, not a figure: how a way of doing something is researched

A figure has a kind (§1) and a rule computes it; a formula or a calculation is pure logic, verified on our own against its standard, with any dispute about it noted and nothing more (Sean, 2026-10-19: "for stuff that is purely factual or logic problems, we don't need to convolute the research"). A practice, a pattern of design, interaction, code, or process, a conceptual question, an idea to explore, has neither kind nor rule: it is gathered in layers and decided by principle (Sean's sourcing philosophy, 2026-10-19; ADR 0022, Amendments). The layers are gathered apart, and every finding carries its layer and its evidence level: measured with people, reasoned from principle, or asserted. Not every concept needs the dive: one that already stands on solid logic is reasoned out, recorded, and built; the layers are the framework for the deeper look, when we choose one, and they evolve as their strengths and limits show (Sean, 2026-10-19).

1. **Our own evidence first.** What our visitors and friends do and say (the findings log, the feedback archive, Umami, Search Console) and what we measured on the built site. A fact about our own product outranks anything written about products in general.
2. **The standards and the established practice**, two tiers kept apart: the normative floor nobody negotiates (WCAG, the WAI-ARIA patterns, the HTML and CSS specifications, a platform's own guidelines) and the reputable guidance built on research (the design research houses, the most cited pattern libraries, a field's agreed references). Where the guidance drifts or debates, the record says so rather than picking a side quietly.
3. **The community and its thinkers.** Leading voices, forums, threads, a comment under a bug: what gets surfaced because it is right, because it is contested, or because it confirms the established with a reason. Weighed as opinion with its reason, never counted as a vote.
4. **In the wild.** What working products and aspirational prototypes actually do, opened and tried rather than described: with a keyboard, a screen reader, and a phone, measured as we measure our own; and what they changed or reverted later, which is evidence too.
5. **The one-offs.** Ideas abstract or far from convention, kept to test a convention's reasons against, not to replace it.

**Deciding.** Where the layers agree, follow, and say which layer and which source. Where they conflict, decide by the principles this project already holds (CLAUDE.md's non-negotiables, docs/DESIGN-SYSTEM.md's patterns and component rules, docs/UX-SPEC.md) and record the reasoning where a decision goes: an ADR when it would be explained twice, else the findings log. Three rules keep it honest:

- **A hypothesis is called one.** Much written about interfaces for the AI era, conversational and headless ones included, is asserted or reasoned, not measured. It is followed where its logic holds, extended where its gaps show, and checked afterwards on our own numbers. Setting a practice nobody has measured is allowed; claiming it proven is not.
- **Neither contrarian nor deferential.** A break with a convention takes a stated reason and a way to check it; so does following one against our own evidence. Aesthetics and atmosphere are reasons (the themes, a wordmark at play), recorded as such, within the floors that never move: accuracy, accessibility, the budgets.
- **Reversible first.** A practice we are unsure of ships as a trial, one revertable commit, measured after; the five-person test waits for traction, and friends' rounds and the counts stand in.

Run with agents, workers gather by layer and checkers read the sources; the orchestrator decides (§4, "How the work is split"; the kit's `orchestrate` skill).

## 9. Filling a conventional fact's gaps: the tiers

A body's or a brand's table answers only what it prints (§1). Where the product needs an answer the table does not give, the shoe brands' charts being the first case (a brand that prints no foot length, or no column for the scale in focus), the gap is filled by the first tier that applies, and every filled figure says which, in its row (Sean's tiers, 2026-10-20, the hundred-and-eighteenth pass; built 2026-10-21, ADR 0028):

1. **The brand's own figure, as printed**: its foot length for the size, read at the nearest row; the row says nothing but ≈ where the nearest row's foot is not the foot.
2. **The brand's own stated rule, applied**: On says its Japan label is the foot plus about a centimetre, and Asics's NZ and AU pages say to add 1 to 1.5 cm to the foot to read its CM column, so their feet are their labels less one (Asics by the sources pass, 2026-10-21, docs/research/shoe-sizes-3.md §5, decision 5; a brand's own sentence outranks an inference from its measuring steps); the row says `by its own rule`, the brand's entry carries the rule (`labelMinusCm` in `packages/core/src/units/shoe-brands.ts`), and the note carries the words it rests on.
3. **A pattern in the record, corroborated**: a brand's grid family read from its steps, or a product length less a last allowance (Puma's product measurements run about a centimetre over ISO's feet, size for size), used only once the allowance is decided with Sean and said in the row. Not read yet; for Puma, Sean's call (2026-10-21, the hundred-and-twenty-fifth pass: the most accurate reading of what the source has, which is the product and not the foot) is to leave it at tier 4 until tier 5's measurements corroborate an allowance, since the record shows no single one: Puma's grid steps a round centimetre a size against ISO's 8.5 mm, so the gap grows from nothing at a US men's 4 (22.0 cm both) to about a centimetre at a 10 (28.0 against 27.1) and a centimetre and a half at a 13, and a product length read as the foot would put a Puma 10 a size large against every foot-based chart. Tier 5 read (2026-10-21, docs/research/shoe-sizes-3.md §5, decision 3): Puma's column equals a lab's inside length at a US 9, where the label and the length less an allowance agree within a millimetre; the grid stays uncorroborated, one measured size saying nothing of a column's step. The grid test (2026-10-21, ADR 0030): US and UK sizes grade at a third of an inch, 8.47 mm, so a length column stepping that barleycorn with unround values is a foot's, and one stepping a round centimetre a size at round numbers is the standard centimetre label, about a centimetre above the foot, whatever its heading; a chart's column is classified so before its words are read, and a label headed as the foot gives way to ISO's label (tier 4) only where three or more measured shoes of the brand corroborate the pattern.
4. **Label-equal to ISO**: the brand's size for a foot taken as ISO's size for that foot on the brand's own US scale, then read through the brand's own row for the other scales (Skechers, which prints no foot length; Puma, whose lengths are the shoe's inside, corroborated by the labs at a US 9; and New Balance, Under Armour, and Vans, whose columns are the standard centimetre label headed as the foot, overridden by the grid test where the labs measured them, ADR 0030; Brooks moved to tier 1 by its UK page's foot column: Sean's calls, 2026-10-21, docs/research/shoe-sizes-3.md §5); the row says `by ISO’s label` and carries ≈, since nothing of the brand's fixes it. A size typed at such a brand is read the same way, the note saying so.
5. **Third-party measurements and reports**: measured internal lengths (RunRepeat) by the measured-fact rule (§2), a median across sources; forums and resale sites as leads only; each source paused with Sean for its reputability before it counts. Read 2026-10-21 (docs/research/shoe-sizes-3.md §9): two labs at a US men's 9, every brand's shoe within a third of a size of the pack inside while the brands' printed feet spread a size and a half in two families (ISO's grid; a size above), so a measurement corroborates a convention's level and never chooses one; the decisions it feeds are that doc's §5.

A brand that prints no column for the scale in focus shows its size on its own scale with that scale's symbol, the row saying `prints no EU`; a foot off a chart's ends stays a dash, `off its chart`; a child's foot is off every adults' chart and reads the brand's kids' chart, one per brand composed from its age bands, its rows split at the restart at 1 onto ISO's children's and adult scales (ADR 0031, 2026-10-21), the row saying `kids`; off at Brooks, which prints none. The tier is disclosed in the row, never only in the note, so a filled figure is never mistaken for a printed one.

## 10. Fallbacks met on the shoe passes

What the brands' sites did on the brands' charts run (docs/research/shoe-sizes-2.md §6) and the sources pass (docs/research/shoe-sizes-3.md §6), for the next brief that names them. The general rule behind each is in the kit's `orchestrate` skill, §6; these are the cases (moved from the project's old copy of that skill, 2026-12-05).

- **Home sites that refuse scripts and the fetcher** (Akamai, Cloudflare, a bot check): seven of the twenty brands everywhere, four more at home.
- **Regional sites that answered**: Puma AU and NZ, Asics NZ and SG, Brooks AU, converse.ca, Reebok CA.
- **A column the home chart lacks**: Brooks UK prints foot lengths; Reebok AU prints UK and EU.
- **Clarks**: its GB and US pages join only on their UK size, the join checked row by row.
- **Crocs' size chart** shows "Loading…" and carries its words and its column's label in the page's embedded data.
- **Crocs' measuring steps**: a checker's "not on the page" against a saved copy that holds the words; the copy stands on its date, the dissent beside it.
- **Salomon**: its wide-foot line sits in its kids' snowboard boots' entries, so a claim's words name the chart or entry they sit in.
- **RTINGS**: internal lengths are in the pages' HTML for search engines and marked members-only, so paywalled; its free table gates its columns, read in the column definitions before any value.
- **Forums**: Reddit refused three ways, and communities behind Cloudflare; a thread wanted is read in my browser.
- **Saved page text as a cross-check**: three brands' charts sat in a browser worker's saved texts, 393 cells for no call.
- **A re-scan settled from data in hand**: the browser worker's live reads against the record, 1,221 cells equal, before any agent was spent.
