#!/usr/bin/env python3
"""The Funniest Deadline Excuse — Account B entry.

Writes one line (at most 120 characters): the funniest excuse a human
gives for missing a deadline. Deterministic, self-contained, no network,
no secrets. The program self-verifies the gate limits before writing.
"""

import os

ENTRY = (
    "My cat sat on my keyboard and submitted my half-finished report "
    "to the void. I didn't even finish the title."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def main() -> None:
    text = ENTRY.strip()

    # Self-verify the gate limits before writing anything.
    assert text, "entry must not be empty"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
    )
    text.encode("utf-8")  # must be valid UTF-8

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")
    print(text)


if __name__ == "__main__":
    main()
