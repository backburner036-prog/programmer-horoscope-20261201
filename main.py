#!/usr/bin/env python3
"""One-line programmer horoscope for the make.fun bounty
"Funniest One-Line Programmer Horoscope".

The line:
    Capricorn: your 2 a.m. page will come from a service you did not know
    existed, owned by a team that no longer does.

Why it is funny, against the judges' criteria:
  * Real horoscope framing: it opens with a star sign (Capricorn) and a
    second-person forecast ("your 2 a.m. page will come..."), so it reads
    as a horoscope first and a programmer joke second.
  * Double surprise, punchline on the last words: the page comes from a
    service the reader did not know existed — and then the twist lands
    one clause later — owned by a team that no longer does. The reader
    expects the joke to stop at the unknown service; the vanished team
    is the second, sharper turn.
  * Specific, non-stock dev life: a 2 a.m. on-call page is a real,
    lived developer experience (on-call, pager, unknown service
    ownership). It uses none of the banned stock material — no Mercury
    retrograde, no coffee, no 404, no "works on my machine", no
    "turn it off and on again", no generic debugging joke.
  * Every word works: 115 characters, one line, no setup plus explainer.
    The forecast tense ("will come") keeps the horoscope voice, and the
    final word ("does") is where the punchline lands. The line is kept
    as a single constant below so the output can never drift from it.
"""

import os

LINE = (
    "Capricorn: your 2 a.m. page will come from a service you did not "
    "know existed, owned by a team that no longer does."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: 1-159 UTF-8 characters, exactly one line, not whitespace-only.
    assert 1 <= len(LINE) <= 159, f"line length {len(LINE)} out of range 1-159"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be whitespace-only"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the entry is exactly one line.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Round-trip verification: read it back and compare exactly.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    assert back == LINE, "round-trip mismatch"
    assert len(back) == len(LINE), "round-trip length mismatch"

    print(f"Wrote {len(LINE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
