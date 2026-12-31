# 024. $100 in a box: who won 2026, who lost, and what looks promising?

<a href="https://www.youtube.com/shorts/llpaY1CkuJg"><img src="cover.png" width="270" alt="2026, $100 in a box: Moderna $881, WLFI $5"></a>

**Video:** [$100 in a Box for 2026: One Became $881, One Became $5](https://www.youtube.com/shorts/llpaY1CkuJg) (68 seconds). [All tests](../README.md)

## Answer

Imagine $100 in every box on 31 December 2025. We opened them at the prices of 30 December 2026.

| Box | Inside | What happened |
|---|---|---|
| **Moderna**, the best stock of the S&P 500 | **$881** | Its personal cancer vaccine, made with Merck, passed a big skin cancer trial in August. It is [not approved yet](https://www.merck.com/news/merck-and-moderna-receive-u-s-fda-priority-review-for-intismeran-autogene-plus-keytruda-pembrolizumab-as-adjuvant-therapy-for-completely-resected-stage-iib-iv-melanoma/) |
| **Sandisk** | **$288** | $984 at the close of 25 June: AI needed more memory than the factories made. Then came the fear that the [shortage ends](https://www.fool.com/investing/2026/12/24/where-will-sandisk-stock-be-by-the-end-of-2027/) |
| **Hyperliquid**, the best of the 50 biggest coins | **$260** | Only 5 of these 50 coins went up. The others: Zcash $190, NEAR $169, Algorand $107, TRON $101 |
| S&P 500 | $107 | |
| Gold | $81 | A rush in January, then higher interest rates and a strong dollar |
| Nvidia | $73 | Doubts about AI spending, and a [troubled autumn](https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html) at the top of the company |
| Bitcoin | $57 | Higher rates and money leaving the funds |
| **FICO**, the worst stock of the S&P 500 | **$36** | A cheaper rival was let into mortgage credit scores. Its profit still grew. Another company, FIS, was almost as low: also $36 |
| **World Liberty Financial (WLFI)**, the second worst of the 50 biggest coins | **$5** | The crypto project of the Trump family. It fell most of the year. In November a [loan against its own coin](https://www.disruptionbanking.com/2026/12/03/world-liberty-financial-crypto-meltdown/) came close to forced selling, and the company repaid it on 1 December |

The reasons are what the press says. Nobody can prove why a price moved.

> This is history, not a forecast and not advice.

## What looks promising for 2027?

We do not know, and we checked how well others knew. We read 11 full "best stocks for 2027" lists and 5 partial ones, plus one report about coins. The names that repeat, one vote for each publisher: Amazon 6, Microsoft, Alphabet and Broadcom 5 each. All of them are in [lists_2027.csv](lists_2027.csv), so anybody can count them in a year.

**Last year's lists.** We found eight full lists of the best stocks for 2026 and bought every stock in them for the same sum on 31 December 2025:

| List | 2026 | The market made 8.3% |
|---|---|---|
| Dan Ives, 5 AI stocks | +32.0% | beat |
| Barron's | +16.1% | beat |
| UBS | +4.1% | lost |
| Motley Fool, Adria Cimino | -6.3% | lost |
| Citi | -9.3% | lost |
| Motley Fool, Jennifer Saibil | -14.0% | lost |
| Jefferies, 6 internet stocks | -19.1% | lost |
| Kiplinger | -25.3% | lost |

**Two of eight beat the market. Moderna was on none of them.** $100 split between all eight became $97, in the S&P 500 $108.

## And if you just buy last year's champion?

This is not in the video. The best stock of the S&P 500 of every year since 2010, held for one more year: 13 of 16 rose again and 11 of 16 beat the market. It looks strong, but if each year were a coin toss, 11 or more of 16 would come up about once in ten tries. Netflix lost 61% in 2011. Sandisk's gain of 2025 is counted from its listing in February. **Not proven.**

## How the count was made

- Prices: the close of 31 December 2025 against 30 December 2026. The last day of 2026 is not in, because the video was made before the US market closed. Boxes are counted without dividends, lists with dividends.
- Coins: the 50 biggest on 31 December 2025, without stablecoins and gold coins. The list was made a year ago, so dead coins are in it. The worst was MYX: from $3.82 to about $0.03, so $100 became less than $1 (end price from CoinGecko). It is not in the video.
- Smaller coins moved more: Venice Token went from the 408th place to about 22 times its price. We do not count it as a big coin.
- Stocks: the companies that are in the S&P 500 at the end of 2026.
- Lists: published from 13 to 30 December 2025, every name visible. We looked for lists before we looked at their results.
- **Left out:** Bank of America's list, because it was made for one quarter only. Its nine buys made 8.0% in the full year, also a little less than the market. Morgan Stanley, Goldman Sachs and JPMorgan, because we could see only a part. Barron's also had a second list, a screen of analysts' favourites. The press says it lost about 21%, but we did not find all its names in time.
- Three companies left the market or split. Exact Sciences was bought at $104.91 and Roku at $160.52: we count the last price, then cash. Madison Square Garden Sports split into the Knicks and the Rangers: we count both.

## What we do not know

- Eight lists in one year say nothing about the skill of one author. The year before, the ten stocks of Barron's also beat the market, by its own count.
- Two of the lists hold only technology or internet stocks, so comparing them with the whole market is a bit unfair, in both directions.
- Barron's beat the market thanks to one stock. Without Madison Square Garden Sports the other nine made 8.2%, about the same as the market.
- We surely missed some lists.

## Run it

```
python year.py
python year.py --lists
python year.py --champions
```

No installation is needed. The numbers are in [boxes.csv](boxes.csv), [lists_2026.csv](lists_2026.csv), [lists_2027.csv](lists_2027.csv) and [champions.csv](champions.csv). Found a mistake or a list we missed? Open an issue.

This is research, not investment advice.
