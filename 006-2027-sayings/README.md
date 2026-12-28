# 006. Will 2027 be a good year? Six old Wall Street sayings

<a href="https://www.youtube.com/shorts/UPM395GQTgs"><img src="cover.png" width="270" alt="Watch the video: will 2027 be a good year? Six old Wall Street sayings tested"></a>

**Video:** [Will 2027 Be a Good Year? 6 Old Wall Street Sayings Tested](https://www.youtube.com/shorts/UPM395GQTgs) (78 seconds). [All tests](../README.md)

## Answer

**No saying can tell you.** Of six sayings two survived, two are busted and two are not proven. In any year at all, US stocks went up 75 times out of 99.

> **This is history, not a forecast.**

## The six sayings

All US stocks, dividends included, full years 1927-2025. No taxes and no trading costs: a saying is a statement about the market, not a trade.

| Saying | What happened | Compared with | t | Since 2007 | Verdict |
|---|---|---|---|---|---|
| **Friday the 13th** is a bad day | +0.10% a day, up 97 of 167 (58%) | other Fridays: +0.07%, up 58% | +0.2 | +0.38% against +0.04% | **busted** |
| **The full moon** is bad | +0.04% a day, up 54.5% of days | new moon: +0.06%, up 55.2% | -0.8 | +0.06% against +0.09% | **busted** |
| **As January goes, so goes the year** | after a good January, February to December made +12.4%, up 51 of 64 | after a bad one: +6.8%, up 24 of 35 | +1.4 | +13.9% against +9.7% | **not proven** |
| **The Santa rally**: the last 5 trading days of a year and the first 2 of the next | +1.56%, up 78 of 99 | any 7 trading days: +0.30%, up 59% | +5.2 | +0.60% against +0.33% | **survived** |
| **September** is the worst month | -0.79%, up 50 of 99 | other months: +1.11%, up 64% | -3.2 | -0.50% against +1.11% | **survived** |
| **The third year** of a US president's term is the best, like 2027 | +18.8% a year, up 24 of 25 | other years: +9.8%, up 51 of 74 | +2.1 | +13.0% against +12.5% | **not proven** |

## How a saying gets its verdict

We tried six sayings, so one of them can look good by luck. That is why the bar is a t value of 2.64 and not the usual 2.

- **Survived:** t of 2.64 or more over all years, and the same direction since the saying was printed and since 2007.
- **Busted:** t under 1, or the opposite direction.
- **Not proven:** everything between.

We had seen a rough first count before we wrote these conditions down. The conditions, the bar for six sayings and the years of print were new.

## What we do not know

- **The third year depends on 1931.** That year lost 44%. Without it t is 3.3 and the saying would survive. If you begin in 1950, all 19 third years went up. But since 2007 there were only five such years, and their average is almost the same as in other years.
- **24 of 25 needs dividends and all US stocks.** 2015 made only 0.2% and 2011 only 0.6%. On an index without dividends the count is lower.
- **Santa is weaker now.** Since 2007 the difference is too small to be sure.
- **A typical September is flat.** It went up 50 times out of 99. The bad average comes from a few very bad ones.
- **The full moon is close to our border.** With other widths of the window the t value can pass 1, and the verdict would be "not proven". We use the mean length of a lunar month; a check with exact moon times gave the same verdict.
- One hundred years of one country. The USA was one of the luckiest markets.

## Run it

```
pip install numpy
python sayings.py
python sayings.py --from 1950
python sayings.py --years
```

The first run downloads one file, then it takes a few seconds. With `--from` and `--to` the numbers are for your years; the verdict stays the one for all years.

## Where the sayings come from

The first printed sources we found. Only the novel we read ourselves; for the others we read later texts about them.

- **Friday the 13th:** T. W. Lawson, *Friday, the Thirteenth*, 1907, a novel about Wall Street. It calls the day a superstition that already existed.
- **The third year:** Y. Hirsch, *Stock Trader's Almanac*, first edition, about 1967.
- **The Santa rally and the January rule:** Y. Hirsch, 1972, printed in the *Stock Trader's Almanac* for 1973.
- **The full moon:** a study by F. J. Guarino, about 1978, known to us only from a list of books. Well-known paper: [K. Yuan, L. Zheng and Q. Zhu, 2006](https://personal.lse.ac.uk/yuan/papers/lunar.pdf).
- **September:** we found no early source. The script uses 1968 as its "in print" year, and that is our choice.

## Data

[Kenneth R. French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), copyright Eugene F. Fama and Kenneth R. French, made from CRSP. The authors let others use it for statistics, charts and figures, but not redistribute it. So the script downloads the file from their site, and there are no data files here. Please keep it so in your copy. We earn nothing from the video.

This is research, not investment advice.
