# 013. Every big crash since 1929: how long to get your money back?

<a href="https://www.youtube.com/shorts/nGzkKl7GQwM"><img src="cover.png" width="270" alt="Bought at the top in 1929: money back after 15 years, with $100 more every month after 4"></a>

**Video:** [Every Big Crash Since 1929: How Long to Get Your Money Back?](https://www.youtube.com/shorts/nGzkKl7GQwM) (69 seconds). [All tests](../README.md)

## Answer

You put $1,000 into US stocks at the very top, right before a crash. After 1929 it took **15.3 years** until the $1,000 was back.

If you also bought for **$100 every month**, all the money was back after **3.8 years**, for the first time. In all ten crashes since 1929 it took less than four years to be back for the first time. To be back for good, four of the ten took more than five years.

**"Keep buying, and your money is back in five years": survived**, 10 times of 10, in plain dollars and after inflation. But read the three catches.

> **This is history, not a promise.** It is one country, and one of the luckiest.

## All ten crashes

A crash is a fall of 25% or more from the highest close so far. All US stocks, dividends put back in, no taxes and no costs. Years from the worst day until all the money put in was back for the first time.

| Bought at the close of | Stocks fell | Only once | $100 a month | Only once, after inflation | $100 a month, after inflation |
|---|---|---|---|---|---|
| 3 September 1929 | 84% | **15.3** | **3.8** | 7.5 | 3.7 |
| 29 May 1946 | 28% | 3.5 | 1.9 | 4.6 | 3.4 |
| 12 December 1961 | 28% | 1.5 | 1.1 | 1.7 | 1.1 |
| 29 November 1968 | 37% | 2.4 | 2.1 | **14.4** | 2.3 |
| 11 January 1973 | 48% | 4.0 | 2.4 | 10.3 | 3.5 |
| 25 August 1987 | 33% | 1.7 | 1.4 | 1.9 | 1.4 |
| 24 March 2000 | 49% | 6.6 | 3.7 | 13.0 | 3.8 |
| 9 October 2007 | 55% | 4.4 | 2.2 | 5.3 | 2.3 |
| 19 February 2020 | 34% | 0.5 | 0.3 | 0.5 | 0.3 |
| 8 November 2021 | 25% | 2.1 | 1.6 | 2.6 | 1.7 |

The crash of 1937 is not in the list, because stocks had not been back at the top of 1929 yet. It is a part of the first one. Counted alone, with $100 a month from the top of March 1937, the money was back for the first time after 1.7 years.

After inflation 1929 looks better, because prices fell in the 1930s. And 1968 looks much worse, because they rose in the 1970s.

## Catch 1: most of the money was not there on the worst day

By June 1933 the one who kept buying had put in $1,000 at the top and $4,500 after it. Of these $4,500, $3,400 came before the lowest day and fell too, but only from a lower price. So a part of the short wait is simply new money, and it depends on how much you add:

| After 1929 | $0 | $10 a month | $50 a month | $100 a month | $200 a month |
|---|---|---|---|---|---|
| Years | 15.3 | **6.3** | 3.8 | 3.8 | 3.7 |

With $10 a month the claim would not survive: 1929 took 6.3 years and 2000 took 5.3. After inflation the worst is then 1973 with 7.7.

## Catch 2: back does not mean back for good

After June 1933 the one with $100 a month was below the money put in again and again, on more than half of the days until May 1935, for a few weeks in 1938, and for the last time in spring 1942.

Years until the money was back **for good**:

| Bought in | 1929 | 1946 | 1961 | 1968 | 1973 | 1987 | 2000 | 2007 | 2020 | 2021 |
|---|---|---|---|---|---|---|---|---|---|---|
| Only once | 15.4 | 3.5 | 2.0 | 7.1 | 5.3 | 3.2 | 11.7 | 5.1 | 0.6 | 2.2 |
| $100 a month | 12.7 | 3.1 | 13.1 | 7.0 | 3.0 | 3.1 | 9.5 | 4.0 | 2.7 | 2.0 |

A long number here is usually the next crash. The one who began in 1961 was below again in 1974. By this measure five years were not enough in 4 of 10 crashes. After inflation in 5 of 10, and the longest is 20.7 years, for the one who began in 1961.

## Catch 3: only the USA

Some other countries did much worse. The Nikkei 225 index of Japan was back at its top of December 1989 only in February 2024, without dividends. A market that does not come back would change everything.

## "But it took 25 years after 1929"

You may have heard 25 years. That number leaves the dividends out. If every dividend is spent, one purchase at the top of 1929 is back after 25.0 years. With the dividends put back in, 15.3.

## How the verdict was made

The rule was fixed before this count: "busted" if any crash took more than five years in plain dollars with $100 a month, "survived" if all took at most five years in plain dollars and after inflation, otherwise "not proven". The longest was 3.8 years both ways.

"Back" is the first close after the lowest day at which all the money is worth at least everything put in. We chose that before the count too. We had already seen a rough count for six of the ten crashes in plain dollars. The rest, and everything after inflation, we had not seen.

The highest day before a crash is known only later. Nobody buys exactly there.

## Run it

```
pip install numpy
python crashes.py
python crashes.py --monthly 10
python crashes.py --fall 20
python crashes.py --from 2007-10-09
python crashes.py --spend
```

The first run downloads three small files (`--spend` two more), then it takes a few seconds. In every cell the first number is the first time, the second is for good. The script stops at 30 October 2026, as the video does; for newer data change `LAST_DAY` and delete the `data` folder.

## Data

- [Kenneth R. French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), copyright Eugene F. Fama and Kenneth R. French, made from CRSP. The authors let others use it for statistics, charts and figures, but not redistribute it. So the script downloads the files from their site, and there are no data files here. Please keep it so in your copy. We earn nothing from the video.
- [Consumer prices](https://fred.stlouisfed.org/series/CPIAUCNS), US Bureau of Labor Statistics, from FRED.

This is research, not investment advice.
