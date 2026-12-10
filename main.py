#!/usr/bin/env python3
"""One-line SOL/USD call for tomorrow, written to a text file.

My read: the November core CPI release on 10 Dec 2026 comes in at
+0.3% again. Traders who bought the rebound off the recent low are
then sitting on the wrong side of a hot print, and their exits
trigger roughly $6.95M of long liquidations waiting under spot.
That selling pushes price through $60 and into the heavy $57.20
liquidation cluster, which is where I put tomorrow's low.
"""

import os
import re
import sys

CALL = (
    "SOL/USD falls to $57.20 tomorrow because core CPI at +0.3% "
    "strands bounce longs, whose forced selling cascades $6.95M "
    "through $60 to the $57.20 cluster."
)

DECIMAL = re.compile(r"\d\.\d")
PRICE = re.compile(r"\$\d+\.\d{2}")


def check(text):
    """Reject anything outside the gate: 1-160 chars, one line, one sentence."""
    if text != text.strip() or not text:
        raise ValueError("call is empty or padded with whitespace")
    if len(text) > 160:
        raise ValueError("call is %d chars; the limit is 160" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("call has to fit on a single line")
    if not text.endswith("."):
        raise ValueError("call has to end with a full stop")
    # Decimal points inside numbers like 57.20 are not sentence breaks.
    masked = DECIMAL.sub("#", text)
    if masked.count(".") != 1:
        raise ValueError("call has to be exactly one sentence")
    if not PRICE.search(text):
        raise ValueError("call has to quote an exact dollar price")
    if "tomorrow" not in text or "CPI" not in text:
        raise ValueError("call has to name the day and the CPI catalyst")
    text.encode("utf-8")
    return text


def save(text):
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        target = os.path.join(folder, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    return target


def run():
    call = check(CALL)
    path = save(call)
    print("entry ready: %d chars at %s" % (len(call), path))
    return 0


if __name__ == "__main__":
    sys.exit(run())
