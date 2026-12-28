# 008. The unluckiest investor: he bought only at the top

<a href="https://www.youtube.com/shorts/umwq6muZxhI"><img src="cover.png" width="270" alt="Watch the video: the unluckiest investor, always at the top"></a>

**Video:** [The Unluckiest Investor: He Bought Only at the Top for 40 Years](https://www.youtube.com/shorts/umwq6muZxhI) (69 seconds). [All tests](../README.md)

## Answer

**You must find the right day: busted.** A person who bought US stocks at the highest close of every year for 40 years put in $40,000 and had $544,747. That is 16% less than an ordinary person who bought on the first day of every year.

**Waiting for years is what hurts.** The one who kept the money in treasury bills and bought only before crashes had 55% less.

> **This is history, not a promise.** It is one country, and one of the luckiest. The investors are invented.

## 40 years, $1,000 every year

1987 to 30 October 2026, all US stocks, dividends included, no taxes and no costs.

| Who | When they buy | Money | To the ordinary one |
|---|---|---|---|
| Perfect | the lowest close of every year | $708,659 | +9% |
| Ordinary | the first day of every year | $651,275 | |
| Unlucky | the highest close of every year | $544,747 | -16% |
| Unluckiest | saves in treasury bills, buys only on the last top before a fall of 25% or more: 1987, 2000, 2007, 2020, 2021 | $294,639 | -55% |
| No stocks | only treasury bills | $66,337 | -90% |

**Inflation.** The $40,000, put in every January, is $72,131 in prices of October 2026. So the treasury bills did not keep up with prices.

If a crash is a fall of 30% or more, 2021 is not in the list and the unluckiest has $294,202.

## When it did not work

The unlucky one, every start year since 1927:

| Years | Periods | Of the ordinary result, typical | At the worst | Better than treasury bills | Less than was put in | The same after inflation |
|---|---|---|---|---|---|---|
| 10 | 91 | 85% | 74% | 77 | **6** | 13 |
| 20 | 81 | 85% | 79% | 76 | 0 | 6 |
| 30 | 71 | 85% | 79% | 71 | 0 | 0 |
| 40 | 61 | 84% | 80% | 61 | 0 | 0 |

The six bad periods of ten years began in 1928, 1932, 1965, 1966, 1999 and 2000.

**The verdict** was fixed before the final count: "busted" if the unlucky one beats treasury bills in at least 90% of the periods of 20 years and keeps at least 80% of the ordinary result. It was 94% and 85%. The unluckiest one would not pass: 70% and about half.

## What we do not know

- **Other countries.** The USA did better than most. A market that never comes back would change everything.
- **The periods overlap.** 91 periods of ten years are not 91 separate tests, there are only about nine that do not share years.
- We look only at the end of each period. On the way the unlucky one was sometimes below the money put in: on 10% of the days in a typical period of 20 years, and on 48% of the days in the worst one.
- The highest day of a year and the top before a crash are known only later. Nobody can really be so lucky or so unlucky.
- 2026 is not finished: its highest and lowest days are those up to 30 October.
- We had seen a rough first count before we wrote the rules down. An independent check then corrected how we count inflation and what we say about bad luck.

## Run it

```
pip install numpy
python unlucky.py
python unlucky.py --from 1960 --to 1999
python unlucky.py --fall 30
python unlucky.py --days
```

The first run downloads three small files, then it takes a few seconds. The script stops at 30 October 2026, as the video does; change `LAST_DAY` for newer data.

## Data

- [Kenneth R. French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), copyright Eugene F. Fama and Kenneth R. French, made from CRSP. The authors let others use it for statistics, charts and figures, but not redistribute it. So the script downloads the files from their site, and there are no data files here. Please keep it so in your copy. We earn nothing from the video.
- Consumer price index for all urban consumers, US Bureau of Labor Statistics, from [FRED](https://fred.stlouisfed.org/series/CPIAUCNS).

This is research, not investment advice.
