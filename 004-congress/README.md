# 004. Can you copy the stock trades of the US Congress?

<a href="https://www.youtube.com/shorts/ox-a5pnDlzg"><img src="cover.png" width="270" alt="Watch the video: can you copy the stock trades of the US Congress?"></a>

**Video:** [Copy Congress Stock Trades? We Tested 38,000 Purchases](https://www.youtube.com/shorts/ox-a5pnDlzg) (91 seconds). [All tests](../README.md)

## Answer

**Copy everyone in Congress: busted.** $1,000 that copied every reported purchase since January 2016 became $2,891. The S&P 500 made $3,794. The stocks that politicians **sold** did about the same as the stocks they bought: $3,011.

**Secret knowledge: not proven.** Since April 2020 a portfolio of only the ten largest purchases beat the market: $3,901 against $2,935. But the reports do not look like a secret. In 118 periods of one year since 2016 fresh reports beat reports that are **one year old** in 66, and the largest purchases beat the largest **sales** in 62. Almost a coin flip. Five giant technology stocks made 63% of the gain. If you start in May 2022, it is a little behind the market.

> **!!! The test assumes that you can buy real US stocks and follow their trades every week.** [Not everyone can](#not-everyone-can-repeat-this).

> **!!! The whole lead over the market rests on 2 of 157 members of Congress.**

| The ten largest purchases, $1,000 since April 2020 | Became | Ahead of the market, by last day |
|---|---|---|
| All 157 members | $3,901 | 68 of 68 |
| Without the second largest buyer | $2,908 | 67 of 68, but the lead is much smaller |
| Without both | $2,587 | **0 of 68** |
| The market: S&P 500 | $2,935 | |

A last day is the end of each month from April 2021. In the middle of these days the lead is 50% with all members and 15% without the second largest buyer. Without both the recipe is 10% behind. Without only the largest buyer $1,000 became $4,225, so the second one matters most.

## $1,000 became

| From, to 27 November 2026 | January 2016 | April 2020 | May 2022 |
|---|---|---|---|
| **The market: S&P 500** | **$3,794** | **$2,935** | **$1,771** |
| Nasdaq-100 | $6,259 | $3,550 | $2,105 |
| Everyone: all they bought | $2,891 | $2,699 | $1,528 |
| Everyone: all they sold | $3,011 | $2,769 | $1,571 |
| Big: the ten largest purchases | $4,202 | $3,901 | $1,712 |
| Big, every report one year late | $5,919 | $3,984 | $2,002 |
| Big: the ten largest sales | $5,055 | $4,296 | $2,083 |
| Big, pay in shares counted as a purchase | $2,877 | $1,984 | $1,000 |

No dividends anywhere, 0.1% cost for everything that is bought or sold. `congress.py` prints this table with growth a year, worst falls and t values.

- **Everyone:** all stocks from the reports of the last 26 weeks, the same money in each.
- **Big:** the ten largest purchases of the last 26 weeks, more dollars - more weight, not more than half in one stock. This is close to what public trackers say they do.
- **A year late:** the same recipe, but we hear about every report 52 weeks later.

### Do not trust one last day

The table depends on its last day. At the end of September 2026 the big portfolio stood at $5,681, far ahead of the old reports ($4,787) and of the sales ($4,489). Then one stock with half of the money fell by more than 40%. So we also compare periods of one year. A new period starts every month since January 2016, 118 in all. They overlap, so they are not 118 independent tests.

| Reports of the last | Fresh beat the market | Fresh beat a year old | Purchases beat sales |
|---|---|---|---|
| 4 weeks | 65 of 118 | 79 | 69 |
| 13 weeks | 67 | 50 | 60 |
| **26 weeks (our recipe)** | **71** | **66** | **62** |
| 52 weeks | 61 | 59 | 48 |

"Everyone" beat the market in only 23 of the 118 periods.

## The 32% a year

A public tracker shows [about 32% a year](https://www.quiverquant.com/strategies/s/Congress%20Buys/) for such a portfolio since 1 April 2020 (seen on 27 December 2026). We do not say that this is wrong. Its exact recipe is not public, so we tried 128 recipes: how many stocks, how many weeks, with and without a limit.

- Since April 2020 our recipes made from 0.9% to 31.0% a year, in the middle 19.9%. The market made 17.6%, and 107 of 128 recipes beat it. April 2020 is close to the bottom of the crash, a lucky place to start.
- Since May 2022 only 57 of 128 recipes beat the market.
- Old reports beat fresh ones in 59 of 128 recipes, and sales beat purchases in 88 of 128. If politicians knew a secret and we could still use it, fresh purchases should win most of the time.

**Some results speak for the other side.** If we use only the reports of the last 4 weeks, fresh purchases made $4,155 since April 2020, old ones $2,034 and sales $1,898. With our 26 weeks, fresh reports beat old ones in 45 of the 67 one-year periods since April 2020. It may be a real effect or luck: the difference to the market is not statistically significant (t = 0.9).

**Who made the gain?** Nvidia, Microsoft, Amazon, Apple and Broadcom made 63% of it since April 2020.

**Single purchases:** 45.2% of them were ahead of the S&P 500 after 26 weeks. For sales it was 45.1%. Most single stocks lose to the index, whoever buys them.

## The largest purchase was not a purchase

In the electronic reports of 2026 the largest "purchase", $5 to $25 million, has a remark: the shares were awarded to the spouse as a part of the pay. A program that reads only the word "purchase" puts half of the money into this stock. We added only this one report to the clean list. The result since April 2020 fell from $3,901 to $2,279, because half of the money sat in one stock that went from $18.87 to $5.00. The row "pay in shares" in the table counts all such reports as purchases.

## Not everyone can repeat this

This method works only if you buy real US stocks and trade every week. Our numbers are a calculation, not an account that somebody had.

| | Everyone | Big |
|---|---|---|
| Stocks at the same time | about 500 | 10 |
| Orders every Friday | about 550 | about 11 |
| Money needed to hold at least one whole share of each, November 2026 | about $1.5 million | about $15,000 |
| A fixed fee of $1 per order would cost | about $550 a week | about $11 a week |

- **You need a broker with access to US stocks.** Not every country and not every account has it.
- **With $1,000 you need a broker that sells parts of a share.** In "Everyone" it is about $2 for each stock.
- **Fees can eat a small account.** We count 0.1% of every trade. Even $11 a week is more than $500 a year.
- **Taxes and currency exchange are not counted.** Every sale with a profit can be taxed. It depends on where you live.
- **We only buy.** The rows about sales mean that we buy the stocks that politicians sold. Nothing is sold short.

## What we do not know

- The big portfolios are ten stocks chosen by a few rich families. Their differences of several hundred dollars are mostly noise: no portfolio in the table is significantly better than the market (all t values are below 2).
- The reports give ranges, for example $15,001-50,000. We use the middle. For the largest trades the true amount can be far away.
- Stocks without a price in our files are left out: many foreign companies and some that vanished. They are about 10% of the rows, almost equally in purchases and sales.
- Some purchases are exercised options. Without them the big portfolio makes $3,856 since April 2020 and $1,622 since May 2022.
- Some large awards are our conclusion from other reports of the same family, not a remark in the report itself.
- To remove the two buyers we used the member ids of the open list. They are not in our file, so `congress.py` cannot repeat this one count.
- We test copying. We do not say if somebody traded on secret information.

## Run it

```
pip install numpy
python congress.py
python congress.py --from 2022-05
python congress.py --weeks 13
```

A few seconds. The data is already in the folder `data`.

## The rules

1. Every Friday we build the portfolio from reports filed before that day, and trade at the closing price of that day, or at the next price that we have. The law gives politicians up to 45 days to report, so we are always late, like everyone who copies.
2. Stocks only. No funds, bonds or options.
3. Companies that disappeared stay in the test: bankrupt ones are worth zero, the others keep their last price.
4. The rules were written down before the count. After the first look we cleaned the list and added two traps: late reports and sales. An independent check then found that some prices were a few days too old and that some reports were lost. We fixed that and counted again. We say it here because it changed the numbers.

**How we cleaned the list** (the same rules for everybody):

- Shares received as pay, gifts, reinvested dividends and option contracts are not purchases of a stock. The same goes for sales. Some large reports have no remark, but another report of the same family says that this stock is pay; we count them as pay too.
- A ticker must fit the name of the company. In the open list "SP" (spouse) and "DC" (dependent child) were sometimes read as tickers.
- A trade repeated in a later corrected report counts once.
- Half of the reports are scanned paper, and the amounts read from them are often wrong. In one report we looked at, $100,001-250,000 became $1-5 million. So "Big" uses only electronic reports.

## Data

- Reports: [ZipLime, US Congress Trading Disclosures](https://huggingface.co/datasets/ZipLime/congress-trading), CC0, made from the official reports of the House and the Senate. `data/trades.csv.gz` keeps the dates, the stock, the side, the middle of the reported range and the kind. **No names:** we test the idea, not people.
- Prices: [fails-to-deliver files of the SEC](https://www.sec.gov/data-research/sec-markets-data/fails-deliver-data), which contain closing prices. A work of the US government. We corrected splits.
- US law (5 U.S.C. 13107) does not allow the use of these reports for commercial purposes, except by news media. This test is free and we earn nothing from the video.

This is research, not investment advice.
