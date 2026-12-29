# 011. What if you held 3x stocks since 1929?

<a href="https://www.youtube.com/shorts/3XNbZyZ-HUo"><img src="cover.png" width="270" alt="3x stocks in 1929: $1,000 became $1.08"></a>

**Video:** [What If You Held 3x Stocks Since 1929? $1,000 Became $1.08](https://www.youtube.com/shorts/3XNbZyZ-HUo) (67 seconds). [All tests](../README.md)

## Answer

There are funds that move three times as much as the stock market every day. They are younger than 20 years, so none of them has seen a crash like 1929. We built one from daily prices and sent it there.

**Bought at the top of 1929, $1,000 became $1.08 in less than three years.** The $1,000 was back only in 1955, after 26 years.

**"Hold 3x long enough and it beats the ordinary market": not proven.** Over 20 years it did so 47 times of 81. That is not much better than a coin.

> **This is a calculation, not the history of a real fund.** Such funds did not exist then. It is not a forecast and not advice.

## One purchase, held until 30 October 2026

$1,000, all US stocks with dividends. The costs of the fund and of its loans are subtracted. No taxes.

| Bought at the close of | Ordinary market | 3x every day | 3x on its lowest day | 3x: $1,000 back for the first time | for good |
|---|---|---|---|---|---|
| 3 September 1929, the top | $7,623,377 | $6,911,121 | **$1.08**, 8 July 1932 | July 1955 | April 1958 |
| 24 March 2000, the top | $8,165 | $4,811 | $18.86, 9 March 2009 | January 2018 | October 2022 |
| 9 October 2007, the top | $6,992 | $11,917 | $46.73, 9 March 2009 | November 2014 | March 2020 |
| 9 March 2009, the bottom | $15,424 | **$255,052** | | | the first day |
| 28 October 2016, ten years ago | $4,121 | $11,731 | $801, 23 March 2020 | March 2020 | March 2020 |

The ordinary market fell in 1929-1932 too: $1,000 became $162, and it was back in January 1945.

The $6.9 million of 3x in the first row depends very much on the costs: with loans 0.3% a year cheaper it is $12.7 million, with loans 0.7% dearer $1.7 million. So we do not say who won after 97 years.

## All start years since 1927

| Years held | Periods | 3x has more money than the ordinary market | 3x: less than was put in | 3x: less than half | Typical ordinary | Typical 3x |
|---|---|---|---|---|---|---|
| 10 | 91 | 55 | 19 | 13 | $2,955 | $4,808 |
| 20 | 81 | **47** | 4 | 4 | $7,845 | $12,421 |
| 30 | 71 | 55 | 0 | 0 | $21,569 | $44,275 |

The start years for 20 years are 1927 to 2007. The last period of each row ends on 30 October 2026, two months short.

The four periods of 20 years with a loss began in 1927, 1928, 1929 and 1930.

**The verdict** was fixed before this count: "survived" if 3x wins at least 90% of the periods of 20 years, "busted" if it wins less than 50%, otherwise "not proven". It was 58%. With a start in every month it is 538 of 959, 56% (10 years: 658 of 1,079, 30 years: 623 of 839). With the real New York loan rates of that time, 45 of 81.

## Why three times the move is not three times the money

The fund goes back to 3x every evening.

| | Ordinary | 3x |
|---|---|---|
| Start | $100 | $100 |
| The market falls 10% | $90 | $70 |
| The market climbs back | $100 | **$93.33** |

Markets that go up and down eat it. Markets that go up day after day make it more than three times.

A fall of the whole market by 33.4% in one day would leave nothing. The worst day in our data is 19 October 1987: the market lost 17.4%, 3x lost 52.3%.

## How the fund is built

Every day: 3 x the market, minus 2 x the price of borrowed money, minus the fee.

- **Fee:** 0.9% a year, about as much as a real fund of this kind takes.
- **Borrowed money:** one-month treasury bills + 0.8% a year. We did not guess the 0.8%: with it the model on the S&P 500 ends where real funds did, with their dividends.

| Real fund | Days | $1 became, real | Model on the S&P 500 | Model on all US stocks |
|---|---|---|---|---|
| 3x S&P 500 | June 2009 - October 2026 | $135.8 | $133.5 | $117.6 |
| 2x S&P 500 | June 2006 - October 2026 | $19.0 | $19.0 | $18.7 |

The real funds follow the 500 largest companies, our market is all US stocks. The two differ a little, and three times a little becomes a lot.

What if the loans had another price?

| Above treasury bills | 1929: lowest | 1929: for good above $1,000 | 20 years: 3x wins, of 81 |
|---|---|---|---|
| 0.5% | $1.10 | 1957 | 47 |
| **0.8%** | $1.08 | 1958 | 47 |
| 1.0% | $1.06 | 1958 | 45 |
| 1.5% | $1.03 | 1975 | 43 |
| 2.0% | $0.99 | 1975 | 39 (this would be "busted") |
| New York loan rates of that time | $1.06 | 1974 | 45 |

## What we do not know

- **A real fund of 1929 might not have lived.** Its lenders or its owners could have closed it long before $1.08.
- Trading at the close every day at a fair price was hardly possible then. We do not count that cost.
- The periods overlap. 81 periods of 20 years are not 81 separate tests, there are only about five that do not share years.
- It is one country, and one of the luckiest.
- We follow all US stocks. The biggest real funds follow the 500 largest companies, the Nasdaq 100 or one branch of business. The last two jump more.
- We had seen a rough count for seven purchase days, four of them close to those in the table, and for periods of ten years before we wrote the rules down. The periods of 20 years, which decide the verdict, we had not seen. An independent check then corrected how we say when the money was back, and three smaller things.

## Run it

```
pip install numpy
python triple.py
python triple.py --from 1929-09-03
python triple.py --from 1995-01-03 --to 2004-12-31
python triple.py --times 2
python triple.py --spread 2
python triple.py --fund
```

`--from` buys at the close of that day, or of the last trading day before it. The first run downloads three small files, then it takes a few seconds. The script stops at 30 October 2026, as the video does; change `LAST_DAY` for newer data. `--fund` puts the model next to a real 3x fund: they move together (0.996), but the fund follows only the 500 largest companies and its own dividends are not in that file.

## Data

- [Kenneth R. French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), copyright Eugene F. Fama and Kenneth R. French, made from CRSP. The authors let others use it for statistics, charts and figures, but not redistribute it. So the script downloads the files from their site, and there are no data files here. Please keep it so in your copy. We earn nothing from the video.
- [Call money rates in New York](https://fred.stlouisfed.org/series/M13001USM156NNBR), National Bureau of Economic Research, from FRED.
- The check against real funds uses the fund values published by the fund company and the S&P 500 with dividends.

This is research, not investment advice.
