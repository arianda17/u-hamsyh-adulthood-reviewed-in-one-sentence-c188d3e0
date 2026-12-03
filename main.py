#!/usr/bin/env python3
"""make.fun entry: "Adulthood, Reviewed in One Sentence".

Writes one deterministic single-line product review of being an adult
(the entry) to the competition output file and prints it to stdout.

Output directory: $MAKEFUN_OUTPUT_DIR, default /output.
Stdlib only, no network, same text on every run.
"""

import os

ENTRY = (
    "One star — clean laundry goes into the chair wrinkle-free, comes out "
    "wrinkled and never folded; all sales final, I never ordered adulthood."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
