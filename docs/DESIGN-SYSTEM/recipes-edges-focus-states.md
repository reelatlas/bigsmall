# Design system, the long form: recipes, edges, focus and states

Moved word for word from `docs/DESIGN-SYSTEM.md` on 2026-12-08 (claude-kit R30), when that doc went back to rules and
reasons under its size rule (kit frontend F108). It holds the head of "Patterns" and its first four: "Recipes" (every recipe by name), "Edges and borders", "Focus", "States".

The rule is the one in `docs/DESIGN-SYSTEM.md`; this is its long form as written up to that day: each case, each
measurement, what was tried and when. Read by search, by a section's name or a bold lead. A value written here is
what was true the day it was written: the code is the source (`apps/web/src/lib/themes.ts`, the theme files,
`apps/web/src/styles/global.css`, `apps/web/src/lib/recipes.ts`, `apps/web/src/lib/timing.ts`), and a disagreement
is this part being old, not a bug. "Above" and "below" in the text are as the sections stood in the one doc;
`docs/DESIGN-SYSTEM.md` ▸ "Where each section went" maps every old heading to its part. What is learned later is added at
the end of the part it belongs to, under a heading that starts with its day.

<!-- word for word below this line: docs/DESIGN-SYSTEM.md at 97c7e35, lines 121-164 -->
## Patterns

### Recipes

A class list more than one file builds from is a recipe in `src/lib/recipes.ts`, written once so a shared shape cannot drift between Astro and TSX: the cards (`CARD`, and `LIST_CARD` for the table's place), a panel's title (`PANEL_TITLE`), a side panel's card and title row (`PANEL_CARD`, `PANEL_HEAD`, `PANEL_HEADING`), a page's column and its main one (`PAGE_COLUMN`, `PAGE_MAIN`), the content column, centered on every page and the converter's second track, after the page's margin (`CONTENT_COLUMN`, `COLUMN_CELL`), and the converter page's main and footer on its three tracks (`CONVERTER_MAIN`, `IN_CONVERTER_GRID`, `CONVERTER_FOOT`; `FOOT`, every footer's own), a section's heading on a page (`SECTION_HEADING`: About's sketchbook, the not-found page's, the gallery's themes), a disclosure's row (`DISCLOSURE`, Every formula's categories and Show all over them), the links (`LINK`, `QUIET_LINK`, `INLINE_LINK`), a group's title (`GROUP_TITLE`), a count beside a label (`COUNT`), and the word and its count on one baseline (`LABEL_WITH_COUNT`), a line over a row or a foot that fills (`ROW_RULE`), a side panel's accent edge while it has the keys (`PANEL_ACTIVE`), a section's name stuck under the head (`STUCK_HEADING`), the fluid shells (`SHELL`, `SHELL_PANEL`; each shell's resting style beside its one use), the menus (`MENU_ROOT`, `MENU_SIZER`, `MENU_SIZER_LABEL`, `MENU_SHELL`, `MENU_TRIGGER`, `MENU_CHEVRON`, `MENU_OPTION`, shared by the theme menu and the category menu), a row in a list of choices (`CHOICE_ROW`: a setting's row, `OPTION_ROW`, Units' systems; a menu's choice, `MENU_OPTION`; More's items), the fill of a row holding a control, under the pointer and with focus (`CHOICE_FILL`), a unit's symbol wherever it shows, and its name beside it (`unitSymbol()`, `unitName()`), a muted line in a list's gutter and a list's foot row (`LIST_LINE`, `LIST_FOOT`; the tidy of 2026-10-21), the short message for a value with no answer (`NO_ANSWER`), a message in place of a list's rows (`LIST_MESSAGE`), the field row (`FIELD_ROW`) and a field's resting edge (`FIELD_EDGE`), the text fields (`FIELD_STACK`, `FIELD_LABEL`, `TEXT_INPUT`, `TEXT_AREA`), the rows a field's cursor moves through (`CURSOR_ROW`, and `rowFill()` for their fill), the type ladders (`NUMBER_SIZES`, `WORDMARK_SIZES`), and the wordmark's face and lines (`WORDMARK_FACE`, `PLAYING_LINE`, `ART_LINE`).

- A recipe whose look depends on a state is a small function returning class lists (`rowFill(selected, current)`, `unitSymbol(alone)`, `unitName(shown)`), so the states can never both apply and fight over one property.

- A list only one file uses stays in that file, as an UPPER_SNAKE constant beside its markup (`TEXT_LAYER` in ValueField, `DISPLAY_TEXT` in Calculator). It moves to `recipes.ts` when a second file needs it.
- A recipe holds only what every use shares. A part one use needs and another must not have goes in that use or in a variant recipe: merging the shells once gave the shortcuts map a fading edge (docs/LEARNINGS.md, "Merging recipes can undo a fix").
- TSX joins class lists with `cx()`, which leaves out any a condition turned off (`cx('font-semibold', !compact && 'text-ink-muted')`); Astro joins them with `class:list`. Never a template string with `? '' :`, which leaves stray spaces.
- Recipes hold tokens only, like every class list, and the token guard checks them.

### Edges and borders

- **2 px is a control's edge.** Fields, secondary buttons, and the table's place (`LIST_CARD`, the box's popup, whose rows people pick) share `border-2` in `--edge`, so no control looks lighter-edged than its neighbor (the table's since Sean, 2026-10-08). A border is the one edge children cannot paint over; an inset ring is drawn under them, which is how row highlights once ate into it.
- **1 px is a divider or a keycap.** The line under a menu's trigger, between the matches' groups, the toolbar divider (`border-l`), and keycaps use `border`. A card is 1 px in `--line` (the calculator, the lab's panels), a light frame for what comes and goes.
- **Open is accent.** A shell's edge is `border-edge` at rest and `border-accent` while open or while something inside has focus; a ghost menu, with no edge at rest, draws its open edge as a 2 px outline inside its card (`MENU_SHELL`), which takes no room. The calculator's card does the same while focus is inside it: its 1 px border and a 1 px ring turn accent, 2 px like a focused box, so nothing moves.
- **A control's edge identifies it.** `--edge` passes 3:1 against the page and the surface in every theme, so a field's resting edge meets WCAG 1.4.11 by itself, and the theme test enforces it. `--line` stays subtle because a divider only groups. Each theme's `--edge` is its `--line` moved toward `--ink` to the first step past 3:1. Introduced 2026-10-06 as a trial (findings-0, sixth pass) and kept (Sean, 2026-10-15).
- **Each seam is drawn once.** Joined pieces (a segmented control, the Move menu) each have their whole edge and overlap the one before by its width, focus turning the piece's own edge the focus color, and are checked at a device scale of 1, 1.25 and 1.5, where two drawn copies of a seam round to different pixels (2026-10-15).

### Focus

- **One ring.** The base layer gives every `:focus-visible` element a 2 px `--focus` outline offset by 2 px. Buttons, chips, and links rely on it and add nothing. A drawn control whose input is out of sight takes the same ring on its box when the input has focus (`focus-ring-peer`, the `Checkbox`).
- **Never pair `outline-none` with focus utilities.** In Tailwind v4, `outline-none` sets the outline style to none, and `focus-visible:outline-2` then draws nothing (docs/LEARNINGS.md).
- **Inset where an edge clips or crowds.** `focus-ring-within-inset` on the menus' option labels; `focus-ring-inset` on a control flush in a filled row (Units' handles), so the ring follows the control's corners inside its row (Sean, 2026-10-15). Joined pieces (segments, the Move menu) take focus on their own edge instead (`SegmentedControl`).
- **Shell edges for fields and open shells.** The field's input sets `outline-none`; its shell's accent edge (`focus-within:border-accent`) is the indicator. The shortcuts toggle shows the ring while closed and none while open (`group-data-open:outline-none`): the open shell's accent edge says where focus is. The menus' triggers show the standard ring, nothing clipping them at rest; while open, focus is in their list.
- **A tap never moves focus into a text field.** On a touch screen that brings the keyboard up, so a control that puts the caret back in the box after a click or a key leaves focus where it is after a tap (`pressedByTouch()`, `src/lib/modality.ts`; ADR 0015). A control that closes on `pointerup` (the category menu's choices) ends the tap with `preventDefault()` on `touchend`, or the browser's click after it lands on what the control uncovered.
- **The list is never focused.** Rows are virtually focused through `aria-activedescendant`; the listbox has `tabIndex={-1}` so Chrome does not make it a Tab stop.
- **Focus moves without a scroll of its own under a stuck head.** A panel's first control and a closed panel's button take focus with `preventScroll`, the layout having placed the panel, and the page scrolls only when the control's measured box is outside the window (`focusStill`, `Converter.tsx`; `SidePanel`, `Calculator`): Chrome's own focus scroll trusts the static layout, which a stuck bar's child does not have (docs/LEARNINGS.md, "Chrome scrolls to a focused control's static place inside a sticky bar").

### States

One look per state, defined here and taken by every control; a component adds none of its own (Sean, 2026-10-18: one logic and one language for the states, variants named where a shape needs one).

- **Hover** (a pointer; a touch screen has none, ADR 0015): a row or a ghost control fills with the raised surface (`hover:bg-surface-raised`, `CHOICE_FILL`, `rowFill`); an accent fill steps to its hover tone, derived in the bridge from the theme's own, so the label keeps its ink (`accent-soft-hover`: the chip, the soft button; `accent-hover`: the primary button, 2026-10-18, 90 % opacity until then); a text control takes the ink and the accent underline (links, tabs); a control that is on keeps its look under the pointer (`Button`'s `ON`), so on never flickers back.
- **Focus**: the one ring ("Focus").
- **Pressed**: a button steps to 80 % while held (`active:opacity-80`); rows, segments, and checkboxes change on the press itself and need no held look.
- **On, chosen**: the accent's soft tint (`bg-accent-soft`: a checked segment or menu choice, an `on` ghost button, the box's unit row); a mark that is on takes the full accent (`Checkbox`'s box, the primary button's fill); a chosen tab takes the ink and the accent underline, as a link does under the pointer.
- **Current** (the cursor, the row a key will act on): the raised surface (`rowFill(false, true)`, `CHOICE_FILL`'s focus-within), softer than chosen, never the accent.
- **Disabled, or busy**: the control keeps its place and size, takes the arrow ("Cursors"), and fades as a whole to 50 % with its label (`disabled:opacity-50`, `aria-disabled:opacity-50`: buttons, tools, menu items, keys; a whole strip through its fieldset): WCAG asks no contrast of an inert control, which is why opacity is right here and wrong for quieter text ("Semantic tokens"). Two variants with the same logic: a switch that is fixed while its row still informs fades its box alone (the box's unit in Edit, `Checkbox`); a segment inert alone in a joined strip takes the muted ink (the Move menu's end), since a fade would cut the strip's shared edge. `aria-disabled` where the control must keep its Tab stop (a toolbar's tools, the calculator's Use, a reset, a form sending), `disabled` where it may leave the order.
- **Wrong, or nothing to show**: a message in the danger ink (`NO_ANSWER`, a row's "Too large", the failed send line), never a red edge; an empty state says what to try (`LIST_MESSAGE`).
- Content shown on hover meets WCAG 1.4.13: Escape dismisses it without moving the pointer, the pointer can move onto it without it closing (trigger and panel one element), and it stays until left; a click pins it, and a touch screen never peeks (2026-10-06).

