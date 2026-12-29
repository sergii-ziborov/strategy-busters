# 015. This stock jumped 30% today. Should you buy it?

<a href="https://www.youtube.com/shorts/J_1zig9TBmU"><img src="cover.png" width="270" alt="A stock is up 30% today, buy? typical result of $1,000 after 90 days: jumped 30% $800, similar without a jump $950"></a>

**Video:** [This Stock Jumped 30% Today. Should You Buy?](https://www.youtube.com/shorts/J_1zig9TBmU) (66 seconds). [All tests](../README.md)

## Answer

**The jump was not a good reason to buy.** We took 2,905 jumps of 30% or more in one day. You put in $1,000 at the next close and wait 90 days. Typical result: **$799**. Similar stocks without a jump: $945.

**"A stock that jumped 30% in a day is a good buy": busted.** After a jump the average was worse than for similar stocks in all 12 years. (Purchases from July 2015 to August 2026, so the first and the last year are not full.)

> **Most of these stocks were cheap: 70% cost less than $5 before the jump.** From $10 up they did worse overall too, but in only 8 of 12 years. By our rule that is **not proven**. This is history, not a forecast and not advice.

## 90 days after the jump

| | After a jump | Similar stocks without a jump |
|---|---|---|
| Typical (median) result | **-20.1%** | -5.5% |
| Average result | **-7.5%** | +3.7% |
| Ended with a loss | 66% | 56% |
| Lost half at some close | **29%** | 14% |
| Doubled at some close | 13% | 10% |
| Vanished from the market | 4% | 2% |

In the same days the S&P 500 fund typically made +4.8%.

Jumpers doubled more often: 13 of 100 against 10. But they lost half twice as often, and the winners did not pay for the losers.

## The bigger the jump, the worse

| Jump in one day | Jumps | Typical result | Similar stocks |
|---|---|---|---|
| 20% or more | 5,794 | -14.3% | -4.3% |
| 30% or more | 2,905 | -20.1% | -5.5% |
| 50% or more | 1,233 | -26.0% | -6.3% |
| 100% or more | 351 | **-35.4%** | -7.8% |

## Every year

Average result after 90 days, by the year of purchase.

| Year | Jumps | After a jump | Similar stocks |
|---|---|---|---|
| 2015 | 94 | -15.6% | -7.5% |
| 2016 | 171 | -4.9% | +9.5% |
| 2017 | 141 | -9.9% | +0.4% |
| 2018 | 148 | -19.1% | -7.9% |
| 2019 | 158 | -12.4% | -5.3% |
| 2020 | 409 | +37.4% | +41.3% |
| 2021 | 272 | -19.5% | -4.4% |
| 2022 | 243 | -15.8% | -6.8% |
| 2023 | 270 | -18.2% | -4.2% |
| 2024 | 408 | -17.0% | -2.8% |
| 2025 | 407 | -9.5% | +4.2% |
| 2026 | 184 | -19.7% | -10.0% |

2020 was the only year when jumpers made money: +37% on average. Stocks without a jump made more: +41%.

## Does it depend on details?

| Version | Typical: jump | similar | Average: jump | similar | Worse in years |
|---|---|---|---|---|---|
| **The main one** | -20.1% | -5.5% | -7.5% | +3.7% | 12 of 12 |
| Hold 5 trading days | -4.0% | 0.0% | -1.5% | +0.7% | 11 of 12 |
| Hold 21 | -10.3% | -1.6% | -5.5% | +1.5% | 12 of 12 |
| Hold 126 | -29.9% | -10.8% | -10.3% | +4.5% | 12 of 12 |
| Hold 252 | -39.7% | -17.5% | -3.3% | +16.2% | 11 of 11 |
| Price from $5 | -12.1% | -0.7% | -8.0% | +3.7% | 11 of 12 |
| **Price from $10** | -11.8% | 0.0% | -6.8% | +1.6% | **8 of 12** |
| Already fallen 70% or more | -27.3% | -10.6% | -12.3% | +2.4% | 12 of 12 |
| Bought at the close of the jump itself | -23.2% | -5.0% | -9.6% | +4.5% | 12 of 12 |
| With costs of 0.5% to 3% for every trade | -21.5% | -7.1% | -8.9% | +1.8% | 12 of 12 |
| Similar also in their usual daily swings | -20.1% | -6.7% | -7.5% | +3.5% | 12 of 12 |
| Foreign companies too | -23.3% | -7.0% | -9.6% | +1.9% | 12 of 12 |

The last four rows are not made by the script here.

## The rules

- **A jump:** the close is at least 30% above the close of the trading day before. A US company, an ordinary share, listed on an exchange, $1 or more before the jump, half a year of history.
- **Buy** at the next close, **hold** 63 trading days, about 90 days. One company counts at most once in 63 trading days. If only the first jump of every company counts, the typical result is about -14% against -4%, and still worse in all 12 years.
- **Similar stocks:** bought on the same day, no jump of 30% or more in the last 21 trading days (also when the table looks at 20%, 50% or 100%), about the same price and about as far below their high of 12 months. If there are fewer than five, only about the same price.
- **Vanished companies are in.** Bought by another company: the last price. Bankrupt: zero. Other reasons: the last price.

**The verdict** was fixed before the count: "busted" if the average and the typical result are worse than for similar stocks, and the average is worse in at least 9 of 12 years. "Survived" if the average is better in at least 9 of 12. Otherwise "not proven".

## What we do not know

- **We do not see all jumps.** The SEC files have a price only for days when some shares were not delivered in time. Busy stocks are there on most days, quiet ones are not.
- **What is a US company.** We look at the number and the name of the security. A few foreign companies got in, about 100 of 2,905 jumps. Without them the typical result is -19.4%.
- **Why it jumped.** A buyout offer, good news and pure noise are all in one pile here.
- **Big companies.** They seldom jump 30% in a day, so there is little to count.
- An older count of ours had already shown the same for stocks that had fallen 70% or more. So for them the answer was no surprise. For all stocks we had not counted it before the rules were written.
- **This is not a tip to bet against such stocks.** 13 of the 2,905 were worth five times the price or more after 90 days. Borrowing such stocks costs money too; it is not counted here.
- No taxes, no costs and no dividends in the main numbers.

## Run it

```
pip install numpy
python jumps.py
python jumps.py --jump 100
python jumps.py --days 21
python jumps.py --price 10
python jumps.py --fallen 70
```

It takes a second.

## Data

Closing prices from the [fails-to-deliver files of the SEC](https://www.sec.gov/data-research/sec-markets-data/fails-deliver-data), a public source of the US government, January 2015 to November 2026, with splits corrected by us from reports of the companies and from the prices. Some splits are surely missed; we also tried a list of 136 more from another source, and the main numbers did not change by more than 0.1. For prices from $10 it was 7 years of 12 instead of 8. `data/jumps.npz` holds 9,632 jumps of 20% and more, before the rule "one company once in 63 trading days", and what happened to similar stocks. No names of companies: this is a test, not a list to trade.

This is research, not investment advice.
