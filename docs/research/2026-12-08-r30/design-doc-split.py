#!/usr/bin/env python3
"""The split of docs/DESIGN-SYSTEM.md (claude-kit R30, 2026-12-08), and its proof.

  python3 -I docs/research/2026-12-08-r30/design-doc-split.py write   # one time: writes docs/DESIGN-SYSTEM/<part>.md
  python3 -I docs/research/2026-12-08-r30/design-doc-split.py prove   # any time: exits 1 unless nothing was lost

Lifted from konomi's script of the same name and day (its docs/proposals/2026-12-08-r30/), the table of parts and
the header's words changed for this repo. The old doc is read from git at BASE, never from the tree. `prove` holds
three things:
  1. PARTS' line ranges cover lines 2..N of the old doc, each line once, none left out;
  2. each part's body (everything after its marker line) is byte for byte those lines, in the old order;
  3. line 1 of the old doc (its title) is line 1 of the new docs/DESIGN-SYSTEM.md.
So every line of the old doc stands in the new doc or in a part.
"""
import os
import subprocess
import sys

BASE = "97c7e35"                     # the last commit that holds the doc whole
DOC = "docs/DESIGN-SYSTEM.md"
FOLDER = "docs/DESIGN-SYSTEM"
MARK = "<!-- word for word below this line: {doc} at {base}, lines {spans} -->"

# part -> (title, what it holds, [(first, last)] in the old doc's lines, 1-based, inclusive)
PARTS = {
    "tokens-and-guard": ("tokens, the bridge and the guard", "the doc's opening lines, \"Token layers\", \"Semantic tokens\" (each token's role, the derived colors, muted ink over opacity), \"Tailwind bridge\" (every utility and what it resolves to, the house utilities) and \"Token guard\" (what it flags, what it allows, what to do when it flags)", [(2, 98)]),
    "component-rules": ("the component rules", "\"Component rules\", the thirteen as first written, with the note on native elements and a label tied by `htmlFor`", [(99, 120)]),
    "recipes-edges-focus-states": ("recipes, edges, focus and states", "the head of \"Patterns\" and its first four: \"Recipes\" (every recipe by name), \"Edges and borders\", \"Focus\", \"States\"", [(121, 164)]),
    "motion-and-corners": ("motion and corners", "\"Motion\" (the wordmark and the sketchbook at play, the Flip button, type that steps to fit, the check that draws itself in, the glide and the flash, reduced motion) and \"Corners\"", [(165, 187)]),
    "responsive-layout": ("responsive layout", "\"Responsive layout\": deciding by the box, the content column and the converter's three tracks, the page's frame and the section step, the toolbar's row, columns that give way, a cell that reacts to its column, with each measurement and each trial as it was taken", [(188, 206)]),
    "shells-and-fields": ("fluid shells and fields", "\"Fluid shells\" (the placeholder, the shell, a menu, the top layer, what closes one) and \"Fields\" (the box's row, its text layer, the size steps, the pills, the chip, the clear)", [(207, 236)]),
    "lists": ("lists", "\"Lists\": the cursor's lists, the copied check, the scrollbar's room, stuck layers, the table's sections and sizer, values on the decimal point, the matches", [(237, 252)]),
    "toolbar-settings-panels": ("the toolbar, settings, side panels and the calculator", "\"Icon buttons and the toolbar\" (the toolbar's keys and its one row, tabs, slots, spacing by what shows, small labels), \"Settings\", \"Side panels\" and \"Calculator\"", [(253, 290)]),
    "links-cursors-copy": ("links, cursors and copy", "\"Links\", \"Cursors\" and \"Copy\"", [(291, 308)]),
    "inventory": ("the inventory as kept by hand", "\"Inventory\": the table of 26 components kept by hand until 2026-12-08, each row with its notes (props, variants, what it draws and why), and the note on static rendering and on where `TableLayout` lives. The list of parts is now written from the code (`docs/DESIGN-INVENTORY.md`); these notes are not in it", [(309, 341)]),
    "gallery-labs-brand-sketchbook": ("the gallery, the labs, the brand assets and the sketchbook", "\"The gallery\" (every sample it holds), \"Tuning labs\" (the roster of dev pages, each with its reason and its retirement, and how a lab is built), \"Brand assets\", \"The sketchbook\" and \"Adding a component\" as it read", [(342, 400)]),
}


def old_lines() -> list[str]:
    raw = subprocess.run(["git", "show", f"{BASE}:{DOC}"], check=True, capture_output=True).stdout.decode("utf-8")
    assert raw.endswith("\n")
    return raw[:-1].split("\n")


def spans_text(spans) -> str:
    return ", ".join(f"{a}-{b}" for a, b in spans)


def body(lines, spans) -> str:
    return "".join(line + "\n" for a, b in spans for line in lines[a - 1:b])


def header(name, title, holds, spans) -> str:
    return (
        f"# Design system, the long form: {title}\n\n"
        f"Moved word for word from `{DOC}` on 2026-12-08 (claude-kit R30), when that doc went back to rules and\n"
        f"reasons under its size rule (kit frontend F108). It holds {holds}.\n\n"
        f"The rule is the one in `{DOC}`; this is its long form as written up to that day: each case, each\n"
        f"measurement, what was tried and when. Read by search, by a section's name or a bold lead. A value written here is\n"
        f"what was true the day it was written: the code is the source (`apps/web/src/lib/themes.ts`, the theme files,\n"
        f"`apps/web/src/styles/global.css`, `apps/web/src/lib/recipes.ts`, `apps/web/src/lib/timing.ts`), and a disagreement\n"
        f"is this part being old, not a bug. \"Above\" and \"below\" in the text are as the sections stood in the one doc;\n"
        f"`{DOC}` ▸ \"Where each section went\" maps every old heading to its part. What is learned later is added at\n"
        f"the end of the part it belongs to, under a heading that starts with its day.\n\n"
        + MARK.format(doc=DOC, base=BASE, spans=spans_text(spans)) + "\n"
    )


def write() -> int:
    lines = old_lines()
    os.makedirs(FOLDER, exist_ok=True)
    for name, (title, holds, spans) in PARTS.items():
        path = os.path.join(FOLDER, name + ".md")
        if os.path.exists(path):
            print(f"refused: {path} exists (the split is written once; new history is added by hand)")
            return 1
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(header(name, title, holds, spans) + body(lines, spans))
        print(f"wrote {path}")
    return 0


def prove() -> int:
    lines = old_lines()
    n = len(lines)
    bad = []
    seen = [0] * (n + 1)
    for name, (_, _, spans) in PARTS.items():
        for a, b in spans:
            for i in range(a, b + 1):
                seen[i] += 1
    missing = [i for i in range(2, n + 1) if seen[i] == 0]
    twice = [i for i in range(1, n + 1) if seen[i] > 1]
    if missing:
        bad.append(f"lines in no part: {missing[:10]} ({len(missing)})")
    if twice:
        bad.append(f"lines in two parts: {twice[:10]} ({len(twice)})")
    if seen[1]:
        bad.append("line 1 is the new doc's, not a part's")
    held = 0
    for name, (_, _, spans) in PARTS.items():
        path = os.path.join(FOLDER, name + ".md")
        try:
            text = open(path, encoding="utf-8", newline="").read()
        except OSError as e:
            bad.append(f"{path}: {e}")
            continue
        mark = MARK.format(doc=DOC, base=BASE, spans=spans_text(spans)) + "\n"
        at = text.find(mark)
        if at < 0:
            bad.append(f"{path}: its marker line is gone or changed")
            continue
        want = body(lines, spans)
        got = text[at + len(mark):]
        if not got.startswith(want):                  # history added after the moved text is allowed; the moved text is not touched
            bad.append(f"{path}: the moved text is not byte for byte lines {spans_text(spans)}")
            continue
        held += sum(b - a + 1 for a, b in spans)
    try:
        first = open(DOC, encoding="utf-8").readline().rstrip("\n")
    except OSError as e:
        first = None
        bad.append(f"{DOC}: {e}")
    if first is not None and first != lines[0]:
        bad.append(f"{DOC}: its first line is not the old doc's title")
    else:
        held += 1
    old_bytes = sum(len(line.encode("utf-8")) + 1 for line in lines)
    print(f"old doc at {BASE}: {n} lines, {old_bytes:,} bytes")
    print(f"held word for word: {held} of {n} lines ({held - 1} in {len(PARTS)} parts, 1 in {DOC})")
    for b in bad:
        print("FAIL", b)
    print("ok" if not bad and held == n else "NOT PROVEN")
    return 0 if not bad and held == n else 1


if __name__ == "__main__":
    os.chdir(subprocess.run(["git", "rev-parse", "--show-toplevel"], check=True, capture_output=True).stdout.decode().strip())
    sys.exit({"write": write, "prove": prove}.get(sys.argv[1] if len(sys.argv) > 1 else "", lambda: (print(__doc__), 2)[1])())
