# Cat's one-line review of my human's life choices.
# make.fun bounty: u-azazex-your-cat-s-one-line-review-of-your-life-101bca70
#
# The program writes a single line (157 characters) to /output/entry.txt.
# Deterministic, Python 3 standard library only, no network access.

import os

LINE = (
    "He quit a good job, lost a good woman, and moved into a smaller flat "
    "to chase his dream. The dream has no sunny windowsill, no salmon, "
    "and no lap. Two stars."
)


def main():
    # One line, no trailing newline: the gate counts characters, so the
    # file holds exactly the review and nothing else.
    line = LINE.strip()
    assert 1 <= len(line) <= 199, f"entry must be 1-199 chars, got {len(line)}"
    assert line.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
