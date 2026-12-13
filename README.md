# Your Wallet's One-Line Yelp Review of Your Spending

[![make.fun · u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/fsrx123/wallet-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/fsrx123/wallet-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

> ★★☆☆☆ — He keeps me in his back pocket like a folding chair for his spine, feeds me one crumpled receipt and a loyalty card for a shop that closed in 2019, then acts shocked I'm empty.

## Run

```sh
python3 main.py
```

No third-party packages are needed. This writes `entry.txt` into the
directory named by the `MAKEFUN_OUTPUT_DIR` environment variable when
it is set, or into a local `output/` directory otherwise. The target
directory is created if it does not already exist.

## Verify

The entry is exactly 184 characters and 196 bytes when encoded as
UTF-8, so it fits the 199-character limit as a single non-empty line.
`main.py` checks those properties before writing, and running it
writes only `entry.txt`, containing exactly the entry text above with
no trailing newline.
