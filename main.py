#!/usr/bin/env python3
"""Writes one newspaper headline from crypto's last day to /output/entry.txt.

The bounty gate accepts UTF-8 text of 1 to 200 characters on one line.
The headline leans on the obituary-desk voice: Bitcoin has been
pronounced dead hundreds of times, so its real last day is the one
obituary that finally runs.
"""

import os
import sys

HEADLINE = (
    "Bitcoin's Obituary, Postponed 400 Times, Finally Runs; "
    "Market Rallies 3% in Memoriam"
)


def main() -> int:
    # Stay inside the gate no matter how the headline is edited later.
    assert 1 <= len(HEADLINE) <= 200 and "\n" not in HEADLINE
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(HEADLINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
