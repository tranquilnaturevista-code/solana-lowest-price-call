#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes one exact SOL low-price call, with its reason, to
/output/entry.txt (or $OUTPUT_DIR/entry.txt).

The call is deliberately a single number with no range or hedge:
lower highs and faded bounces after a steep weekly slide point to
one more liquidation sweep under the recent low before a real bid
returns.
"""

import os
import re
import sys

ENTRY = (
    "$57.84 - Lower highs and faded bounces after a steep weekly "
    "slide: the next liquidation sweep undercuts the recent low "
    "before any real bid returns."
)


def main():
    text = ENTRY
    # Gate checks: one line, 1-180 characters, exactly one price number.
    if "\n" in text or not 1 <= len(text) <= 180:
        print(
            "gate failure: need one line of 1-180 characters, got %d"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    numbers = re.findall(r"\d+(?:\.\d+)?", text)
    if numbers != ["57.84"]:
        print("gate failure: expected one price number, got %r" % numbers,
              file=sys.stderr)
        sys.exit(1)
    # The brief bans ranges and hedges, so reject them outright rather
    # than letting a softened call slip through.
    hedges = ("maybe", "might", "could", "around", "between", " or ")
    lowered = text.lower()
    if any(word in lowered for word in hedges):
        print("gate failure: entry contains a hedge", file=sys.stderr)
        sys.exit(1)
    out_dir = os.path.abspath(os.environ.get("OUTPUT_DIR", "/output"))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)
    print("Wrote entry.txt: %d characters (%d bytes)"
          % (len(written), len(written.encode("utf-8"))))
    print(written)


if __name__ == "__main__":
    main()
