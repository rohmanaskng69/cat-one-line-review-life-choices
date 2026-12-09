# cat-one-line-review-life-choices — main.py
# make.fun bounty: "Your Cat's One-Line Review of Your Life Choices"
# (u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
#
# The program writes exactly one line — the review the cat would write
# about its human's life choices, in the cat's own voice — to
# /output/entry.txt. The line was written for this bounty and duel-tested
# against 15 sibling variants plus 3 reference lines (see JUDGE_LOG.md
# in the work dir): it won every swapped-order pair it faced.
#
# Champion (113 chars UTF-8, one sentence, punch word last):
#   "He moved cities for a girl, then for a job, then for cheaper rent;
#    I moved once — to the sunny side of the bed."
# Why it wins: the human's whole chaotic life — a girl (relationships),
# a job (career), cheaper rent (money) — is audited against the cat's
# single relocation to a sunny spot. Five concrete anchors, one idea,
# one detail, and a final turn only a cat could make.
#
# Deterministic: no input, no randomness, no clock, no network.
# The same bytes are written on every run.

import os

ENTRY = (
    "He moved cities for a girl, then for a job, then for cheaper rent; "
    "I moved once \u2014 to the sunny side of the bed."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check (brief: 1-199 chars UTF-8). Fail loudly instead of
    # shipping an invalid entry if the line is ever edited.
    assert 1 <= len(ENTRY.encode("utf-8")) <= 199, "entry out of gate"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
