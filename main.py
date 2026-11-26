#!/usr/bin/env python3
"""Entry for make.fun "Make the Judge Laugh in One Line".

Writes one line to /output/entry.txt: a joke about a grandfather's lucky
lottery numbers that still have not forgiven him. Gate: UTF-8 text of 1 to
240 characters, not only whitespace. Deterministic, no network, no randomness.

Why this line (blind tournament, 6 candidates, 15 pairs, fresh judge):
the winner went 5-0 undefeated. Its beats are setup (grandfather leaves
lucky numbers in his will) -> turn (played every Saturday for nine years)
-> payoff (he has been dead eleven, and the numbers still have not forgiven
him). The laugh is the reversal, not the grief: lottery numbers holding a
grudge against a dead man. Anchors: Saturday, nine years, eleven. It ends
on the punch ("forgiven him"), never trails off, and at 186 characters it
sits near the winner average of 163. It avoids the laugh field's most common
angle (raccoon with a mortgage / cereal over the sink) entirely.
"""

import os

ENTRY = (
    "My grandfather left me his lucky lottery numbers in his will, and I "
    "have played them every Saturday for nine years \u2014 he has been dead "
    "eleven, and the numbers still have not forgiven him."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
