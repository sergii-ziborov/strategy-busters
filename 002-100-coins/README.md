# 002. Buy 100 coins and wait a year: who picks them best?

<a href="https://www.youtube.com/shorts/RsSQO-sr2WM"><img src="cover.png" width="270" alt="Watch the video: Twitter vs AI vs random, who picks coins best?"></a>

**Video:** [Twitter vs AI vs Random: Who Picks Coins Best?](https://www.youtube.com/shorts/RsSQO-sr2WM) (86 seconds). [All tests](../README.md)

## Answer

**A hundred coins at any time: busted.** It made money in 37 of 84 months, and 95% of the profit came from purchases in 2020. **After a crash: survived**, but we saw only two crashes.

**Who picks the coins changes little.** In a typical year random coins lost 36%. Popular coins, coins from crypto Twitter and a neural net lost 20% to 25%. Bitcoin alone made 48%.

## 100 coins, $10 each, one year

| Bought in | $1,000 became | Only bitcoin | Months in plus |
|---|---|---|---|
| 2019 | $1,371 | $1,425 | 7 of 12 |
| 2020 | $10,445 | $4,461 | 12 of 12 |
| 2021 | $469 | $631 | 3 of 12 |
| 2022 | $566 | $1,079 | 1 of 12 |
| 2023 | $1,704 | $2,293 | 12 of 12 |
| 2024 | $852 | $1,745 | 2 of 12 |
| 2025 | $392 | $703 | 0 of 12 |

The middle month of every year. In 2019 only 19 to 80 coins traded, so we took all of them. `hundred_coins.py` prints this table.

**When did it work?**

| Bitcoin on the day of purchase | Made money after one year | Better than bitcoin |
|---|---|---|
| more than 50% under its record | 22 of 32 | 8 of 32 |
| 20% to 50% under | 11 of 24 | 7 of 24 |
| less than 20% under | 4 of 28 | 5 of 28 |

**Does waiting longer help?** For coins bought since 2021, no: after two years 33 of 48 purchases lost money, after four years 21 of 24. Bitcoin lost in 15 of 48 and 0 of 24. Purchases of 2019 and 2020 all made money after two years.

## Who picks best?

Each player buys 20 coins for the same money every month, February 2022 to December 2025, and waits one year. 46 purchases.

| Player | Typical result | In plus | Better than bitcoin | Better than random sets |
|---|---|---|---|---|
| Random coins | -36% | 30% of all sets | 4% of all sets | 50% |
| The 20 most traded | -25% | 17 of 46 | 3 of 46 | 75% |
| Crypto Twitter | -22% | 19 of 46 | 6 of 46 | 70% |
| Neural net | -20% | 14 of 46 | 6 of 46 | 73% |
| Only bitcoin | +48% | 28 of 46 | | |

- **Crypto Twitter:** coins that known crypto accounts called in the last 30 days.
- **Neural net:** a small network, trained from zero before every purchase, only on results that were already known on that day. We deleted the future for real and repeated the choice: the coins were the same.
- "Better than random sets" is the average place among 2,000 random baskets of the same month. 50% means the same as random.

**A chat model, blind.** Chat models know history, so we gave Claude tables without names and dates: ten starts, 2021 to 2025. Typical result: -2%. Random on the same dates: -23%, only bitcoin: +51%. It was better than 62% of random sets, and better than bitcoin 2 times out of 10. Ten starts are too few to say more.

## What we do not know

- **"Better than random" is not proven.** The players were not better every year: Twitter and popular coins lost to random in 2022, the neural net in 2023. Four years are too few.
- The advantage of popular coins and of Twitter comes from a few giants: ETH, SOL, PEPE.
- A small neural net is noisy. Four separate groups of ten networks gave -17%, -20%, -21% and -22%. So the order of the three players means nothing.
- 18% of the coins picked by the neural net left the exchange within the year (all coins: 11%, Twitter: 2%). We count them at the last price. If they were worth nothing, the neural net would lose 32%, and random about 41%.
- The rule that finds calls in tweets is simple. We read 120 tweets by eye: it was right in about 8 of 10 in the big archive (B) and in 4 of 10 in the small one (A). The table uses B. In A (10 purchases, October 2022 to July 2023) Twitter coins made +54%, random +52% and bitcoin +129%.
- The exchange chose which coins to list. Coins from other places are not here.
- Neighbouring months overlap, and there were only two full cycles. This is history, not a law.

## Run it

```
pip install numpy
python hundred_coins.py
python hundred_coins.py --month 2024-12
python who_picks.py
python who_picks.py --month 2024-12
```

| Script | What it does | Time |
|---|---|---|
| `hundred_coins.py` | Downloads weekly prices of all coins, also of the ones that are gone. All years and conditions | about 2 minutes the first time, then seconds |
| `who_picks.py` | Random, popular, Twitter and the neural net on the same months | 2 to 3 minutes; one month in seconds |
| `tweets_to_coins.py` | Finds the coins in the tweets. Not needed: the result is in `data/tweeted_coins.csv`. Needs `pip install pyarrow` | half a minute |

## The rules

1. Buy at the first weekly close of a month, sell 52 weeks later. Fee 0.1% on each side.
2. All coins with a USDT pair on the exchange (see Data) and 5 weeks of trading. No stable, wrapped or leveraged tokens, no tokenised stocks.
3. A coin that disappears is sold at its last price. LUNA in May 2022 is zero.
4. When one old token became ten or a thousand new ones, this is not a profit or a loss. We correct it.
5. The rules were written down before the results. After an independent check we fixed three token swaps and used 40 networks instead of 10, because 10 gave a lucky number.

## Data

- Prices: [Binance Vision](https://data.binance.vision), CC BY-NC-SA 4.0. Not for commercial use, and we earn nothing from the video.
- Tweets A: K. Jahanbin, M. A. Zare Chahooki, F. Rahmanian, [Database of influencers' tweets in cryptocurrency (2021-2023)](https://data.mendeley.com/datasets/8fbdhh72gs/5), CC BY 4.0.
- Tweets B: Stephan Akkerman, [Financial Tweets - Cryptocurrency](https://huggingface.co/datasets/StephanAkkerman/financial-tweets-crypto), MIT.
- We changed them: `data/tweeted_coins.csv` keeps only the coin and the number of accounts (in A: of days). No names and no texts, because we test the idea, not people.

This is research, not investment advice.
