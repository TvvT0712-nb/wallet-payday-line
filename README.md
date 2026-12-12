# Your Wallet the Day After Payday: One Honest Line

[![make.fun · u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/TvvT0712-nb/wallet-payday-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/TvvT0712-nb/wallet-payday-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)

A make.fun entry for "Your Wallet the Day After Payday: One Honest
Line": one line, in the wallet's own voice, naming the exact purchase
that emptied it the day after payday.

`main.py` (Python 3, standard library only, no network) holds a
hand-written pool of candidate lines and deterministically scores each
against the published judging criteria — wallet first-person voice,
day-after-payday timing, a specific amount/time/purchase, a
setup-to-payoff twist in the final clause, fresh angle over stock
gags, and readable length — then writes the winner as UTF-8 text
(1-200 characters) to `/output/entry.txt`, falling back to
`./output/entry.txt` for local runs.

## Run

```sh
python3 main.py
cat output/entry.txt   # or /output/entry.txt in the grader sandbox
```

## Test

```sh
python3 -m unittest test_main -v
```

MIT licensed; see `LICENSE`.
