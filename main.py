#!/usr/bin/env python3
"""One-line router excuse entry. Deterministic, no network, no randomness."""
import os

LINE = (
    "I didn't drop your call; I saw your boss join and assumed "
    "you wanted plausible deniability."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
