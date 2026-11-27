#!/usr/bin/env python3
"""Write the one-word Wi-Fi entry to entry.txt.

make.fun bounty: One Word for Your Wi-Fi
(u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72).
"""

import os

ENTRY = "Ghosting"

# Gate (competition.yaml): entry.txt must be UTF-8, 1-20 chars, not only
# whitespace. This entry is 8 chars, one word, no trailing newline.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
