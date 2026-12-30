# 016. Soybean oil beat Wall Street for 33 years

<a href="https://www.youtube.com/shorts/g8PW_utp8M4"><img src="cover.png" width="270" alt="$1,000 became: 1961 to 1994 oil rule $76,000, stocks $28,000; since then oil rule $6,000, stocks $29,000"></a>

**Video:** [Soybean Oil Beat Wall Street for 33 Years](https://www.youtube.com/shorts/g8PW_utp8M4) (76 seconds). [All tests](../README.md)

## Answer

A rule that looks only at the price of soybean oil made almost three times as much as US stocks from 1961 to 1994. Then it made about a fifth of what stocks made.

Over the whole 33 years, not every year: it was ahead in 17 of them.

**It was the luckiest of many tries. We tried 1,128 rules and showed you the best one.** 90 of them beat stocks before 1994. How many of these 90 beat stocks again after 1994? **None.**

**"A strategy that beat the market for 33 years will beat it again": busted.** When somebody shows you a beautiful past, ask how many rules they tried.

> This is history, not a forecast and not advice.

## The rule

If soybean oil was cheaper this month than last month, hold US stocks in the next month. If not, hold treasury bills.

| $1,000 at the start of each part | Feb 1961 to Jan 1994, where we searched | Feb 1994 to Oct 2026, the test |
|---|---|---|
| Always in stocks | $28,024 | **$28,759** |
| Soybean oil, lower than 1 month ago | **$75,748** | $6,127 |
| Copper, lower than 7 months ago | $67,603 | $5,042 |
| Copper, lower than 8 months ago | $62,252 | $6,448 |
| Lead, lower than 12 months ago | $51,085 | $7,506 |

The soybean oil rule was in stocks in half of all months. Most of its lead was made from 1973 to 1982.

**It also needs a perfect trade.** The average price of a month is known only when the month ends, and the World Bank publishes it a few days later. We count as if you traded at once. If you wait one month, the soybean oil rule makes $24,354 before 1994, less than stocks, and $7,652 after.

## How we found it

- 47 things from the price list of the World Bank: all that have a price in every month since January 1960. Oil, tea, bananas, copper, gold.
- For each one: is it lower, or higher, than 1, 2, 3 ... 12 months ago?
- 47 x 12 x 2 = **1,128 rules**. We took the best one.

## Pure nonsense works too

We put the monthly price changes of all things into a random order, so that they say nothing about stocks any more. Then we searched again, 1,000 times.

- At least one rule beat stocks from 1961 to 1994 in **1,000 of 1,000** tries.
- Typically 79 rules did it. With the real prices it was 90.
- The best nonsense rule typically made $59,466. In 96 of 1,000 tries it was as good as soybean oil or better.

So luck alone can give 90 winners when you try 1,128 times.

An independent check used gentler nonsense that keeps the slow moves of prices: it shuffled whole years, or moved the prices in time against stocks. Some rule won every time there too, typically about 66 rules.

## Does it depend on details?

| Version | Best rule | Search: rule | stocks | Test: rule | stocks | Winners of the search | Won again |
|---|---|---|---|---|---|---|---|
| **The main one, split in 1994** | Soybean oil, lower, 1 month | $75,748 | $28,024 | $6,127 | $28,759 | 90 | **0** |
| Every switch costs 0.1% | Copper, lower, 7 months | $64,304 | $28,024 | $4,781 | $28,759 | 77 | 0 |
| Split in 1981 | Copper, lower, 7 months | $11,618 | $4,728 | $29,338 | $170,452 | 240 | 0 |
| Split in 1987 | Soybean oil, lower, 1 month | $33,688 | $12,838 | $13,776 | $62,779 | 159 | 0 |
| Split in 2001 | Lead, lower, 5 months | $151,781 | $84,361 | $1,955 | $9,553 | 27 | 0 |
| Split in 2007 | Soybean meal, higher, 7 months | $213,983 | $104,598 | $3,953 | $7,705 | 24 | 0 |
| One month of waiting before the trade | Lead, lower, 4 months | $62,867 | $28,024 | $5,921 | $28,759 | 86 | 1 |
| Backwards: search 1994 to 2026, test 1961 to 1994 | Zinc, higher, 3 months | $32,443 | $28,759 | $12,359 | $28,024 | 2 | 0 |

The last two rows are not made by the script here. With costs of 0.1% soybean oil still made $63,518 before 1994, and $5,289 after.

**The verdict** was fixed before this count: "busted" if the best rule of the search is behind stocks in the test and at most 10% of the winners win again. "Survived" if the best rule wins again and at least half of the winners do. Otherwise "not proven".

## What we do not know

- **It was hard to win after 1994 for any such rule.** They sit in treasury bills about half of the time, and stocks grew a lot. Of all 1,128 rules only 2 beat stocks in the test. Any 90 of these rules would probably have given zero. So the zero is partly the work of a strong market, not only of luck in the search.
- **Maybe there was something real before 1994.** In the years of high inflation cheaper raw materials could be good news for stocks. The shuffled prices show only that luck alone could explain it.
- The World Bank changed its source for soybean oil in 1999, 2021 and 2025.
- The rules are not separate tests: copper 7 months ago and copper 8 months ago are almost the same.
- Some prices of the World Bank were almost fixed for years, for example oil in the 1960s. An unchanged price means bills.
- No taxes and, in the main numbers, no costs.
- We had seen a rough count before we wrote the rules down: soybean oil was the best, and none of the winners won again. The shuffled prices, the costs, the other splits and the backward search were new.

## Run it

```
pip install numpy
python soybean.py
python soybean.py --split 1987
python soybean.py --thing Copper --months 7 --when lower
python soybean.py --cost 0.1
python soybean.py --shuffle 1000
python soybean.py --list
```

The first run downloads two files, then it takes a few seconds. The script stops at October 2026, as the video does; for newer data change `LAST` and delete the `data` folder. If the World Bank moves its file, take the new address from the [Pink Sheet page](https://www.worldbank.org/en/research/commodity-markets) and put it into `BANK`.

## Data

- [World Bank Commodity Price Data (The Pink Sheet)](https://www.worldbank.org/en/research/commodity-markets), monthly average prices. The World Bank [lists its commodity prices](https://datacatalog.worldbank.org/search/dataset/0038238/commodity-prices-history-and-projections) under CC BY 4.0.
- [Kenneth R. French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), copyright Eugene F. Fama and Kenneth R. French, made from CRSP. The authors let others use it for statistics, charts and figures, but not redistribute it. So the script downloads the files from their site, and there are no data files here. Please keep it so in your copy.

This is research, not investment advice.
