#!/usr/bin/env python3
"""Proves BS5's exceptions moved word for word (claude-kit R30, my call 6, 2026-12-08).

Run from the repo's root: `python3 -I docs/research/2026-12-08-r30/bs5-move.py`.

It reads `CLAUDE.md` and `docs/ARCHITECTURE.md` from git at the commit before the move (BASE) and
at HEAD, and holds four things:

1. the moved text is in the architecture doc once, byte for byte;
2. it was not there before the move;
3. it is no longer in `CLAUDE.md`;
4. `CLAUDE.md` differs from its old self by that text alone, the pointer standing where it stood,
   and the architecture doc by its one new bullet alone.

What it does not prove: that the pointer's words are the right ones, or that a reader finds the
bullet under "Conventions". Those were read by eye.
"""

import subprocess
import sys

BASE = "c48d57f"
RULES = "CLAUDE.md"
HOME = "docs/ARCHITECTURE.md"
FIRST = "Exceptions: the header menus"
AFTER = " _Applies when a page or an interactive part is built._"
POINTER = 'Exceptions: `docs/ARCHITECTURE.md` ▸ "Conventions".'
LEAD = (
    "- BS5's exceptions (`CLAUDE.md`, TSX for interaction, Astro for structure), "
    "moved here from the rule word for word on 2026-12-08. "
)


def at(commit: str, path: str) -> str:
    out = subprocess.run(
        ["git", "show", f"{commit}:{path}"], check=True, capture_output=True
    )
    return out.stdout.decode("utf-8")


def main() -> int:
    old_rules, old_home = at(BASE, RULES), at(BASE, HOME)
    new_rules, new_home = at("HEAD", RULES), at("HEAD", HOME)
    moved = old_rules[old_rules.index(FIRST) : old_rules.index(AFTER)]

    held = [
        ("in the architecture doc once, byte for byte", new_home.count(moved) == 1),
        ("not in the architecture doc before the move", old_home.count(moved) == 0),
        ("no longer in CLAUDE.md", new_rules.count(moved) == 0),
        (
            "CLAUDE.md is its old self with the pointer where the text stood",
            new_rules == old_rules.replace(moved, POINTER, 1),
        ),
        (
            "the architecture doc is its old self plus the one bullet",
            new_home.replace(LEAD + moved + "\n", "", 1) == old_home,
        ),
    ]
    for what, ok in held:
        print(("ok    " if ok else "FAIL  ") + what)
    size = len(moved.encode("utf-8"))
    print(
        f"moved: {size} bytes, {len(moved.splitlines())} line; CLAUDE.md "
        f"{len(old_rules.encode('utf-8')):,} to {len(new_rules.encode('utf-8')):,} bytes"
    )
    return 0 if all(ok for _, ok in held) else 1


if __name__ == "__main__":
    sys.exit(main())
