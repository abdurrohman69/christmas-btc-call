"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes a single short Bitcoin outlook ending with a Christmas Day 2026
price call to /output/entry.txt (1-800 characters, UTF-8).
"""

import os

ENTRY = (
    "Bitcoin enters December 2026 consolidating after its October 2025 top near $126,000, digesting "
    "post-halving supply tightening: issuance has run at 450 BTC a day since the April 2024 halving, against "
    "a softer dollar and a Fed that cut rates through 2025. Three drivers matter. First, spot ETF flows, which "
    "absorbed far more new supply than miners produced through 2025. Second, exchange balances near multi-year "
    "lows as coins move to cold storage. Third, macro liquidity, with real rates falling as inflation cools. None "
    "guarantees a melt-up, but together they tilt year-end demand over supply. Call: Bitcoin closes Christmas Day "
    "2026 at $140,000, in a $115,000-$165,000 range, confidence 55%. Wrong if: ETF flows turn net negative for a "
    "full month, or the Fed signals hikes instead of cuts."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
