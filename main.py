"""Bitcoin Closing Price on 7 December — entry 2.

Writes one short prediction text to $MAKEFUN_OUTPUT_DIR/entry.txt:
one exact BTC/USDT daily-close price for 7 December plus one sentence
of concrete reasoning naming the level behind that number.
"""

import os

PRICE = "$45,937"
LEVEL = "the 5 December intraday high of $45,937.50"

ENTRY = (
    f"Bitcoin closes 7 December at {PRICE}, pinned to {LEVEL} as the "
    "rebound stalls into that prior breakdown level and sellers defend "
    "the retest."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
