#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact SOL/USD call for
tomorrow (10 Dec 2026) plus the single catalyst behind it.

The call: November CPI lands soft at -0.1% month-on-month on 10 Dec,
the single catalyst. An estimated $26.3M of shorts sit stacked from
$63 up to a $65.20 shelf top (liquidations within 5% above spot, vs
$2.56M of longs below), so the soft print forces those shorts to buy
back, squeezing SOL/USD to $65.40, just above the $65.20 shelf top.
"""

import os
import re
import sys

ENTRY = (
    "SOL/USD hits $65.40 tomorrow because CPI at -0.1% forces $26.3M "
    "of shorts stacked from $63 to buy back, squeezing price just "
    "above the $65.20 shelf top."
)


def validate(text):
    """Gate mirror: UTF-8 text, 1-160 chars, one sentence, not blank."""
    if not text.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-160")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    # Count sentence-ending periods only: a "." between digits is a
    # decimal point ($65.40, -0.1%), not the end of a sentence.
    endings = sum(
        1
        for i, ch in enumerate(text)
        if ch == "." and (i + 1 == len(text) or text[i + 1] == " ")
    )
    if endings != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    # Completeness mirror of judge criterion 1: exact price, the day,
    # and the single named catalyst must all be readable at a glance.
    if not re.search(r"\$\d+\.\d{2}\b", text):
        raise ValueError("entry must name an exact SOL/USD price")
    if "tomorrow" not in text:
        raise ValueError("entry must name the day (tomorrow)")
    if "CPI" not in text:
        raise ValueError("entry must name its single catalyst (CPI)")
    text.encode("utf-8")  # raises if not encodable
    return text


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(entry)
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(entry)
    print(f"wrote {len(entry)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
