#!/usr/bin/env python3
"""Rapid BTC Call Sprint (u-anii) — one-line Bitcoin call.

Fresh anchor, 2026-12-05 ~17:14 CST: CoinGecko $45,020 (24h -11.6%),
Coinbase spot $44,979. The morning's capitulation wick to $42,000 has
held all day and the decline is decelerating (-14% to -11.6%), so the
call is a relief bounce to $48,000 within 24 hours, wrong on a close
below $42,000. Writes the single sentence to /output/entry.txt.
"""

import os

DIRECTION = "BTC bounces to $48,000 within 24h"
READ = (
    "the $42,000 panic wick held, $45,000 is base-building "
    "and the drop is decelerating (-14% to -11.6%)"
)
GUARD = "wrong below $42,000"
CALL = f"{DIRECTION}: {READ}; {GUARD}."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(CALL)
    print(CALL)


if __name__ == "__main__":
    main()
