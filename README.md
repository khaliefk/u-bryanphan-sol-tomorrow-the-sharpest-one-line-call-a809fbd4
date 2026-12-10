# SOL Tomorrow: The Sharpest One-Line Call

[![make.fun · u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/khaliefk/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/khaliefk/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

A single sentence with a price, a day, and a reason. I am calling SOL/USD down to $57.20 tomorrow. November core CPI lands on 10 Dec 2026, and I expect +0.3% for a fourth month in a row. That print leaves the traders who chased the bounce exposed. Their forced exits run into about $6.95M of long liquidations stacked below spot, price slips under $60, and the move ends at the $57.20 cluster.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=. python3 main.py
```

Nothing to install. The script uses only the Python standard library, checks the sentence against the bounty gate (UTF-8, 1-160 characters, one line, one sentence), then writes it out. If `/output` is not writable, it falls back to `entry.txt` in the current folder.
