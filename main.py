#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Deterministic: writes a fixed, researched Bitcoin outlook to
$OUTPUT_DIR/entry.txt (default /output). No network, no file reads.
"""

import os

ENTRY = (
    "Bitcoin is near $47,000 on 7 Dec, up from a $40,833 low on 5 Dec but "
    "38% below a month ago and 63% under its $126,080 high, after its worst "
    "week since June 2022. The fall is flow-driven: US spot ETFs lost $6.2bn "
    "in November and $1.4bn in December's first four sessions; a $190m "
    "inflow on 2 Dec only briefly broke a $4.18bn ten-session outflow "
    "streak. Derivatives are washed out: funding is near zero, open "
    "interest about $21bn, and $1.5bn of positions were liquidated on each "
    "of 3-4 Dec. The Fed is 95% priced to hike 25bp on 9 Dec, so "
    "liquidity stays tight, while the April 2024 halving caps new supply "
    "near 450 BTC a day. Call: $44,000 on Christmas Day 2026; range "
    "$38,000-$52,000; confidence 55%. Wrong if ETF flows stay positive for "
    "a week, or the Fed signals no more hikes."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
