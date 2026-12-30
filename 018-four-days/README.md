# 018. Four days a month: do they make most of the profit?

<a href="https://www.youtube.com/shorts/vxRLPBnb3ZY"><img src="cover.png" width="270" alt="$1,000 became: 1926 to 1987 four days $618,000, stocks $278,000; 2007 to 2026 four days $2,000, stocks $8,000"></a>

**Video:** [4 Days a Month Made 84% of Stock Profits. Do They Still?](https://www.youtube.com/shorts/vxRLPBnb3ZY) (65 seconds). [All tests](../README.md)

## Answer

Take the last trading day of a month and the first three of the next one. From July 1926 to 1987 these four days made **84%** of the profit of US stocks. They were only 18% of all trading days. (84% of the compound growth, not of the dollars: the other days alone made $2,503 from $1,000.)

If you held stocks only on these days, and treasury bills on all the others, $1,000 became $617,688. Always in stocks: $278,443. No costs.

**But that lead in money comes from one crash.** From 1926 to 1932 the strategy made $1,546 and stocks $630. Start in 1933, and by 1987 it has $399,605 and stocks $441,839.

**Then it faded.** From 1988 to 2006 the four days made 59% of the profit. They were still special, but the strategy already had less money than stocks. Since 2007 they made only 23%. They are 19% of all days, so now they look like any others.

**"Hold stocks only four days a month": busted.**

> This is history, not a forecast and not advice.

## The numbers

A new $1,000 at the start of each part. No costs.

| Years | Share of all days | Share of the profit | Average of the four days | Average other day | Always in stocks | Only four days |
|---|---|---|---|---|---|---|
| July 1926 to 1987 | 18% | **84%** | +0.165% | +0.012% | $278,443 | **$617,688** |
| 1988 to 2006 | 19% | 59% | +0.147% | +0.028% | $8,886 | $7,155 |
| 2007 to October 2026 | 19% | 23% | +0.057% | +0.047% | $7,845 | $2,041 |
| 1988 to October 2026 | 19% | 42% | +0.101% | +0.038% | $69,712 | $14,606 |

"Share of the profit" is the sum of the logarithms of growth on these days, divided by the sum on all days.

## Costs

The strategy makes 24 switches a year.

| Cost of a switch | 1926 to 1987 | 1988 to 2006 | 2007 to 2026 |
|---|---|---|---|
| 0 | $617,688 | $7,155 | $2,041 |
| 0.01% | $532,922 | $6,836 | $1,946 |
| 0.1% | $141,068 | $4,534 | $1,268 |
| Always in stocks | $278,443 | $8,886 | $7,845 |

So even in its best years it lost to stocks if a switch cost 0.1%.

## Was it luck?

We took four random days in every month, 10,000 times. How often was their average day as good as that of our four days?

| Years | As good or better |
|---|---|
| 1926 to 1987 | 0 of 10,000 |
| 1988 to 2006 | 2 of 10,000 |
| 2007 to 2026 | 4,229 of 10,000 |

So before 2007 it was hardly luck. Since 2007 the four days look like any others.

We also looked at all other groups of four trading days in a row near the turn of the month, 21 in total. From 1926 to 1987 ours was the best one. From 1988 to 2006 it was third, since 2007 ninth.

## Who found it

- R. Ariel, "A Monthly Effect in Stock Returns", 1987: from 1963 to 1981 stocks grew only from the last trading day of a month to about the middle of the next one.
- J. Lakonishok and S. Smidt, "Are Seasonal Anomalies Real? A Ninety-Year Perspective", 1988: exactly these four days, in the Dow Jones index from 1897 to 1986.
- J. McConnell and W. Xu, "Equity Returns at the Turn of the Month", 2008: the same for 1926 to 2005, and in most other countries they looked at.

Our first part ends in 1987, before the paper of Lakonishok and Smidt. The last part begins in 2007, after the data of McConnell and Xu.

**The verdict** was fixed before the money was counted: "survived" if the four days have more money than always in stocks in all three parts. "Busted" if they have less from 1988 to 2026 and also since 2007. Otherwise "not proven". The shares of the profit and the weak result since 2007 were known from an earlier rough count.

## What we do not know

- **Why it was there.** Salaries and pension money that come at the end of a month are a popular idea. We did not test it.
- **Why it faded.** It became weaker after the papers, but that does not prove that the papers did it. The fall from 84% to 59% alone could be chance. The clear change is since 2007.
- Whether it comes back. Twenty years are not long.
- Whether anybody could do it. In the early years nobody could buy all stocks at once this cheaply.

## Run it

```
pip install numpy
python fourdays.py
python fourdays.py --from 1933 --to 1987
python fourdays.py --last 2 --first 5
python fourdays.py --cost 0.1
python fourdays.py --windows
python fourdays.py --luck
```

The script stops at 30 October 2026, as the video does. For newer data set `LAST_DAY` to the last trading day of a full month and delete the `data` folder.

## Data

[Kenneth R. French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), copyright Eugene F. Fama and Kenneth R. French, made from CRSP: all US stocks with dividends, every day, and treasury bills. The authors let others use it for statistics, charts and figures, but not redistribute it. So the script downloads the files from their site, and there are no data files here. Please keep it so in your copy. The daily file is rounded, and before 1952 its days add up to a little less than the monthly file. So the script makes every month end as in the monthly file. With the raw daily file the conclusions are the same.

No taxes. This is research, not investment advice.
