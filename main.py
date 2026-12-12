#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping (make.fun).

Program/v1 entry: writes one funny line, the router's own excuse for
dropping the connection, to entry.txt in the output directory
(/output by default, MAKEFUN_OUTPUT_DIR when set for local runs).

Gate from RULES.txt: entry.txt is UTF-8 text of 1 to 200 characters,
not only white space, on a single line. Pure standard library.
"""

import os

LINE = (
    "I didn't drop you, I evicted you: 41 devices, the neighbour's "
    "microwave screaming on my channel, and your 4K toilet stream "
    "on one bar was the final lease violation."
)


def main() -> int:
    assert 1 <= len(LINE) <= 200, "line outside the 1-200 character gate"
    assert LINE.strip() != "", "line must not be only white space"
    assert LINE == LINE.strip(), "line must carry no padding white space"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
