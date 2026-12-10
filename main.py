"""Phone Dies at 1%: One-Line Joke Contest.

Writes one line, a joke about a phone dying at 1% battery,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for
local validation). No network, no dependencies, deterministic.
"""

import os

LINE = (
    "My phone clung to 1% for an hour, then died opening maps "
    "outside the station."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
