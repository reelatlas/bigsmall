# Design inventory (generated)

Written from the code by the kit's `tooling/inventory.py`; never edited by hand. To bring it up to
date: `python3 -I ~/Projects/claude-kit/tooling/inventory.py --write`.

| part | level | built from | file |
|---|---|---|---|
| BackspaceIcon | atom | | apps/web/src/components/icons.tsx |
| Button | atom | | apps/web/src/components/Button.tsx |
| CalculatorIcon | atom | | apps/web/src/components/icons.tsx |
| CategoryTiles | atom | | apps/web/src/components/CategoryTiles.tsx |
| CheckIcon | atom | | apps/web/src/components/icons.tsx |
| ChevronDownIcon | atom | | apps/web/src/components/icons.tsx |
| ClearIcon | atom | | apps/web/src/components/icons.tsx |
| CloseIcon | atom | | apps/web/src/components/icons.tsx |
| CopiedIcon | atom | | apps/web/src/components/icons.tsx |
| CopyIcon | atom | | apps/web/src/components/icons.tsx |
| EraserIcon | atom | | apps/web/src/components/icons.tsx |
| FormattedNumber | atom | | apps/web/src/components/NumberText.tsx |
| GripIcon | atom | | apps/web/src/components/icons.tsx |
| KeyboardIcon | atom | | apps/web/src/components/icons.tsx |
| Keycap | atom | | apps/web/src/components/Keycap.tsx |
| LinkIcon | atom | | apps/web/src/components/icons.tsx |
| ListArrowIcon | atom | | apps/web/src/components/icons.tsx |
| MatchedText | atom | | apps/web/src/components/MatchedText.tsx |
| MoreIcon | atom | | apps/web/src/components/icons.tsx |
| NumberText | atom | | apps/web/src/components/NumberText.tsx |
| PauseIcon | atom | | apps/web/src/components/icons.tsx |
| PlayIcon | atom | | apps/web/src/components/icons.tsx |
| RedoIcon | atom | | apps/web/src/components/icons.tsx |
| RulerIcon | atom | | apps/web/src/components/icons.tsx |
| SegmentedControl | atom | | apps/web/src/components/SegmentedControl.tsx |
| SegmentedToggles | atom | | apps/web/src/components/SegmentedControl.tsx |
| SiteFooter | atom | | apps/web/src/components/SiteFooter.astro |
| SketchSprite | atom | | apps/web/src/features/sketchbook/SketchSprite.astro |
| Tabs | atom | | apps/web/src/components/Tabs.tsx |
| ThemeArt | atom | | apps/web/src/components/ThemeArt.astro |
| ToolbarDivider | atom | | apps/web/src/components/ToolbarDivider.tsx |
| UndoIcon | atom | | apps/web/src/components/icons.tsx |
| Calculator | molecule | BackspaceIcon, Button, CloseIcon | apps/web/src/components/Calculator.tsx |
| CategoryMenu | molecule | ChevronDownIcon | apps/web/src/components/CategoryMenu.tsx |
| Checkbox | molecule | CheckIcon | apps/web/src/components/Checkbox.tsx |
| Feedback | molecule | Button, SegmentedControl | apps/web/src/features/feedback/Feedback.tsx |
| FlipButton | molecule | Button | apps/web/src/features/sketchbook/FlipButton.tsx |
| FormulasTools | molecule | Button, ChevronDownIcon, CopiedIcon, CopyIcon | apps/web/src/features/formulas/FormulasTools.tsx |
| MoreMenu | molecule | Button, MoreIcon | apps/web/src/components/MoreMenu.tsx |
| SendButton | molecule | Button, CopiedIcon | apps/web/src/components/Calculator.tsx |
| ShortcutsHelp | molecule | Button, KeyboardIcon, Keycap | apps/web/src/components/ShortcutsHelp.astro |
| SidePanel | molecule | Button, CloseIcon | apps/web/src/components/SidePanel.tsx |
| ThemePicker | molecule | ChevronDownIcon | apps/web/src/components/ThemePicker.astro |
| UnitChip | molecule | ChevronDownIcon, CloseIcon | apps/web/src/components/UnitChip.tsx |
| UnitMatches | molecule | Button, MatchedText | apps/web/src/components/UnitMatches.tsx |
| Wordmark | molecule | ThemeArt | apps/web/src/components/Wordmark.astro |
| ConversionTable | organism | Button, Checkbox, ChevronDownIcon, CopiedIcon, FormattedNumber, TriCheckbox | apps/web/src/components/ConversionTable.tsx |
| Converter | organism | Button, Calculator, CalculatorIcon, CopiedIcon, DisplayPanel, EraserIcon, LinkIcon, ListArrowIcon, NumberText, RedoIcon, RulerIcon, SendButton, TableLayout, UndoIcon, UnitsPanel | apps/web/src/features/converter/Converter.tsx |
| DisplayPanel | organism | SidePanel | apps/web/src/features/converter/SettingsPanels.tsx |
| Formulas | organism | ChevronDownIcon, FormulasTools | apps/web/src/features/formulas/Formulas.astro |
| HeaderMenus | organism | ShortcutsHelp, ThemePicker | apps/web/src/components/HeaderMenus.astro |
| PageHeader | organism | HeaderMenus, Wordmark | apps/web/src/components/PageHeader.astro |
| Sketchbook | organism | Button, FlipButton, PauseIcon, PlayIcon | apps/web/src/features/sketchbook/Sketchbook.tsx |
| SystemRows | organism | Button, GripIcon, TriCheckbox | apps/web/src/features/converter/SystemRows.tsx |
| TriCheckbox | organism | Checkbox | apps/web/src/components/TriCheckbox.tsx |
| UnitsPanel | organism | SidePanel, SystemRows | apps/web/src/features/converter/SettingsPanels.tsx |
| ValueField | organism | Button, ClearIcon, NumberText, UnitChip | apps/web/src/components/ValueField.tsx |
| Base | template | SiteFooter | apps/web/src/layouts/Base.astro |
| TableLayout | template | Button, CategoryMenu, CategoryTiles, MoreMenu, ToolbarDivider, UnitMatches, ValueField | apps/web/src/features/converter/TableLayout.tsx |
| 404 | page | Base, PageHeader | apps/web/src/pages/404.astro |
| about | page | Base, Feedback, Formulas, PageHeader, Sketchbook, SketchSprite, Tabs | apps/web/src/pages/about.astro |
| index | page | Base, Converter, PageHeader | apps/web/src/pages/index.astro |

62 parts: 32 atoms, 14 molecules, 11 organisms, 2 templates, 3 pages, 0 unsure.
Tokens: apps/web/src/styles/global.css (44 named values), apps/web/src/styles/themes/daylight.css (30 named values), apps/web/src/styles/themes/midnight.css (30 named values), apps/web/src/styles/themes/sakura.css (30 named values), apps/web/src/styles/themes/neo-noir.css (30 named values), apps/web/src/styles/themes/hardhat.css (30 named values), apps/web/src/styles/themes/theorem.css (30 named values), apps/web/src/lib/themes.ts (11 named values).

## Foundations

| role | tokens | names |
|---|---|---|
| color | 34 | --accent, --accent-soft, --art-1, --art-2, --art-3, --canvas, --color-accent, --color-accent-hover, --color-accent-soft, --color-accent-soft-hover, --color-art-1, --color-art-2, ... and 22 more |
| type | 7 | --font-body, --font-display, --font-numeric, --font-numeric--font-feature-settings, --type-body, --type-display, --type-numeric |
| spacing | 2 | --spacing-frame, --spacing-section |
| size | 4 | --shape-lg, --shape-md, --shape-sm, --side-track |
| radius | 6 | --radius-lg, --radius-mark, --radius-md, --radius-nested, --radius-nested-md, --radius-sm |
| shadow | 4 | --elevation-md, --elevation-sm, --shadow-md, --shadow-sm |
| motion | 12 | --default-transition-duration, --default-transition-timing-function, --ease-standard, --highlight-fade, --motion-base, --motion-ease, --motion-fast, --motion-glide, --motion-slow, --transition-duration-base, --transition-duration-fast, --transition-duration-slow |
| other | 1 | --page-frame |

No named text styles: no rule sets a font size.

Named by `tokens:` and not read: apps/web/src/lib/themes.ts (no token read: a form this script does not know, or none in a block it reads).
