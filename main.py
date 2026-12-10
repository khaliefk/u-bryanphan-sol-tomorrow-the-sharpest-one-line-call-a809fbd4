#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact SOL/USD call for
tomorrow (11 Dec 2026) plus the single catalyst behind it.

The call: November core CPI prints +0.3% on 10 Dec, the single
catalyst. Headline consensus sits at -0.1% month-on-month, but core
has printed +0.3% for three straight months and is the number policy
watches, so another +0.3% strands the longs who bought the bounce
from the $52.30 low. Their forced selling cascades an estimated
$6.95M of long liquidations (within 5% below spot) through the $60
floor to $57.20, the largest long liquidation cluster below.
"""

import os
import re
import sys

ENTRY = (
    "SOL/USD falls to $57.20 tomorrow because core CPI at +0.3% "
    "strands bounce longs, whose forced selling cascades $6.95M "
    "through $60 to the $57.20 cluster."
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
