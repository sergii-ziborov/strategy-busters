# 012. Gold, bananas or stocks: where did $1,000 grow?

<a href="https://www.youtube.com/shorts/4ovOlX7cEqw"><img src="cover.png" width="270" alt="Gold or bananas? $1,000 in 1980, sold in 2000: gold $421, bananas $1,200"></a>

**Video:** [Gold vs Bananas vs Stocks: $1,000 Since 1980](https://www.youtube.com/shorts/4ovOlX7cEqw) (67 seconds). [All tests](../README.md)

## Answer

**$1,000 put into gold in January 1980 was $421 in January 2000. The same money in bananas was $1,200.** Of the 59 other prices in the list of the World Bank, 53 did better than gold and 6 did worse.

That start is unfair to gold: January 1980 was a famous peak. Gold was back at that price only in May 2006, after 26 years, and above it for good since September 2007. So we tried every start month since September 1971.

**"Hold gold long enough and it beats stocks": busted.** Over 20 years gold was ahead 58 times of 422. Over 30 years, not once in 302.

And bananas were ahead of gold in 112 of the 422 periods of 20 years, more than one in four.

> **Nobody can store bananas for 20 years.** This compares prices, it is not an investment. It is not a forecast and not advice.

## $1,000, three ways to choose the start and the end

| | January 1980 to January 2000 | January 1980 to October 2026 | January 2000 to October 2026 |
|---|---|---|---|
| US stocks with dividends | **$23,568** | **$215,958** | $9,163 |
| US stocks, dividends spent | $12,594 | $73,789 | $5,859 |
| Treasury bills | $3,783 | $6,293 | $1,663 |
| Consumer prices | $2,170 | $4,338 | $1,999 |
| Chicken | $1,707 | $2,453 | $1,438 |
| Shrimps | $1,381 | no price | no price |
| **Bananas** | **$1,200** | $2,950 | $2,458 |
| Tea | $1,095 | $1,704 | $1,557 |
| Oil | $649 | $2,782 | $4,289 |
| Coffee, Arabica | $643 | $1,942 | $3,020 |
| **Gold** | **$421** | $6,081 | **$14,454** |
| Silver | $134 | $1,465 | $10,962 |

- From January 1980 to January 2000 **not one of the 60 prices** kept up with consumer prices, or with treasury bills.
- From January 1980 to October 2026 one of 56 was ahead of treasury bills: natural gas in Europe.
- From January 2000 gold and silver were ahead of stocks. We say that too.

## Every start month since September 1971

| Who is ahead | 10 years | 20 years | 30 years |
|---|---|---|---|
| Gold ahead of stocks | 139 of 542 | **58 of 422** | **0 of 302** |
| Bananas ahead of gold | 209 of 542 | **112 of 422** | 30 of 302 |
| Bananas ahead of stocks | 86 of 542 | 3 of 422 | 0 of 302 |
| Gold ahead of consumer prices | 308 of 541 | 266 of 421 | 254 of 301 |
| Gold ahead of stocks whose dividends are spent | 182 of 542 | 166 of 422 | 3 of 302 |

We start in September 1971 because the dollar was tied to gold until August 1971.

**The verdict** was fixed before this count: "survived" if gold is ahead in at least 90% of the periods of 20 years, "busted" if in less than 50%, otherwise "not proven". It was 14%. With January starts only it is 5 of 35, also 14%.

Even against consumer prices gold is not safe over 20 years: it fell behind in 155 of 421 periods. Over 30 years it did better, ahead in 254 of 301.

## "But gold beat stocks since 1971"

$1,000 from September 1971 to October 2026:

| | |
|---|---|
| Gold | $97,738 |
| US stocks, dividends spent | $87,080 |
| US stocks, dividends put back into stocks | **$356,472** |

A chart of a stock index usually leaves the dividends out. Gold pays none, stocks do. With a start in January 1973 gold is behind even without the dividends: $63,154 against $74,728.

## Is the banana result luck?

Banana prices jump: $0.35 a kilogram in December 1999, $0.48 in January 2000. So we checked.

- Starts in every month from January 1978 to December 1982: bananas are ahead of gold after 20 years in 53 of 60.
- The average of the whole year 1980 against the average of the whole year 2000: gold $459, bananas $1,129.

So the size depends on the month, the winner around 1980 hardly does.

## What we do not know

- Bananas rot, chickens die, oil needs a tank, gold needs a safe. No storage cost is counted, and no taxes, trading costs or fund fees.
- These are prices of big trade lots, not of a shop. The banana price is for US ports. For some things the World Bank changed the exact product over the years.
- The list has several prices for one thing. Among the 60 are four rows for tea (three auctions and their average) and three for oil (two kinds and an average). We count rows. With one tea and one oil, 48 of 54 others did better than gold and 6 did worse.
- The chicken price is American until August 2021 and Brazilian after, with a fall of 23% at the change. The race from 1980 to 2000 is not touched by it.
- The periods overlap. 422 periods of 20 years are not 422 separate tests, there are fewer than three that do not share years.
- It is one country, and one of the luckiest for stocks.
- We had seen a rough count for six start months before we wrote the rules down. The periods of 20 years, which decide the verdict, we had not seen. An independent check then found two mistakes of ours: we had called January 1980 "the top" without saying of which time, and our script had left out cotton. Both are corrected, the verdict did not change.

## Run it

```
pip install numpy
python bananas.py
python bananas.py --from 1980-01 --to 2000-01
python bananas.py --from 2000-01 --all
python bananas.py --from 1971-09
python bananas.py --from 1980-01 --thing silver
python bananas.py --thing "Coffee, Arabica"
python bananas.py --list
```

The first run downloads six files, then it takes a few seconds. The script stops at October 2026, as the video does; change `LAST` for newer data. If the World Bank moves its file, take the new address from the [Pink Sheet page](https://www.worldbank.org/en/research/commodity-markets) and put it into `BANK`.

## How it is counted

- All prices are monthly averages in dollars, not corrected for inflation. Stocks and bills are averaged over the days of the month too, so everything is treated alike.
- Stocks are all US stocks, weighted by size, dividends put back.
- "Dividends spent" takes the dividends out with two French files of the same stocks, one with and one without them.
- Consumer prices have no value for October 2025, so one period is missing there.

## Data

- [World Bank Commodity Price Data (The Pink Sheet)](https://www.worldbank.org/en/research/commodity-markets), updated 2 December 2026. The World Bank [lists its commodity prices](https://datacatalog.worldbank.org/search/dataset/0038238/commodity-prices-history-and-projections) under CC BY 4.0.
- [Kenneth R. French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), copyright Eugene F. Fama and Kenneth R. French, made from CRSP. The authors let others use it for statistics, charts and figures, but not redistribute it. So the script downloads the files from their site, and there are no data files here. Please keep it so in your copy. We earn nothing from the video.
- [Consumer prices](https://fred.stlouisfed.org/series/CPIAUCNS), US Bureau of Labor Statistics, from FRED.

This is research, not investment advice.
