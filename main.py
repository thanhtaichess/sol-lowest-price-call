#!/usr/bin/env python3
"""Entry program for the make.fun bounty
"Prediction: Solana's Lowest Price in the Next 24 Hours"
(u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b).

Writes one line -- a single predicted lowest SOL price in USD for the
next 24 hours plus a short reason -- to /output/entry.txt.

The call: SOL ground down ~30% over the month and its $58.54 intraday
floor has now been probed three sessions in a row ($58.68 low on Dec 8,
$58.94 on Dec 7, $58.54 in the current 24h range, spot ~$59.3-59.9).
A floor tested that often inside a slide this steep rarely holds on
the fourth test: stops clustered under $58.50 get hunted first, and
the wick through them prints the low before real buyers step in.
The number below is that stop-hunt wick: $57.85.

Deterministic, standard library only, no input, no network.
"""

import os

LINE = (
    "$57.85 \u2014 SOL's $58.54 floor has been tested three sessions "
    "straight inside a 30% monthly slide; the fourth test breaks it "
    "on a stop hunt before buyers step in."
)


def output_dir() -> str:
    """Directory the entry file goes to (MAKEFUN_OUTPUT_DIR or /output)."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry() -> str:
    """Write LINE plus one trailing newline to <output dir>/entry.txt.

    Creates the output directory if needed and returns the file path.
    """
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
