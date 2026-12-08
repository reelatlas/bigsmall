# Design system, the long form: the component rules

Moved word for word from `docs/DESIGN-SYSTEM.md` on 2026-12-08 (claude-kit R30), when that doc went back to rules and
reasons under its size rule (kit frontend F108). It holds "Component rules", the thirteen as first written, with the note on native elements and a label tied by `htmlFor`.

The rule is the one in `docs/DESIGN-SYSTEM.md`; this is its long form as written up to that day: each case, each
measurement, what was tried and when. Read by search, by a section's name or a bold lead. A value written here is
what was true the day it was written: the code is the source (`apps/web/src/lib/themes.ts`, the theme files,
`apps/web/src/styles/global.css`, `apps/web/src/lib/recipes.ts`, `apps/web/src/lib/timing.ts`), and a disagreement
is this part being old, not a bug. "Above" and "below" in the text are as the sections stood in the one doc;
`docs/DESIGN-SYSTEM.md` ▸ "Where each section went" maps every old heading to its part. What is learned later is added at
the end of the part it belongs to, under a heading that starts with its day.

<!-- word for word below this line: docs/DESIGN-SYSTEM.md at 97c7e35, lines 99-120 -->
## Component rules

Every component in `apps/web/src/components/`:

1. Uses tokens only: no hex, rgb, px radii, or literal durations, and no arbitrary-value utilities where a token utility exists (`duration-fast`, not `duration-[var(--motion-fast)]`).
2. Is keyboard-operable with a visible focus indicator (see "Focus"). A browser test tabs through the page and fails on any stop without one.
3. Has an accessible name: visible label, `aria-label`, or `aria-labelledby`.
4. Has a touch target of at least 44 × 44 CSS px (`min-h-11`, `size-11`, `w-11`), per WCAG 2.5.8 best practice; a control drawn smaller for a mouse keeps the 44 px for a touch screen alone (`pointer-coarse:min-h-11`, the segmented control; Sean, 2026-10-18).
5. Works at 320 px wide and 400 % zoom without horizontal scrolling. Anything added to a row that shares space (the header, the toolbar) is checked at 320 px before it is done, and at small sizes it gives way (a word that becomes screen-reader-only, a row that stacks) rather than shrinking targets. Form controls in a narrow column take `w-full min-w-0`, and code shown on a page wraps (`whitespace-pre-wrap wrap-break-word`) rather than scrolls.
6. Respects reduced motion by using the motion tokens.
7. Appears in `/dev/gallery` in the variants and states that ship, so every theme can be checked against it.
8. Passes the Playwright axe suite on desktop and mobile.
9. Takes what it branches on as a prop, never as children: Astro hands a TSX component its children as rendered markup (`<Keycap label="Mod" />`).
10. Writes ARIA roles, handlers, and `aria-*` attributes out on the element, never through a spread, so jsx-a11y can check them. A jsx-a11y rule that does not fit a sound pattern (click-only rows under `aria-activedescendant`) is disabled on that element alone, with the reason; the token guard is never disabled.
11. Gives a labelled container a role that takes a name (`role="group"`): `aria-label` on a plain `div` names nothing.
12. If it owns keys, moves focus into itself when it opens, onto the control Enter should press, returns focus to its trigger when it closes, and answers its keys only while focus is inside (WCAG 2.1.4), as the calculator does.
13. Sets no margin on its own outer edge: whoever places it spaces it (`TableLayout`'s `TABLE_ROWS_CELL` and `TABLE_SIDE_CELL`), so the same component sits right in any layout and in the gallery. A divider's own spacing is part of what it is (`ToolbarDivider`).

Prefer native elements when they are good enough (`<button>`, radios, `<dialog>`). The converter's box is the one hand-built composite control, on the WAI-ARIA combobox pattern (ADR 0006), its popup the table's place, a grid or a listbox (ADR 0012). A new composite starts from that pattern and the axe suite, and brings in a library only for a measured need recorded in an ADR.

- A control inside a label but rendered by a child component is tied to the label with `htmlFor` and the control's `id` (`useId` plus a row key), since jsx-a11y reads the label's children as written (2026-10-10).

