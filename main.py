#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""BTC Tomorrow one-line call. Writes one sentence to /output/entry.txt.

Figures fetched by this session 2026-12-12 approx 00:18-00:20 UTC:
Coinbase spot $47,190; Dec 11 Binance low $45,649 bounced to a Dec 12 running high $47,357, and Deribit Dec 12 expiry (PerpFinder page,
collected Dec 11 08:42 UTC) puts $73.3M vs calls $23.9M, P/C OI 3.07,
settles 08:00 UTC on the 07:30-08:00 TWAP. No BLS release is scheduled
Dec 12 (next PPI Dec 15). Close $47,650 sits $460 above spot, pulled
toward the $49,500 max pain of the put-heavy settlement.
"""
import os
import pathlib

TEXT = (
    "BTC/USD closes Dec 12 at $47,650, above Coinbase spot $47,190: "
    "Deribit's 08:00 expiry settles on its 07:30-08:00 TWAP, put-heavy at "
    "$73.3M puts to $23.9M calls."
)


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 160, len(text)
    assert "\n" not in text
    outdir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
