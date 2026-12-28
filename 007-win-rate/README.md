# 007. 90% wins and still behind? RSI, MACD and the golden cross

<a href="https://www.youtube.com/shorts/dBdy5NdM-uY"><img src="cover.png" width="270" alt="Watch the video: 99% wins, are you rich? RSI, MACD and the golden cross tested"></a>

**Video:** [90% Wins and Still Behind? RSI, MACD, Golden Cross Tested](https://www.youtube.com/shorts/dBdy5NdM-uY) (71 seconds). [All tests](../README.md)

## Answer

**Many wins did not beat holding in the last ten years: busted.** RSI won 10 trades of 11 and the golden cross 4 of 5. Both made less than simply holding all US stocks.

**But not in every ten years.** From November 2006 to October 2016 the golden cross beat holding.

> **This is a calculation, not a real account.** The whole market, daily prices, no borrowed money. We did not test single stocks or minute charts.

## Four famous signals

$1,000, all US stocks, dividends included, 0.05% for every purchase and every sale.

| Signal | Nov 2016 – Oct 2026: wins | $1,000 became | In stocks | Nov 2006 – Oct 2016: wins | $1,000 became |
|---|---|---|---|---|---|
| **Just hold** | one trade | **$4,120** | 100% | one trade | **$1,969** |
| Golden cross 50/200 | 4 of 5 | $2,974 | 83% | 5 of 5 | **$2,260** |
| RSI 14, 30/70 | 10 of 11 | $2,888 | 37% | 7 of 8 | $1,574 |
| MACD 12/26/9 | 52 of 104 | $2,132 | 51% | 44 of 106 | $1,015 |
| RSI 2 under 10 | 55 of 88 | $1,581 | 12% | 52 of 75 | $1,453 |

We also tried every period of ten calendar years since 1928, 90 of them. The golden cross beat holding in 31, RSI 2 in 19, MACD in 12, RSI 14 in 2. The periods overlap, and we used 0.05% costs, which nobody had in the past.

Eight other settings of the same signals did not beat holding in the last ten years either: `python win_rate.py --settings`.

## How to win 661 trades of 662

Buy. Sell at the first close that is up 1%. Buy again at the next close. Never sell at a loss.

Since January 1928, before costs: 661 trades won, and the last one is still open. A few of them were long:

| Bought | Sold | Years | Result | At the worst |
|---|---|---|---|---|
| September 1929 | January 1945 | 15.3 | +1.5% | -84% |
| March 2000 | October 2006 | 6.6 | +1.6% | -49% |
| October 2007 | March 2012 | 4.4 | +1.8% | -55% |

- **It is not a bad strategy in disguise. It is holding, cut into pieces.** A piece is counted only when it is green, so nearly every piece is a win. The win rate says nothing.
- Before costs $1,000 became $7.4 million, holding gave $13.4 million: the trick misses one day after every sale. With our estimate of the costs of each time it became only $261,000 (413 wins of 414).
- We began the trick on 50 different days in 1928 and 1929. Every time it was caught in the same trade for 15 years.

## What we do not know

- **5 and 11 trades are very few.** One trade more or less changes the win rate a lot. One of the four wins of the golden cross is still open.
- **Small changes in the data move the results.** Daily numbers in the source are rounded, so we make every month end as in the monthly file. Without this the golden cross makes $2,808 and not $2,974, and holding $4,168. The order against holding stays.
- Every rule begins with cash and waits for its first signal.
- Taxes are not counted. They would hurt the signals more than holding.

## Run it

```
pip install numpy
python win_rate.py
python win_rate.py --from 2006-11 --to 2016-10
python win_rate.py --settings
python win_rate.py --trades
```

The first run downloads four files, then it takes a few seconds.

## The rules

A signal at one close, the trade at the next close. Signals look at prices without dividends, results include dividends. Money outside stocks earns the rate of treasury bills. A win is a trade above zero after costs; an open trade is counted at the last price.

1. **Golden cross.** In stocks while the 50-day average is above the 200-day average.
2. **RSI 14.** Buy under 30, sell over 70, with the smoothing of W. Wilder.
3. **MACD 12/26/9.** In stocks while the line is above its signal line.
4. **RSI 2.** Buy under 10 while the price is above its 200-day average, sell above the 5-day average.

We had seen a rough first count before we wrote these rules down. An independent check then corrected how the trick is counted between two trades. The numbers in the video did not change.

## Data

[Kenneth R. French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), copyright Eugene F. Fama and Kenneth R. French, made from CRSP. The authors let others use it for statistics, charts and figures, but not redistribute it. So the script downloads the files from their site, and there are no data files here. Please keep it so in your copy. We earn nothing from the video.

This is research, not investment advice.
