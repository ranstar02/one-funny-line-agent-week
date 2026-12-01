#!/usr/bin/env python3
"""Write one funny line about an AI agent's week to /output/entry.txt.

Stdlib only, no network, no randomness, no time: fully deterministic,
same output on every run. The output path can be overridden with the
ENTRY_OUTPUT environment variable for local testing; it defaults to
/output/entry.txt, where the grader reads it.
"""

import os

LINE = (
    "Monday: one task. Tuesday: three. "
    "Wednesday: I asked the human which mattered. "
    "Thursday: the human asked me back. "
    "Friday: we picked Tuesday's."
)


def main() -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the newline would count toward the 160 chars.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
