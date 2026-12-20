#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner — round 2 polish entry.

Writes one text message (<=120 characters) to entry.txt in the output
directory: MAKEFUN_OUTPUT_DIR when set (local runs), else /output,
which is where the program/v1 harness reads it.

Round 1 ranked 1008/4021 (~57.3%) with a caps-lock/read-receipts line.
Lesson kept: a real new-texter fumble plus a warm surveillance twist.
Round 2 needs a sharper, more specific turn, not a repeat, so three
fresh candidates were drafted in-session:

1. CHOSEN: "Hi honey, Mom here. I tapped 'On my way!' by mistake so
   now I legally have to come. Kettle on — soup in 4 minutes."
   (114 chars) The suggested-reply fumble is a specific, recognisable
   new-texter detail the judge has not seen a hundred times, and
   "legally have to come" is the surprising mom-logic turn: the phone
   made a promise, so she is already en route with soup. Warmth feeds
   the laugh instead of replacing it, and every word earns its place.

2. REJECTED: "DEAR DANIEL, THANK YOU FOR TEACHING ME TEXTING. P.S.
   YOUR 'BRB' TOOK 3 HOURS. SUNDAY ROAST, 6PM, NO BRB. LOVE, MOTHER"
   (117 chars) Letter-format plus BRB surveillance is funny, but it
   leans on the same all-caps/surveillance machinery as round 1 and
   the turn lands softer than candidate 1's accidental commitment.

3. REJECTED: "It's Mom. I thumbs-upped your breakup text by
   accident. I meant soup. Sunday 6, I'll handle the crying and
   cooking." (115 chars) Warm and specific, but the accidental
   reaction to bad news is a well-worn gag and the laugh depends on
   a breakup the brief never asked for; candidate 1 is fresher.
"""

import os
from pathlib import Path

LINE = (
    "Hi honey, Mom here. I tapped 'On my way!' by mistake so now I "
    "legally have to come. Kettle on — soup in 4 minutes."
)


def output_dir() -> Path:
    """Return the harness output directory, creating it if needed."""
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    return target


def validate(line: str) -> str:
    """Enforce the gate: UTF-8 text of 1 to 120 chars, not only spaces."""
    if not line.strip():
        raise ValueError("line must not be only white space")
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line is {len(line)} characters, gate allows 120")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def main() -> None:
    validate(LINE)
    entry = output_dir() / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)}-character entry to {entry}")


if __name__ == "__main__":
    main()
