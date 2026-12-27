# 003. Nine trading rules invented before 1950: do they still work?

<a href="https://www.youtube.com/shorts/rzKYLsve_ew"><img src="cover.png" width="270" alt="Watch the video: nine trading rules from before 1950, do they still work?"></a>

**Video:** [9 Trading Rules From Before 1950: Do They Still Work?](https://www.youtube.com/shorts/rzKYLsve_ew) (78 seconds). [All tests](../README.md)

## Answer

**Jumping in and out of the market: busted.** In the last ten years all six rules of this kind earned less than simply holding all US stocks, even without trading costs.

**Buying last year's winners: survived.** $1,000 became $5,326, and holding all stocks gave $4,120. But in the ten years before that, [all nine rules, the winners too, lost to the market](#the-ten-years-before-all-nine-lost-to-the-market).

> **!!! This is a calculation, not a real account.** The rules need real US stocks, hundreds at once, and many of them are small and hard to buy. [Not everyone can repeat this](#not-everyone-can-repeat-this).

## Then and now

Growth a year after costs. In brackets: the difference to holding all stocks.

| Year | Rule | Aug 1927 – Dec 1949 | the same without costs | Nov 2016 – Oct 2026 | $1,000 in these ten years |
|---|---|---|---|---|---|
| | **Just hold all stocks** | **5.3%** | **5.3%** | **15.2%** | **$4,120** |
| 1922 | Dow Theory | 6.6% (+1.3) | 8.5% | 9.6% (-5.6) | $2,508 |
| 1923 | Buy new highs | 5.5% (+0.2) | 6.7% | 8.2% (-7.0) | $2,192 |
| 1930 | Skip Mondays | -46.5% (-51.8) | 17.7% | 6.1% (-9.1) | $1,808 |
| 1934 | Cheap stocks | 1.9% (-3.4) | 3.0% | 17.7% (+2.5) | $5,103 |
| 1934 | Day before a holiday | -11.7% (-17.1) | 4.8% | 3.2% (-12.0) | $1,377 |
| 1935 | Sell in May | 0.3% (-5.0) | 2.0% | 8.2% (-7.1) | $2,191 |
| 1935 | 200-day average | 3.6% (-1.7) | 8.9% | 12.6% (-2.6) | $3,277 |
| 1937 | Last year's winners | 2.2% (-3.1) | 11.5% | 18.2% (+3.0) | $5,326 |
| 1942 | Small companies in January | 10.1% (+4.8) | 16.1% | 15.9% (+0.7) | $4,372 |

How many of the nine beat the market?

| Period | After costs | Without costs |
|---|---|---|
| Aug 1927 – Dec 1949 | 3 | 6 |
| 1950 – Oct 2026 | 2 | 4 |
| Nov 2006 – Oct 2016 | 0 | 3 |
| Nov 2016 – Oct 2026 | 3 | 3 |

### The ten years before: all nine lost to the market

November 2006 to October 2016, after costs. Nobody ended below the starting $1,000, but every rule made less than simply holding all stocks.

| Year | Rule | Growth a year | To the market | $1,000 became | Worst fall |
|---|---|---|---|---|---|
| | **Just hold all stocks** | **7.0%** | | **$1,969** | **-50%** |
| 1922 | Dow Theory | 5.4% | -1.6 | $1,690 | -14% |
| 1923 | Buy new highs | 0.9% | -6.1 | $1,090 | -17% |
| 1930 | Skip Mondays | 3.4% | -3.6 | $1,403 | -42% |
| 1934 | Cheap stocks | 0.5% | -6.5 | $1,047 | -70% |
| 1934 | Day before a holiday | 0.8% | -6.2 | $1,083 | -6% |
| 1935 | Sell in May | 6.5% | -0.5 | $1,885 | -30% |
| 1935 | 200-day average | 6.3% | -0.7 | $1,845 | -21% |
| 1937 | Last year's winners | 6.6% | -0.4 | $1,900 | -52% |
| 1942 | Small companies in January | 6.9% | -0.1 | $1,957 | -51% |

So a rule that won in the last ten years is not a rule that always wins. The worst falls here are seen on month ends. To repeat: `python old_rules.py --from 2006-11 --to 2016-10`.

**What the Dow Theory was really good at.** In the crash that began in 1929 the market lost 84%. The worst fall of the Dow Theory in 1927-1949 was 36%, and it earned about the same as the market. In the last ten years: 25% against 34%, but for this calm you paid 5.6% a year.

**Why did the rules lose now?** The market went up in 82 months of 120. The Dow Theory was in stocks 77% of the time, Sell in May 49%, the day before a holiday 4%.

## Not everyone can repeat this

How many companies you would have to hold at the same time:

| | January 1927 | October 2026 |
|---|---|---|
| All US stocks, "the market" in our test | about 500 | about 3,400 |
| 1937, last year's winners | 47 | 400 |
| 1934, cheap stocks | 43 | 474 |
| 1942, the smallest companies, every January | 51 | 1,284, on average worth only $140 million |

- **In 1927 one person could not buy all stocks in one order.** There was no fund for the whole market. So even "simply holding" was hard then.
- **The winners change all the time.** By our estimate 30% of the basket is replaced every month. Today that is about 120 companies out and 120 in.
- **Small companies are hard to buy and to sell.** Few shares are traded, and your own order moves the price. We count 2.5 times the normal cost for them in January. The real cost can be higher.
- **The six rules that jump in and out are easier today:** one fund of all US stocks is enough. But you need a broker with access to US stocks, and every sale with a profit can be taxed. We do not count taxes.

## What we do not know

- **No winner is proven.** The best difference of the last ten years has a t value of 0.8. People usually ask for 2 or more.
- **Cheap stocks won thanks to 2026.** Without it they were 2.6% a year behind the market. Small companies in January won thanks to 2021, and last year's winners were almost level with the market without 2024 (+0.3%).
- **Winners are not always winners.** After costs they beat the market in 27 of 66 periods of ten calendar years that ended in 1960-2025.
- **The old costs are our estimate:** 0.5% for one purchase or sale to 1929, 1% to 1933, 0.8% to 1949, more for small companies. With half of these costs five rules win before 1950, with double costs none does. The last ten years do not depend on this.
- **The Dow Theory has no exact formula.** We use new highs and lows of 63 trading days. We tried eight lengths from 21 to 252 days: the result before 1950 goes from -4.2% to +2.1% a year against the market. In the last ten years it is behind with every length.
- Most of the rules became known in the middle of the first period. So for them 1927-1949 is partly the past in which people noticed the rule.
- A person who buys only some of the companies of a group gets another result than the group.

## Run it

```
pip install numpy
python old_rules.py
python old_rules.py --free
python old_rules.py --from 2006-11 --to 2016-10
```

The first run downloads 3 MB and takes about 15 seconds, then 3 seconds. `--free` removes trading costs.

## The rules

1. **1922, Dow Theory.** Stocks and transport must confirm each other. Buy when the last break of both is a new 63-day high, leave when it is a new low for both. From W. P. Hamilton, *The Stock Market Barometer*; the idea goes back to Charles Dow.
2. **1923, buy new highs.** Buy at a 52-week high, leave at a 50-day low. After E. Lefèvre, [*Reminiscences of a Stock Operator*](https://www.gutenberg.org/ebooks/60979): "stocks are never too high for you to begin buying". The exact numbers are ours.
3. **1930, skip Mondays.** Out of the market from the last close before Monday to the close of Monday. Later papers name F. C. Kelly, *Why You Win or Lose*.
4. **1934, cheap stocks.** The group with the lowest price against book value. A simple version of B. Graham and D. Dodd, *Security Analysis*; they looked at each company much closer.
5. **1934, the day before a holiday.** In stocks only on that day. [M. J. Fields, *Journal of Business*](https://ideas.repec.org/a/ucp/jnlbus/v7y1934p328.html).
6. **1935, sell in May.** In stocks from November to April. The *Financial Times* called it an old saying [in May 1935](https://www.tias.edu/docs/default-source/Kennisartikelen/ssrn-id2154873.pdf).
7. **1935, the 200-day average.** In stocks while the index is above it. H. M. Gartley, *Profits in the Stock Market*.
8. **1937, last year's winners.** The group with the best last 12 months, without the last one. [A. Cowles and H. Jones](https://tobin.yale.edu/sites/default/files/2022-08/cowles-posteriori37.pdf) counted: a stock that was better than most in one year was better again in the next year 1,200 times, and 635 times it was not.
9. **1942, small companies in January.** The smallest companies in January, all stocks in other months. [S. Wachtel, *Journal of Business*](https://econpapers.repec.org/RePEc:ucp:jnlbus:v:15:y:1942:p:184).

The years are those of the first well-known printed source we found. For numbers 3, 4, 5, 7 and 9 we read later papers about them, not the originals.

- A rule that looks at prices decides at one close and trades at the next close. A rule that needs only the calendar trades on the day itself.
- Money outside stocks earns the rate of treasury bills. Dividends are included in results, but not in the prices that the rules look at.
- The rules were written down before the results. After an independent check we corrected the year of the Dow Theory, the costs of January, days when the exchange closed without a holiday, and the dividends in the signals.

## Data

[Kenneth R. French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), copyright Eugene F. Fama and Kenneth R. French, made from CRSP. The authors let others use it for statistics, charts and figures, but not redistribute it. So the script downloads the files from their site, and there are no data files here. Please keep it so in your copy.

This is research, not investment advice.
