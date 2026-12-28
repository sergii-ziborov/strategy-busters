# 009. Do bots win on Polymarket?

<a href="https://www.youtube.com/shorts/MS1wP41pPCY"><img src="cover.png" width="270" alt="Watch the video: small bots, how many win?"></a>

**Video:** [Do Bots Win on Polymarket? We Counted the Losers Too](https://www.youtube.com/shorts/MS1wP41pPCY) (52 seconds). [All tests](../README.md)

## Answer

**Are bots easy money? Busted.** Of 100 small bots, 23 are in profit. Small traders without a bot: 27. That is almost the same.

**Big bots are different.** Of 100 bots that traded $1 million or more, 65 are in profit. But this does not prove that trading more helps: a losing bot may stop early and never become big.

> We count **very active wallets**: at least 5,000 trades in their life and at least 20 a day. Usually that is a bot, but nobody can see it for sure. Bots are allowed on Polymarket.

## The numbers

Everything a wallet bought and sold in its whole life is "traded". In profit means: above zero after fees, with open bets, rebates and rewards.

| Traded | Who | In our sample | On the site, about | In profit, of 100 | Range | All together |
|---|---|---|---|---|---|---|
| under $100,000 | very active | 413 | 16,200 | **23** | 19 to 27 | -$6m (-10 to -2) |
| | all others | 14,674 | 3,268,000 | 27 | 25 to 28 | -$382m |
| $100,000 to $1m | very active | 568 | 12,500 | 35 | 31 to 39 | -$26m |
| | all others | 1,890 | 45,300 | 36 | 34 to 38 | -$183m |
| $1m and more | very active | 1,018 | 6,000 | **65** | 61 to 69 | +$397m (+345 to +444) |
| | all others | 675 | 5,300 | 48 | 43 to 52 | -$7m |
| **all** | very active | 1,999 | 34,700 | **35** | 32 to 37 | |

"Range": where the true number is in 95 cases of 100, because we took a sample and not every wallet.

- About $114m of the $397m of the big bots are payments of the site: rebates, rewards and the like.
- Very active wallets are 1% of all wallets, and they took 47% of the profit of all winners.

**The verdict** was fixed before the count: "busted" if fewer than half of the small bots are in profit, also at the upper end of the range. With other borders (2,000 or 10,000 trades, 10 or 50 a day) it is 20 to 24 of 100.

## How we counted

1. We took the full list of 3,353,498 wallets, winners and losers.
2. We drew about 18,300 wallets at random, more from the active groups, and added the 920 largest ones. Every wallet has a weight, so that together they stand for the whole site.
3. We read the result of each wallet from the public data on 24 to 28 December 2026.

**What we corrected.** The site gives no start date for about 9% of wallets. Our first count left them out, and it showed too many winners among small bots. Now nobody is left out. The first sample was also too small, so we drew more wallets.

## What we do not know

- **Who is a program.** One large order can become hundreds of trades, so some very active wallets belong to people. This is more common among the big ones.
- **Why the big ones win.** Speed, money, a good model, or only that the losers have stopped.
- **The return.** We see how much was traded, not how much money was put in.
- A wallet is not a person. One person can have many, and may protect a bet on another site.
- Older wallets earned most of the $397m. Big bots that began in 2025 or later made about $192m.
- We did not measure fake trades.
- We had seen a smaller count before we wrote the rules.

## Run it

```
pip install numpy
python bots.py
python bots.py --fills 10000 --a-day 50
python bots.py --since 2025
python bots.py --active
```

## Data

Public data of Polymarket. We are not connected with Polymarket. `data/wallets.csv` is our own sample: one row is one wallet, without its address, with rounded numbers. The largest wallets can still be recognised by their numbers.

This is research, not investment advice, and not an invitation to bet.
