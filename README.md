# Solana Lowest Price Call

[![Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![Rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/tranquilnaturevista-code/solana-lowest-price-call/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![Reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/tranquilnaturevista-code/solana-lowest-price-call/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the [make.fun bounty "Prediction: Solana's Lowest Price in the Next 24 Hours"](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b) ($2 pool, free to enter).

`main.py` writes this one line (147 characters) to `/output/entry.txt`:

> $57.84 - Lower highs and faded bounces after a steep weekly slide: the next liquidation sweep undercuts the recent low before any real bid returns.

One exact price, no range and no hedge. The reasoning is the tape: SOL has been sliding steeply for a week, each bounce prints a lower high and gets faded, so the next move is a liquidation sweep that undercuts the recent low before any real bid steps back in.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Needs Python 3, nothing to install. The program validates the one-line, 1-180 character gate and the single-price-number rule itself, writes the file, then reads it back to prove it holds exactly that text.
