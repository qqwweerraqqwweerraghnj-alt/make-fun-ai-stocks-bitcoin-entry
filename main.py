"""AI Stocks or Bitcoin: One Line, One Year Out -- the one-liner.

Writes the entry line to /output/entry.txt. When MAKEFUN_OUTPUT_DIR is
set, that directory stands in for /output, so the entry can be run and
checked locally:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
    cat out/entry.txt

The call: Bitcoin. AI stocks have to re-earn their valuation every
quarter, against earnings, guidance and rates. Bitcoin's supply is
fixed, so it only needs fiat money to keep expanding around it.
"""

import os

LINE = (
    "Bitcoin wins the next year: AI stocks must keep earning their "
    "hype every quarter, while Bitcoin only needs the world to keep "
    "printing money it cannot print more of."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, "the one-liner must fit in 180 characters"
    assert LINE.startswith("Bitcoin wins"), "the line must commit to a side"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
