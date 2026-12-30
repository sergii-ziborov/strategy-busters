# 020. We bought only stocks with funny tickers

<a href="https://www.youtube.com/shorts/4kf0pv9zTe8"><img src="cover.png" width="270" alt="$1,000 became, 2016 to 2026: S&P 500 fund $3,600, funny stocks $2,300"></a>

**Video:** [We Bought Only Stocks With Funny Names: CAKE, BOOM, WOOF](https://www.youtube.com/shorts/4kf0pv9zTe8) (70 seconds). [All tests](../README.md)

## Answer

Every US stock has a short code, a ticker. Some of them are funny words: CAKE, BOOM, WOOF, YUM, LAZY. We bought only those, every January from 2016, for equal money. It is a test on past prices, no real money.

$1,000 became **$2,282** by 27 November 2026. In an S&P 500 fund it became **$3,623**. Both without dividends.

Are they at least better than random stocks? A typical random portfolio of as many stocks had $2,048. The funny one was ahead of 69 of 100 random ones. That can be luck.

**"Stocks with funny tickers beat the market": busted, since 2016.**

> This is history, not a forecast and not advice. The words are not a list to buy.

## Who decided what is funny?

Not we. Three AI judges read the tickers, each alone, sorted by the alphabet, without company names, prices or dates.

1. The first three marked everything that could be funny in 5,763 tickers. They were far too generous (they liked plain company names too), so their marks became only a list of 833 candidates.
2. Three new, stricter judges read the candidates. A ticker is in if at least two of these three marked it: **105 words**.

The list was frozen before the first price was read. The stricter second round was added after the first, also before any price was read. The second-round votes are in [data/words.csv](data/words.csv).

An AI may know which company is behind a ticker. We told the judges to look only at the letters, but we cannot look into their heads.

## Year by year

| Year | Funny stocks held | Funny | Typical random portfolio | S&P 500 fund | Random ones behind |
|---|---|---|---|---|---|
| 2016 | 53 | +29% | +20% | +13% | 95% |
| 2017 | 50 | +14% | +13% | +19% | 54% |
| 2018 | 55 | -7% | -12% | -7% | 85% |
| 2019 | 52 | +19% | +20% | +30% | 41% |
| 2020 | 39 | +28% | +17% | +14% | 84% |
| 2021 | 53 | +20% | +15% | +30% | 75% |
| 2022 | 61 | -26% | -21% | -20% | 12% |
| 2023 | 60 | +12% | +9% | +24% | 70% |
| 2024 | 50 | +10% | +10% | +24% | 50% |
| 2025 | 47 | +4% | +11% | +17% | 17% |
| 2026, to 27 November | 40 | -2% | -1% | +7% | 41% |

**Why did even random stocks lose to the fund?** We put the same money into small and big companies. The fund puts more into the big ones, and in these years the big ones won. Only 35 of 10,000 random portfolios had more than the fund.

## Other ways to count

| Version | Funny | Typical random | Fund | Random ones behind |
|---|---|---|---|---|
| **The main one** | $2,282 | $2,048 | $3,623 | **69%** |
| All three judges smiled | $2,552 | $2,038 | $3,623 | 82% |
| At least one judge smiled | $2,248 | $2,061 | $3,623 | 68% |
| Start in April | $2,122 | $2,269 | $3,520 | 38% |
| Start in July | $1,854 | $2,089 | $3,472 | 29% |
| Start in October | $1,966 | $1,902 | $3,375 | 56% |
| Since 2018 | $1,562 | $1,512 | $2,710 | 56% |
| Price from $20 | $2,839 | $2,442 | $3,623 | 76% |
| Vanished for an unknown reason: zero | $2,255 | $1,935 | $3,623 | 76% |

The funny stocks lost to the fund in every version, and in no version were they ahead of 95% of the random portfolios. The words were judged from the January lists only. Every year without its best stock: $1,672. Without its worst: $2,729.

**Only CAKE, BOOM and WOOF?** We drew three words of our 105 by chance, 10,000 times: typically $1,338, and only 15 of 100 draws had more than the fund. (In a year without any of the three the money waits as cash.) The three words from the start of the video were such a lucky draw: $5,113. We chose them for the sound, but with one to three stocks a year the result is a lottery ticket. So if you try your own few words and win, do not believe it yet.

**Food or animals?** Just for fun, made after the main count, but only from the words. 24 words of food and drink: $2,718. 22 words of animals: $2,531. The other words: $2,089. With 7 to 15 stocks a year this proves nothing.

## The older study

- A. Head, G. Smith and J. Wilson, "Would a stock by any other ticker smell as sweet?": clever tickers against the US market.
- G. Smith, N. Baer and E. Barry, "[The Name Game](https://scholarship.claremont.edu/pomona_fac_econ/5)", 2019.

In [Smith's own words](https://mindmatters.ai/2019/10/a-baby-a-geek-and-a-cow/) clever tickers made 24% a year from 1984 to 2005 and the market 12%, and 13% against 5% from 2006 to 2018. We could read only the summaries and not the full papers. Our words and rules are different and our years only overlap from 2016 to 2018, so this is not a repeat of their study. In these three years our funny stocks were ahead of the fund too, and they were level with it as late as 2022.

## The rules

- The list: ordinary shares traded in the USA with a price of $5 or more and at least half a year of history, about 1,800 to 3,100 every January. The same list as in [test 010](../010-ai-monkeys).
- First trading day of January: sell everything, buy all funny tickers of that day for equal money. If a stock has no price on that day, the next known price within 20 trading days counts. A company with a price more than 5 trading days old is not bought.
- 0.1% for everything bought and for everything sold.
- A company that vanished: takeover, the last price. Bankrupt, zero. Unknown, the last price.
- **The verdict** was fixed before the count: "survived" if the funny portfolio has more than the fund and more than 95% of the random ones. "Busted" if it has less than the fund. Otherwise "not proven". From test 010 we knew that random stocks do badly against the fund, so "busted" was likely.

## Run it

```
pip install numpy
python funny.py
python funny.py --words LION OWL FOX
python funny.py --votes 3
python funny.py --month 7
python funny.py --since 2018
python funny.py --price 20
python funny.py --zero
python funny.py --list
python funny.py --more
```

## Data

Closing prices and tickers from the [fails-to-deliver files of the SEC](https://www.sec.gov/data-research/sec-markets-data/fails-deliver-data), a public source of the US government, with splits corrected by us. A stock without a fresh price in these files, or with fewer than 40 prices in the year before, is not in the list of that January. This happened 96 times to funny stocks from $5, also to well-known ones. With them the funny portfolio would have had about $2,094, still far below the fund. We looked at every split and every big one-day move of the funny stocks and corrected one: a company that left bankruptcy in September 2025 gave 0.008352 new shares for an old one (and some more in 2026, which changes the result by about $1). Other splits in the list of all stocks may still be wrong. Shares of a new company that holders got as a gift (a spin-off) are not counted. A few foreign companies and one or two depositary receipts slipped into the list, for example BUD. Three times a stock had been taken over or renamed a few days before the purchase; it counts with a growth of about zero.

No dividends, for the stocks and for the fund. No taxes. This is research, not investment advice.
