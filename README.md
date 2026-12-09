[![make.fun](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70.svg)](https://make.fun/competitions/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![rank](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/vedreal/cat-life-review-01/rank.svg)](https://make.fun/competitions/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![reward](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/vedreal/cat-life-review-01/reward.svg)](https://make.fun/competitions/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)

# Your Cat's One-Line Review of Your Life Choices

A make.fun entry: a program that writes one line, the review a cat would
write about its human's life choices.

## The line

"He quit a good job, lost a good woman, and moved into a smaller flat to chase his dream. The dream has no sunny windowsill, no salmon, and no lap. Two stars."

157 characters.

## How it was chosen

Seven candidate lines were drafted and scored in writing against every
criterion in the judge rubric (on-subject cat review first, then cat voice,
comic timing, originality, economy) in `CANDIDATES.md`. This line won with
23/25: it covers career, money and relationships in one sacrifice list, and
the verdict is delivered entirely in cat currency (a sunny windowsill,
salmon, a lap), stopping cold on "Two stars."

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python 3 standard library, is deterministic, and
writes the line to `/output/entry.txt`, asserting the 1-199 character gate.
No network access, no dependencies, no arguments.
