#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Locks final gate only: exact survivor text, length cap, clean run."""
import os
import pathlib
import subprocess
import sys
import tempfile

TEXT = (
    "BTC/USD closes Dec 12 at $47,650, above Coinbase spot $47,190: "
    "Deribit's 08:00 expiry settles on its 07:30-08:00 TWAP, put-heavy at "
    "$73.3M puts to $23.9M calls."
)
assert TEXT == TEXT.strip() and "\n" not in TEXT
assert 1 <= len(TEXT) <= 160, len(TEXT)
with tempfile.TemporaryDirectory() as d:
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=d)
    r = subprocess.run([sys.executable, "main.py"], cwd=pathlib.Path(__file__).parent,
                       env=env, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    got = (pathlib.Path(d) / "entry.txt").read_text(encoding="utf-8")
    assert got == TEXT, got
print(f"PASS gate+clean-run chars={len(TEXT)}")
