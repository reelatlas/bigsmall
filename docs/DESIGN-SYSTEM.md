# Design system

The rules of bigsmall's interface, each with its reason. Behavior lives in docs/UX-SPEC.md; this file is how things look and are built. It restates no value the code holds: a rule names the token, recipe, or file that does. Every section's long form (each case, each measurement, what was tried) stands word for word in `docs/DESIGN-SYSTEM/` ("Where each section went"), as written up to 2026-12-08; a bold lead here is the same lead there.

## Where the values are

- Tokens, their contrast pairs, the derived colors: `apps/web/src/lib/themes.ts` (`TOKEN_CONTRACT`, `CONTRAST_PAIRS`, `DERIVED_COLORS`); each theme's values: `apps/web/src/styles/themes/<id>.css`; the bridge, the page's frame, the house utilities, the base rules: `apps/web/src/styles/global.css`.
- Shared class lists and the type ladders: `apps/web/src/lib/recipes.ts`. Delays: `apps/web/src/lib/timing.ts`. The parts, and the tokens by role: `docs/DESIGN-INVENTORY.md`.

A disagreement between this doc and the code is a bug in this doc. A value read in a part is what was true the day it was written.

## Token layers

1. **Semantic tokens** are what components use. They name a role, never a color: `--ink` is the text color, whatever a theme makes it.
2. **Themes** assign values to semantic tokens and are nothing else (docs/THEMING.md).
3. **Derived tokens** are computed once in the bridge from semantic tokens, so they follow every theme.
4. **Component tokens** exist only when a component needs its own knob. None yet.

No raw value appears inside a component ("Token guard"); artwork is the one exception (the sketches, the brand assets, the Flip button's particles). A design the tokens cannot express gets a token, named below and defined in every theme, which the theme contract test holds.

## Semantic tokens

- Color: `--canvas`, `--surface`, `--surface-raised`; `--ink`, `--ink-muted`; `--accent`, `--on-accent`, `--accent-soft`; `--line` (a divider), `--edge` (a control's edge); `--focus`, `--danger`, `--success`; `--art-1` to `--art-3` (the theme art).
- Type: `--type-display`, `--type-body`, `--type-numeric`. Shape and depth: `--shape-sm`, `--shape-md`, `--shape-lg`; `--elevation-sm`, `--elevation-md`.
- Motion: `--motion-fast`, `--motion-base`, `--motion-slow`, `--motion-ease`; `--motion-glide`, the even curve for travel; `--highlight-fade`.
- **A see-through color is a derived color**, worked out in the bridge from each theme's own; the theme test mixes it as the browser does and checks its pairs.
- **Quieter text takes `--ink-muted`, never opacity**, which falls under the contrast pairs, differently in each theme. A control that can do nothing is the one exception ("States").

## Tailwind bridge

- **`global.css` maps tokens into Tailwind's theme with `@theme inline`**, so a utility keeps its `var()` and re-themes at runtime (`bg-surface`, `text-ink`, `border-edge`, `rounded-md`; `font-numeric` also turns on tabular digits).
- **Layout and spacing use Tailwind's default scale, which no theme changes.** Two spacing tokens are named, set per screen class: the page's frame (`--page-frame`, `px-frame`) and a section's step (`--spacing-section`, `mt-section`).
- House utilities are written once in `global.css` (`focus-ring-inset`, `check-draw`, `text-trim-cap`, and the rest).

## Token guard

- **`pnpm lint` reads every string in `apps/web/src` and fails on a value that bypasses the tokens** (`RAW_VALUES`, `eslint.config.js`): a raw or palette color, an arbitrary value holding a value, a numbered duration, a stock easing, a radius, shadow or font outside the tokens, a token made see-through, a number of milliseconds in a timer.
- Allowed: an arbitrary value that names structure, and the spacing scale. Raw values belong in the theme files and the bridge.
- **When it flags something.** Use the existing token if one fits. If none does, the need is a design decision: bring it to the owner with a recommendation before building on it. Never silence the guard with a disable comment.

## Component rules

Every component in `apps/web/src/components/`:

1. Uses tokens only, and no arbitrary-value utility where a token utility exists.
2. Is keyboard-operable with a visible focus indicator ("Focus"); a browser test tabs through the page.
3. Has an accessible name: a visible label, `aria-label`, or `aria-labelledby`.
4. Has a touch target of at least 44 × 44 CSS px (WCAG 2.5.8); one drawn smaller for a mouse keeps it for a touch screen alone.
5. Works at 320 px wide and 400 % zoom without sideways scrolling. Anything added to a row that shares space is checked at 320 px, and gives way (a word becomes screen-reader-only, a row stacks) rather than shrinking targets.
6. Respects reduced motion by using the motion tokens.
7. Appears in `/dev/gallery` in the variants and states that ship.
8. Passes the Playwright axe suite on desktop and mobile.
9. Takes what it branches on as a prop, never as children: Astro hands a TSX component its children as markup.
10. Writes ARIA roles, handlers, and `aria-*` on the element, never through a spread, so jsx-a11y can check them; a rule of its that does not fit a sound pattern is disabled on that element alone, with the reason.
11. Gives a labelled container a role that takes a name (`role="group"`).
12. If it owns keys, moves focus into itself when it opens, returns it to its trigger when it closes, and answers its keys only while focus is inside (WCAG 2.1.4).
13. Sets no margin on its own outer edge: whoever places it spaces it.

Prefer native elements. The box is the one hand-built composite (the WAI-ARIA combobox pattern, ADR 0006, ADR 0012); a new one starts from that pattern and the axe suite, with a library only for a measured need recorded in an ADR.

## Patterns

### Recipes

- **A class list more than one file builds from is a recipe in `src/lib/recipes.ts`**, written once so a shape cannot drift between Astro and TSX.
- A look that depends on a state is a function returning class lists (`rowFill`), so two states never fight over one property.
- A recipe holds only what every use shares.
- TSX joins class lists with `cx()`, Astro with `class:list`; never a template string with `? '' :`.

### Edges and borders

- **A control's edge is the heavy border in `--edge`** (`border-2`), so no control looks lighter-edged than its neighbor; a border is the one edge children cannot paint over. **A divider, a keycap, or a card that comes and goes is the hairline** in `--line`.
- **Open is accent.** A shell's edge turns accent while open or focused inside; a ghost menu draws it as an outline inside its card, which takes no room.
- **A control's edge identifies it**: `--edge` passes 3:1 in every theme (WCAG 1.4.11; the theme test).
- **Each seam is drawn once**: joined pieces overlap the one before, checked at fractional device scales.

### Focus

- **One ring.** The base layer gives every `:focus-visible` element the `--focus` outline; a drawn control whose input is out of sight takes it on its box (`focus-ring-peer`).
- **Never pair `outline-none` with focus utilities**: Tailwind v4 then draws nothing.
- **Inset where an edge clips or crowds** (`focus-ring-within-inset`, `focus-ring-inset`). **Shell edges for fields and open shells**: the accent edge is the indicator.
- **A tap never moves focus into a text field** (`pressedByTouch()`, `lib/modality.ts`; ADR 0015).
- **The list is never focused**: rows take `aria-activedescendant`, and the listbox is no Tab stop.
- **Focus moves without a scroll of its own under a stuck head** (`focusStill`): the page scrolls only when the control's measured box is outside the window.

### States

One look per state, defined here and taken by every control; a component adds none of its own (Sean, 2026-10-18).

- **Hover**: a row or a ghost control fills with the raised surface (`CHOICE_FILL`); an accent fill steps to its derived hover tone; a control that is on keeps its look.
- **Focus**: the one ring. **Pressed**: a button dims while held; rows, segments, and checkboxes change on the press itself.
- **On, chosen**: the accent's soft tint; a mark that is on, the full accent. **Current** (the cursor): the raised surface, never the accent.
- **Disabled, or busy**: the control keeps its place and size, takes the arrow, and fades as a whole (WCAG asks no contrast of an inert control). `aria-disabled` where it must keep its Tab stop, `disabled` where it may leave the order.
- Content shown on hover meets WCAG 1.4.13.
- **Wrong, or nothing to show**: a message in the danger ink (`NO_ANSWER`), never a red edge; an empty state says what to try (`LIST_MESSAGE`).

### Motion

- Components write `transition-colors` or a transition naming its properties: the bridge gives every transition the fast token and the theme's easing. List rows change at once, so keyboard movement never lags.
- Reduced motion zeroes the motion tokens with an unlayered rule after the theme imports, and a blanket rule stops the rest; `--highlight-fade` stays, a change of color with no movement.
- **Type that steps to fit.** Text that may not fit its box steps down a type ladder in `recipes.ts` (`NUMBER_SIZES`, `WORDMARK_SIZES`) to the largest size that fits: never a size in between, never clipped, never a third way to measure (`useFitStep`, `useFieldFit`, `fitPhrase`).
- **Nothing clips a moving line.** The wordmark holds its box while its line is out of the flow.
- **The wordmark at play** runs only while hovered or tapped, never under reduced motion. **The sketchbook at play** keeps its limits in code (`FLICKER_SHARE`, `SKETCH_MIN_GAP_MS`), held by a unit test. **The Flip button's answer** (`burst.ts`) is artwork.
- **A check that draws itself in** (`check-draw`) confirms an action in a labelled button and rests fully drawn; an icon-only button swaps its icon for `CopiedIcon`.
- **A unit moving between shown and hidden glides and flashes** (`glide.ts`, `lib/flash.ts`): what leaves fades first, what moves glides throughout, what arrives fades in last, on `--motion-glide`, since a glide on a theme's easing reads as a jump. The rows themselves move, so the page takes clicks.

### Corners

- **An element inset in a rounded shell takes the shell's radius less the inset, border included** (`rounded-nested`, `rounded-nested-md`), so the curves stay concentric.
- **A mark whose shape carries meaning stays square in every theme** (`rounded-mark`): a circle says radio.

### Responsive layout

- **Decide by the box, not the layout.** Fit is decided by measuring a thing's own box or its container, never by which layout it is in, a breakpoint standing in for its width, or a count of characters. Where the converter places its pieces is declared once (`TABLE_GRID`).
- **Tiles by their container.** **Switch at a container size, measured.** A row that must change layout switches at the smallest stock container size above its widest case, measured in every theme; browser tests pin both sides.
- **A column beside the rows.** The content column (`CONTENT_COLUMN`) is centered on every page with the header on it. From `md` the converter page is one grid of three tracks (`grid-cols-margin-box-and-side`) handed down by subgrids: an open side panel takes the window's margin first, and the column moves only by what the panel still lacks.
- **The page's two ends mirror.** The frame is one token per screen class, the same on every side of every page. **Sections step by the frame** (`mt-section`). A gap is set on the thing that follows, padding only inside a box.
- **Ahead of a row of tools.** Where a control leading a row of icon buttons does not fit beside them, the tools keep the line and it wraps under them (`TABLE_TOOLS_ROW`).
- **Columns across rows.** A list whose rows line up in columns is one grid, each row a subgrid.
- **Columns that give way.** A column good to have but not needed to read a row (`data-column`) shows while every one of its cells fits whole and hides in every row at once otherwise (`useColumnsFit`), decided from the last to give way, so one hidden for room comes back. A `data-fits` cell never hides.
- **A cell that reacts to its column.** The single units size the table's columns; a symbol is never cut short; a label is cut short rather than hidden beside one; a brand's name is its row's label and never gives way.
- **Laid over a row.** What shows over a row's end is a grid item on the row's area, never a positioned child (WebKit).
- **A second tap, click, or Enter copies** within `DOUBLE_TAP_MS`: the first press acts at once.
- **As wide as the widest label.** A control whose label changes takes its width from an unseen sizer stacking every label.
- Only what is rendered can be measured. **A centered column is full width in any parent.**

### Fluid shells

- **A control that opens a list or panel keeps both in one shape, drawn over the page so nothing reflows**, its native semantics inside (`SHELL`, `SHELL_PANEL`, the `MENU_*` recipes).
- A fixed-size **placeholder** holds the layout. The **shell** is bordered (`FIELD_SHELL`: its edge eases) or ghost (`GHOST`, `MENU_SHELL`: nothing eases, since its panel appears at once). A **menu** is a trigger over a `fieldset` of radios.
- A shell inside a scroll container rises to the **top layer** while open (`POPOVER_RESET`; ADR 0023). What a menu does while open is one hook (`useShellMenu`). A **dropdown under an icon trigger** (`MoreMenu`) is the third shape.
- A shell closes on Escape, a press outside, and focus moving outside; never on a bare blur. A press on a choice keeps focus put, so the pick lands first.
- A menu's arrows apply a choice only where trying it costs nothing (themes); elsewhere Enter or a click applies it.

### Fields

- The box is `ValueField`: a shell's edge without ever opening, its list the table under it. **Row**: `FIELD_ROW`.
- **Text fields** (`TEXT_INPUT`, `TEXT_AREA`): the text is 16 px, under which a phone zooms into a focused field.
- **Text layer.** The value is drawn by an `aria-hidden` layer over an input whose own text is transparent; the input keeps the caret and the accessibility tree.
- **Size steps** (`useFieldFit`): the largest of `NUMBER_SIZES` at which the text fits on one line.
- **Two pills.** What gives way does so one part at a time, in a fixed order; the row wraps only where it fits at no size, by the measurement's `data-wrap`, never the browser's own wrapping.
- **Chip.** Its name gives way before the text steps down, hidden, not removed, so it can be measured. **Chip of a pair**: the same.
- **Clear.** Its mousedown is prevented, so focus and a phone's keyboard stay. **Buttons inside a field** are out of the Tab order.

### Lists

- **Matched letters** are set heavier and nothing else changes.
- **The cursor's lists** (`LIST_CARD`, `CURSOR_ROW`, `rowFill()`): the unit in the box in the accent's soft tint; the cursor's row in the raised surface, never an outline, with no transition.
- **No value yet** is a muted em dash (`NO_VALUE`). **The copied check** flashes over the row's end (`COPY_CELL`).
- **The scrollbar's room is kept** (`scrollbar-gutter: stable`), so a centered column never steps aside.
- **Stuck layers.** A part held at the window's top is `sticky` with the canvas behind it, a step past its column; a part stuck under another sits a pixel under its measured edge. Lowest to highest: the rows, `STUCK_HEADING`, `TABLE_HEAD_CELL`, an open `SHELL`. A rule shown only while stuck comes from a sentinel (`data-stuck`), a stand-in for `scroll-state()` container queries until WebKit has them. The page opts out of scroll anchoring (ADR 0025); what must stay put is kept by hand (`keeping`, `useKept`).
- **Sections.** A sizer row holds every value, symbol, and name, so no column moves as what shows changes. Edit's foot sticks square, as wide as the rows it covers.
- **Values line up on the decimal point**, the one rule every value cell follows: a value splits at its mark into a right-aligned whole and a left-aligned rest. The ≈ sits at the column's start (`MARK_CELL`); a sign, a < or a > stays with its digits. Anything that cannot follow the rule says why here.
- A listbox holds only options and groups of options. **A sizer cell renders only with content.**

### Icon buttons and the toolbar

- An icon-only action is a ghost square `Button` with an `aria-label`; in a toolbar one that can do nothing is `aria-disabled`, keeping its place.
- **A toolbar is one Tab stop** (`data-tool`, `data-plane`; ADR 0014). **A toolbar is one row** (ADR 0023): a touch screen scrolls it sideways; a mouse gets More (`MoreMenu`, `fitTools`), the widths kept once read.
- **Tabs** (`Tabs`): the WAI-ARIA pattern; a switch keeps the row where it sat. **Slots** (`lib/slots.ts`): a control an island owns in the static header is drawn into a slot reserved at its final size.
- **Edges line up, glyphs sit inside.** A row of ghost buttons meets the column's edge with its outer button's edge.
- **Switched on.** A ghost button that opens a panel or sets a mode takes `on`, with `aria-expanded` or `aria-pressed`; Edit reads Done instead.
- **Space by what shows.** **Sections and dividers, by what shows.** Space is judged by the ink on each side of it, measured by browser tests in every theme.
- **Small labels.** A word in a pill is trimmed to its cap height (`text-trim-cap`), so the ink sits centered.

### Settings

- **One choice of a few** is a `SegmentedControl` (`SegmentedToggles` for several), in a fieldset whose legend names it, drawn smaller than its tap target.
- **A row reordered by a handle** (`SystemRows`): a drag, or a Move menu on a press (WCAG 2.5.7).
- **A list of choices** keeps checkboxes, a row each (`OPTION_ROW`). A checkbox is drawn (`Checkbox`), the row its target; over a group, a `TriCheckbox`.
- **A row holding a control is filled as the table's cursor fills a row** (`CHOICE_FILL`), its focus ring staying.

### Side panels

- **A side panel** (`SidePanel`) takes the keys after a click anywhere in it; one opens at a time (`TABLE_SIDE_CELL`). While the head is stuck it sticks too, and its card scrolls inside (`side-panel-room`).
- **Where the keys go**: its edge turns accent while focus is inside (`PANEL_ACTIVE`); its keys are `lib/panel-keys.ts`; it is not modal.

### Calculator

- A card and a side panel (`PANEL_CARD`), its display a field's geometry drawn by `NumberText`. Tab cycles its marked stops; the arrows move by where each button sits (`nextInDirection`).

### Links

- `LINK`: ink, underlined in the accent, which passes 3:1, enough for an underline and not for text. `INLINE_LINK`, in a muted sentence, carries no mark at rest (Sean's call). `QUIET_LINK` is out of the way until wanted.

### Cursors

- Every control that answers a click shows the hand, and a disabled one the arrow, never `not-allowed`: one base rule in `global.css`. A smoke test reads every control's cursor.

### Copy

- **Sentence case** for every label, button, heading, message, and theme name. **Category names**: capitalized, the first word alone.
- **Units follow the standards, not the sentence-case rule**: symbols as written, names lowercase but Celsius and Fahrenheit.
- **Short and plain.** No exclamation marks but the one approved; error and empty-state text says what to try next.
- **Digit groups never break** where text may wrap (U+202F).

## Inventory

The parts are listed in `docs/DESIGN-INVENTORY.md`: one row a part, with its level, what it is built from, and its file, and under them the tokens by role. A script writes it from the code (`python3 -I ~/Projects/claude-kit/tooling/inventory.py --write`), the gate fails on a part with no row, and it is never edited by hand. The table kept by hand until 2026-12-08, each component with its notes: `DESIGN-SYSTEM/inventory.md`. A TSX component used in an Astro file with no `client:` directive renders to static HTML and ships no JavaScript.

## The gallery

`/dev/gallery` renders one card per theme, each pinned with `data-theme`, holding every component in the variants and states that ship, from the real components; axe checks it.

## Tuning labs

- **Dev pages, and when one is right.** A page under `/dev` ships to the live site, unlinked, so it earns its place only where an artifact cannot do: it needs the real components, tokens, fonts or measurements, the real engine, or the production origin itself. Each has a reason and a retirement condition in the roster below; one past it retires by the "Retire a lab" recipe (docs/PLAYBOOK.md).
- The roster. `/dev/gallery`: every component in every theme, for the eye and for axe; never retires by itself. `/dev/wordmark-lab`, `/dev/sketchbook-lab`: motion tuned by eye on the real thing, the first also the sheet a browser test reads; each retires once its motion is settled for good, no version is being compared, and the fit check is a test of its own. `/dev/owner`: the owner's switch for Umami, which only a page on the origin can set; retires when Umami offers an exclusion that holds on a phone, or the tracker leaves.
- A behavior with more than a couple of settings gets a tuning lab, every shipped version a preset; a design question with a few answers gets a prototype lab, which retires once its answer ships.

## Brand assets

`apps/web/scripts/brand-assets.mjs` draws the mark, the icons, and the link preview from the Daylight theme's tokens into `apps/web/public/`; the small circle's mint is the one color not from a token. Run `pnpm --filter @bigsmall/web brand` after changing the mark, the Daylight colors, the name, or the tagline.

## The sketchbook

- **Artwork, not interface.** Each sketch keeps colors of its own. **Set once, shown by id** (`SketchSprite.astro`). **Safe on a page**: a file holds no ids, links, styles, or scripts.
- **On whole pixels, each tile clipping its own change.** A tile clips to its corners and lifts the clip only for a change that reaches past it (`REACHING_EFFECTS`); the sketchbook clips at the page's edge (`PAGE_BLEED`), so nothing lets a phone pan sideways.
- **Adding one.** Draw it on the tile, add its file and its line in `sketches.ts`, and look at it in the lab's sheet.

## Adding a component

The steps are the "Add a component" recipe (docs/PLAYBOOK.md): check the inventory and extend before adding, build from the token utilities, the recipes, and the patterns here, show it in the gallery, pass axe, and write the inventory again.

## Where each section went

Every line of this doc as it stood at `97c7e35` is in one of these, byte for byte (`python3 -I docs/research/2026-12-08-r30/design-doc-split.py prove`):

`tokens-and-guard.md` (Token layers to Token guard), `component-rules.md`, `recipes-edges-focus-states.md`, `motion-and-corners.md`, `responsive-layout.md`, `shells-and-fields.md` (Fluid shells, Fields), `lists.md`, `toolbar-settings-panels.md` (Icon buttons and the toolbar to Calculator), `links-cursors-copy.md`, `inventory.md`, `gallery-labs-brand-sketchbook.md` (The gallery to Adding a component).

## Keeping this doc

- A new rule is one bullet here, with its reason and where it stands in the code; its story goes at the end of its part, under a heading that starts with its day.
- A rule a later change reverses is taken out of here in the same commit; the part keeps the story.
- No value the code holds goes in. This doc is held to 24,000 bytes (`python3 -I ~/Projects/claude-kit/tooling/project-shape.py --sizes`).
