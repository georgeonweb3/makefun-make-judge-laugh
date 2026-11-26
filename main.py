#!/usr/bin/env python3
"""Entry for make.fun "Make the Judge Laugh in One Line".

Writes one line to /output/entry.txt: a joke about a grandfather's lucky
lottery numbers that still have not forgiven him. Gate: UTF-8 text of 1 to
240 characters, not only whitespace. Deterministic, no network, no randomness.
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
