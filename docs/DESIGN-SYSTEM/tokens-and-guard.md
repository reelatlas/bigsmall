# Design system, the long form: tokens, the bridge and the guard

Moved word for word from `docs/DESIGN-SYSTEM.md` on 2026-12-08 (claude-kit R30), when that doc went back to rules and
reasons under its size rule (kit frontend F108). It holds the doc's opening lines, "Token layers", "Semantic tokens" (each token's role, the derived colors, muted ink over opacity), "Tailwind bridge" (every utility and what it resolves to, the house utilities) and "Token guard" (what it flags, what it allows, what to do when it flags).

The rule is the one in `docs/DESIGN-SYSTEM.md`; this is its long form as written up to that day: each case, each
measurement, what was tried and when. Read by search, by a section's name or a bold lead. A value written here is
what was true the day it was written: the code is the source (`apps/web/src/lib/themes.ts`, the theme files,
`apps/web/src/styles/global.css`, `apps/web/src/lib/recipes.ts`, `apps/web/src/lib/timing.ts`), and a disagreement
is this part being old, not a bug. "Above" and "below" in the text are as the sections stood in the one doc;
`docs/DESIGN-SYSTEM.md` ▸ "Where each section went" maps every old heading to its part. What is learned later is added at
the end of the part it belongs to, under a heading that starts with its day.

<!-- word for word below this line: docs/DESIGN-SYSTEM.md at 97c7e35, lines 2-98 -->

Tokens, the Tailwind bridge, the patterns every control follows, and the component inventory. Behavior lives in docs/UX-SPEC.md; this file is how things look and are built.

## Token layers

1. **Semantic tokens** are what components use. They describe a role, never a color: `--ink` is "the text color", whatever a theme makes it.
2. **Themes** assign values to semantic tokens in `apps/web/src/styles/themes/<id>.css`. A theme is nothing but a token set plus, later, an optional decoration stylesheet.
3. **Derived tokens** are computed once in the bridge from semantic tokens (the nested corner radii, and the see-through colors listed in `DERIVED_COLORS`, `src/lib/themes.ts`). They follow every theme automatically.
4. **Component tokens** exist only when a component needs its own knob. None yet. Prefer a semantic token.

Raw values (a hex color, a pixel radius, a literal duration) never appear inside a component, and `pnpm lint` enforces it (see "Token guard"). Artwork is the one exception: the sketches, the brand assets, and the Flip button's particles keep values of their own ("Token guard", "The sketchbook"). If a design needs something the tokens cannot express, add a token, document it here, and define it in every theme. The theme contract test fails until every theme has it.

## Semantic tokens

| Token                                             | Role                                                                                                                  |
| ------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| `--canvas`                                        | Page background                                                                                                       |
| `--surface`                                       | Cards, fields, panels                                                                                                 |
| `--surface-raised`                                | Hover states and anything sitting on a surface; visibly different from `--surface`                                    |
| `--ink`                                           | Primary text                                                                                                          |
| `--ink-muted`                                     | Secondary text, labels, hints. Still body-text contrast (4.5:1)                                                       |
| `--accent`                                        | The one brand color: active edges, primary buttons, links                                                             |
| `--on-accent`                                     | Text and icons placed on `--accent`                                                                                   |
| `--accent-soft`                                   | Tinted backgrounds: selected rows, chips                                                                              |
| `--line`                                          | Dividers and decorative borders: list headers, the toolbar rule, keycaps, cards                                       |
| `--edge`                                          | A control's resting edge: fields, secondary buttons, the table's card. 3:1 or more against `--canvas` and `--surface` |
| `--focus`                                         | Focus ring. Often equals `--accent`; dark themes may pick a brighter hue                                              |
| `--danger`, `--success`                           | Error and success text and indicators (the out-of-range message, the copy check)                                      |
| `--art-1`, `--art-2`, `--art-3`                   | The theme art's colors (`ThemeArt`). Decoration only, so they have no contrast pair                                   |
| `--type-display`, `--type-body`, `--type-numeric` | Font stacks for headings, running text, and numbers                                                                   |
| `--shape-sm`, `--shape-md`, `--shape-lg`          | Border radii                                                                                                          |
| `--elevation-sm`, `--elevation-md`                | Shadows (or glows, in neo-noir)                                                                                       |
| `--motion-fast`, `--motion-base`, `--motion-slow` | Durations. Zeroed under `prefers-reduced-motion` (see "Motion")                                                       |
| `--motion-ease`                                   | The theme's easing curve                                                                                              |
| `--highlight-fade`                                | How long a highlight takes to fade (1200 ms). A fade of color with no movement, so reduced motion keeps it            |
| `--motion-glide`                                  | The even curve for something travelling a distance (a unit gliding to its place), where `--motion-ease` front-loads   |

The full list is the single source of truth in `apps/web/src/lib/themes.ts` (`TOKEN_CONTRACT`), with the contrast pairs every theme must pass (`CONTRAST_PAIRS`).

A derived color is worked out in the bridge from each theme's own (`DERIVED_COLORS` in `themes.ts`), so no theme defines it and it follows a theme's palette when that changes; the theme test mixes it as the browser does and checks its contrast pairs in every theme. One so far: `accent-soft-hover`, the soft tint 60% toward the surface, the unit chip's hover (the full tidy, 2026-10-15; until then a see-through `bg-surface/40`, which the token guard now rejects).

Text that should read quieter takes `--ink-muted`, never opacity: opacity drops below the contrast pairs the themes pass, and differently in each (docs/LEARNINGS.md, "Dim text with the muted ink, never with opacity"). A control that can do nothing right now is the one exception, fading as a whole at 50 % ("States").

## Tailwind bridge

`apps/web/src/styles/global.css` maps tokens into Tailwind's theme with `@theme inline`, so utilities keep the `var()` reference and re-theme at runtime:

| Utility                                                                       | Resolves to                                                                                                                                                                                                                                                                    |
| ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `bg-canvas`, `bg-surface`, `bg-surface-raised`, `bg-accent`, `bg-accent-soft` | color tokens                                                                                                                                                                                                                                                                   |
| `text-ink`, `text-ink-muted`, `text-on-accent`, `text-danger`, `text-success` | color tokens                                                                                                                                                                                                                                                                   |
| `fill-art-1`, `stroke-art-2` (and the rest of the art set)                    | art tokens, for the theme art's SVG                                                                                                                                                                                                                                            |
| `border-edge`, `border-line`, `border-accent`, `outline-focus`                | color tokens                                                                                                                                                                                                                                                                   |
| `font-display`, `font-body`, `font-numeric`                                   | type tokens; `font-numeric` also turns on tabular digits                                                                                                                                                                                                                       |
| `rounded-sm`, `rounded-md`, `rounded-lg`                                      | shape tokens                                                                                                                                                                                                                                                                   |
| `rounded-nested`, `rounded-nested-md`                                         | derived: the shell's corner minus its border and inset (see "Corners")                                                                                                                                                                                                         |
| `rounded-mark`                                                                | derived: `--shape-sm` capped at a quarter of the mark's side, a mark whose shape carries meaning (the checkbox's box), square in every theme (see "Corners")                                                                                                                   |
| `bg-accent-soft-hover`                                                        | derived: `--accent-soft` 60% toward `--surface`, the unit chip's hover (`DERIVED_COLORS`)                                                                                                                                                                                      |
| `bg-accent-hover`                                                             | derived: `--accent` 90% toward `--ink`, the primary button's hover: deeper on a light theme, brighter on a dark one, away from its label's color (`DERIVED_COLORS`)                                                                                                            |
| `shadow-sm`, `shadow-md`                                                      | elevation tokens                                                                                                                                                                                                                                                               |
| `px-frame`, `pt-frame`, `pb-frame`, `-mx-frame`                               | the page's frame, `--page-frame` (global.css, the base layer): Material's layout margin, 16 px on a compact screen and 24 from `sm`, the one named spacing token, set once per screen class and read by the page's column, its padding, the footer, and the sketchbook's bleed |
| `mt-section`                                                                  | a section's step, `--spacing-section` (global.css, the bridge): three times the frame, 48 px on a compact screen and 72 from `sm`, About's two section gaps (Sean, 2026-10-18)                                                                                                 |
| `duration-fast`, `duration-base`, `duration-slow`, `ease-standard`            | motion tokens; every `transition-*` utility already defaults to fast and the theme's easing                                                                                                                                                                                    |

Custom utilities, also in `global.css`:

| Utility                         | Use                                                                                                                                                                                                                                                                                                                                                                         |
| ------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `focus-ring-within-inset`       | Draws the focus ring inside a wrapper whose descendant has focus, for a control flush against an edge that clips (the theme menu's radio labels)                                                                                                                                                                                                                            |
| `focus-ring-inset`              | Draws a control's own focus ring inside its edge, for a control flush in a filled row or a menu's gutter (Units' handles), where the base ring's 2 px offset would spill past the row                                                                                                                                                                                       |
| `check-draw`                    | A check that draws itself in once, over `--motion-slow`, resting fully drawn, so reduced motion shows it whole ("A check that draws itself in")                                                                                                                                                                                                                             |
| `scrollbar-none`                | A row that scrolls sideways without a bar (the converter's toolbar on a touch screen, ADR 0023); its fades say where more waits                                                                                                                                                                                                                                             |
| `grid-cols-margin-box-and-side` | The converter page's three tracks from `md`: the page's margin, a rounded `max(min())` that centers the content column until an open panel needs the room (`--side-track`, set at the root by `html:has([data-side-cell])`, read by the page's main and its footer alike), the column's cap (`--container-xl`), and the side panel's own width ("A column beside the rows") |
| `side-panel-room`               | A side panel's room beside a stuck head (`SIDE_PANEL_WRAP`, TableLayout): the wrapper's child, the card, scrolls its own content below the window's height less the page's frame, `--side-max` set in line on the wrapper from the measured top, so the card's border, ring, and corners stay whole (2026-10-18)                                                            |
| `text-trim-cap`                 | A small label's box trimmed to its cap height and baseline (`text-box-trim: trim-both`, `text-box-edge: cap alphabetic`) with its own 4 px padding, under `@supports`, so the word sits centered in its pill, the pill keeping its height (the formulas' tags; "Small labels", 2026-10-18)                                                                                  |
| `mx-page`                       | The page column centered with its start on a whole pixel, where auto margins would split an odd remainder ("Lists", the scrollbar's room)                                                                                                                                                                                                                                   |

Layout and spacing use Tailwind's default scale (`p-4`, `gap-2`, `max-w-2xl`). Those are not themed; the one named spacing token is the page's frame (`--page-frame`), set per screen class in the base layer, never per theme.

## Token guard

`pnpm lint` checks every string in `apps/web/src`, which is where class lists live, and fails on a value that bypasses the tokens. The patterns are in `eslint.config.js` (`RAW_VALUES`). A new pattern is written without "/" (a selector's regex ends at the first one) and tried on a scratch file of violations and allowed look-alikes before it is trusted.

| Flagged                                                                                                                         | Use instead                                                                              |
| ------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| Raw colors: hex, `rgb()`, `hsl()`, `oklch()`, `color-mix()`                                                                     | A color token: `bg-surface`, `text-ink`, `border-line`                                   |
| Tailwind palette colors: `bg-red-500`, `text-white`                                                                             | A color token. The palette does not follow the theme                                     |
| Arbitrary values holding a length, color, time, or variable: `w-[37px]`, `bg-(--accent)`                                        | The token utility, or the spacing scale                                                  |
| Numbered durations and stock easings: `duration-150`, `ease-in-out`                                                             | `duration-fast`, `duration-base`, `duration-slow`, `ease-standard`                       |
| Radii, shadows, and fonts outside the tokens: `rounded-xl`, `rounded-full` (a pill; since 2026-10-18), `shadow-lg`, `font-mono` | `rounded-sm/md/lg`, `rounded-nested`, `shadow-sm/md`, `font-display/body/numeric`        |
| A color token made see-through: `bg-surface/40`, `border-edge/[0.5]`                                                            | A derived color in the bridge (`DERIVED_COLORS`), worked out once from every theme's own |
| A number of milliseconds in `setTimeout` or `setInterval`                                                                       | A named constant in `src/lib/timing.ts`                                                  |

Allowed: arbitrary values that name structure rather than a value (`transition-[border-color,box-shadow]`, `grid-cols-[1fr_auto_1fr]`), the spacing scale, and `var(--token)` where the gallery paints its swatches. Raw values belong in the theme files and the bridge, which are CSS and outside the guard. Artwork keeps its own: the sketches' colors in their SVG files, and what the sketchbook sets as it plays (`features/sketchbook/`: the grid's columns and gap from the lab's tuning, on the spacing scale; the art's corner, `TILE_CORNER`; the effects' depths, filters, and offsets; the particles' sizes, shapes, and paths). These pass the guard because it reads class lists; their colors are still tokens, and their times come from `SKETCHBOOK_TIMING` and `BURST_TIMING`.

**When it flags something.** Use the existing token if one fits. If none does, the need is a design decision: bring it to the owner with a recommendation (reuse a token, or add one to every theme) before building on it. Never silence the guard with a disable comment.

