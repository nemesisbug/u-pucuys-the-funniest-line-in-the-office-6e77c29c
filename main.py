#!/usr/bin/env python3
"""The Funniest Line in the Office — entry program.

Writes one sentence, an office joke, to /output/entry.txt.

The joke: a badge that opens every door except the one that matters.
Recognition (every office worker has lived the badge ritual) with the
turn landing on the last words — the salary room.
"""

import os

LINE = (
    "My access badge opens every door in the building except the one "
    "to the room where they decide my salary."
)


def main():
    # Gate, same as the sealed scorer: UTF-8 text, 1-200 chars, not
    # only whitespace. Fail loudly here instead of shipping a dead entry.
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars, gate is 1-200"
    assert LINE.strip(), "entry is whitespace only"
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
