#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins — make.fun entry.

Writes a single-line review to entry.txt in MAKEFUN_OUTPUT_DIR
(falling back to /output). Deterministic: same bytes every run.
"""

import os

# Draft review, product-review style: three quick beats, star rating up front
# so it reads as a review before the joke even lands.
REVIEW = (
    "★★☆☆☆ Battery dies nightly, leaks when sad — "
    "and the adult upgrade is just bills."
)

# Format guard: the bounty wants exactly one punchy line.
assert "\n" not in REVIEW and len(REVIEW) < 140


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Explicit bytes: identical output regardless of locale/encoding defaults.
    with open(path, "wb") as f:
        f.write((REVIEW + "\n").encode("utf-8"))
    print(REVIEW)


if __name__ == "__main__":
    main()
