"""ETH Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes entry.txt (UTF-8) to MAKEFUN_OUTPUT_DIR (default /output).
Never reads /input. Deterministic: same bytes on every run.

Grounding (6 Dec 2026 ~01:55 WIB, CoinGecko): ETH $1,323, 24h range
$1,253.92-$1,560.87, 24h -14.6%, 7d -17.9%, 30d -40.1%; BTC $43,355,
24h low $41,034, bouncing off the wick.
"""

# Measured from entry.txt: 364 chars, 367 bytes incl. trailing newline,
# 67 words. Gate 1-600 chars; target band 350-550 chars.

import os

ENTRY = "ETH closes 7 December at $1,380, after falling 14.6% in 24 hours and 17.9% in a week. Bitcoin's bounce off the $41,034 wick is dragging ETH with it, and the $1,254 low held twice in 24 hours, so dip buyers defend $1,250 and ETH grinds toward the $1,400 resistance; the $1,254 low printed 'not today' and the tape agreed. Wrong if $1,250 breaks — then $1,100 opens."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
