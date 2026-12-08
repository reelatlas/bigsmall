# Design system, the long form: links, cursors and copy

Moved word for word from `docs/DESIGN-SYSTEM.md` on 2026-12-08 (claude-kit R30), when that doc went back to rules and
reasons under its size rule (kit frontend F108). It holds "Links", "Cursors" and "Copy".

The rule is the one in `docs/DESIGN-SYSTEM.md`; this is its long form as written up to that day: each case, each
measurement, what was tried and when. Read by search, by a section's name or a bold lead. A value written here is
what was true the day it was written: the code is the source (`apps/web/src/lib/themes.ts`, the theme files,
`apps/web/src/styles/global.css`, `apps/web/src/lib/recipes.ts`, `apps/web/src/lib/timing.ts`), and a disagreement
is this part being old, not a bug. "Above" and "below" in the text are as the sections stood in the one doc;
`docs/DESIGN-SYSTEM.md` ▸ "Where each section went" maps every old heading to its part. What is learned later is added at
the end of the part it belongs to, under a heading that starts with its day.

<!-- word for word below this line: docs/DESIGN-SYSTEM.md at 97c7e35, lines 291-308 -->
### Links

- A link is ink in the medium weight, underlined in the accent (`font-medium underline decoration-accent decoration-2 underline-offset-4`), and at least 44 px tall when it stands on its own line (`inline-flex min-h-11 items-center`): the `LINK` recipe. The accent passes 3:1 against the page in every theme, enough for an underline, but not the 4.5:1 text needs, so the words stay ink. The one today is the not-found page's way back.
- A link inside a muted sentence (`INLINE_LINK`): at rest the sentence's own muted ink and no underline, so the line reads as plain text, and on hover or focus a link's ink and accent underline, faded in, the footer's quiet link's look without its 44 px box (Sean, 2026-10-18, after a version with the names in the ink: the names are a courtesy for whoever wants to check them, not a way anywhere, so WCAG 1.4.1's mark at rest is set aside here, his call); its target is the line's (WCAG 2.5.8's inline exception). The privacy line's two names.
- A quiet link, `QUIET_LINK`, is out of the way until wanted (the footer's, Sean, 2026-10-15): the muted ink without an underline at rest, and on hover or keyboard focus the ink and the accent underline, faded in on the motion tokens. It stands alone, so no text around it needs telling apart from it (WCAG 1.4.1), and the muted ink passes 4.5:1 on the page in every theme. Its size is the small step, 14 px (`text-sm`, in the recipe itself, so no caller sets it): smaller would trade legibility on a phone for little. Its 44 px target is padding its negative margins take back (`py-3 -my-3`, as the name's link home does), so the link takes a line's room and sits on the page's frame as About's privacy line does (Sean, 2026-10-18).

### Cursors

Every control that answers a click shows the hand, and a disabled one the arrow: one rule throughout (Sean, 2026-10-18). The web's practice (Material, Bootstrap's reboot, GitHub's Primer) gives the hand to everything clickable where the platforms give it to links alone; what every guide agrees on is consistency, and the site had neither, since Tailwind v4 leaves a button on the browser's arrow while the rows and segments carried `cursor-pointer`. So one base rule in `global.css` gives `button`, `[role=button]`, `[role=tab]`, and `summary` the hand, a link has it from the browser, and a row or label that acts as a control keeps `cursor-pointer` in its recipe (`CURSOR_ROW`, `OPTION_BASE`, the segmented control's target); `:disabled` and `aria-disabled` take `cursor: default`, never `not-allowed`, and the drag handles the grab hand. A smoke test reads every control's computed cursor on every page.

### Copy

- **Sentence case** for every label, button, heading, message, and theme name: "Clear all", "Neo-noir", "Copy value". The only capitals inside a phrase are proper names.
- **Units follow the standards, not the sentence-case rule.** Symbols are case-sensitive and never altered: mL, kB, °F, km/h. Unit names are lowercase, including ones named after people (kelvin, newton), except "Celsius" and "Fahrenheit", which the SI Brochure and NIST write capitalized. Chips and rows show the plural name ("milliliters") next to the symbol.
- **Category names** are single capitalized words as labels: Length, Weight, Volume; a name of two words capitalizes the first alone (Fuel economy).
- **Short and plain.** No exclamation marks, with one approved exception, the feedback form's "Thank you for your feedback!" (Sean, 2026-10-18); no jargon in user-facing text. Error and empty-state text says what to try next.
- **Digit groups never break.** Where text may wrap, digits are grouped with U+202F, the narrow no-break space (the wordmark's lists write `_` for it), and a unit test rejects a plain space between two digits.

