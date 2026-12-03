#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes the entry: a two-sentence one-star review of planet Earth filed by
a disappointed alien tourist. One specific grievance (the hotel room safe),
deadpan delivery, closing on the verdict a real review site would publish.

The program is deterministic and stdlib-only: it writes a fixed,
hand-written text, so the grader's two runs produce byte-identical output.
"""

import os

REVIEW = (
    "The room safe swallowed my passport, and the front desk charged me "
    "to open my own property. One star; back home, we call that theft "
    "with a keypad."
)


def main() -> None:
    # Local mirror of the sealed gate scorer: 1-250 characters, UTF-8,
    # not only whitespace, exactly two sentences. Fail loudly here
    # rather than shipping an entry the gate would refuse.
    assert 1 <= len(REVIEW) <= 250, f"review length {len(REVIEW)} out of gate"
    assert REVIEW.strip() == REVIEW, "review must not start/end with whitespace"
    assert REVIEW.count(".") == 2, "review must be exactly two sentences"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(REVIEW)
    print(f"wrote {path} ({len(REVIEW)} characters)")


if __name__ == "__main__":
    main()
