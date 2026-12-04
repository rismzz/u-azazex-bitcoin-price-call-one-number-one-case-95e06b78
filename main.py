#!/usr/bin/env python3
"""Bitcoin Price Call: one-number forecast for 21:00 WIB, 5 Dec 2026.

Writes the 280-character-max forecast to /output/entry.txt.
Deterministic, stdlib only, no network: the call is baked in from
market data verified at build time (4 Dec 2026 ~10:20 WIB):
BTC ~$52,200 after the 3 Dec quantum-warning panic flushed it to
$50,730 (28-month low), $2B+ longs liquidated, dip buyers defended
$51,000 and price reclaimed the ~$52,884 on-chain realized price.
"""

import os

FORECAST = (
    "BTC/USD $54,800 at 21:00 WIB, 5 Dec 2026. The quantum-warning panic "
    "flushed price to $50,730, $2B+ longs liquidated, dip buyers held "
    "$51,000 and price reclaimed the $52,884 realized price. "
    "Oversold bounce stalls under $55,500; a break below $50,730 voids "
    "this and opens $49,500."
)


def main() -> None:
    text = FORECAST
    assert 1 <= len(text) <= 280, f"forecast is {len(text)} chars"
    assert "$54,800" in text and "21:00 WIB" in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
