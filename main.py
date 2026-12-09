#!/usr/bin/env python3
"""Best Excuse Wins — one-line excuse for missing a deadline.

Writes a single excuse sentence to /output/entry.txt. The line is fixed
text: the program takes no input, makes no network call and uses only the
Python standard library, so every run writes byte-identical output.

The line: the report was done, the upload bar was at 99%, and the bar,
like me, decided it had done enough for one day.
"""

import os

LINE = (
    "The report was done, the upload bar was at 99%, and the bar, "
    "like me, decided it had done enough for one day."
)
OUT = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(OUT, encoding="utf-8") as f:
        text = f.read()
    assert text == LINE, "round-trip mismatch"
    assert text == text.strip(), "entry has leading or trailing whitespace"
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must end as a complete sentence"
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    print(f"Wrote {len(text)} characters to {OUT}")


if __name__ == "__main__":
    main()
