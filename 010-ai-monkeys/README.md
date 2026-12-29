# 010. AI against 10,000 monkeys: who picks stocks better?

<a href="https://www.youtube.com/shorts/V4znGFXpbZs"><img src="cover.png" width="270" alt="AI vs 10,000 monkeys"></a>

**Video:** [AI vs 10,000 Monkeys: Who Picks Stocks Better?](https://www.youtube.com/shorts/V4znGFXpbZs) (61 seconds). [All tests](../README.md) · [Rules of the live match 2027](LIVE_RULES.md)

## Answer

**Better than a monkey? Not proven.** $1,000 in January 2018 became $1,515 with our AI and $1,475 with a typical monkey. Of 10,000 monkeys 4,638 did better than the AI.

**Better than the fund? Busted.** In a plain S&P 500 fund the same $1,000 became $2,710. The AI ended below it in every version we tried. Only 284 monkeys ended above it.

> "AI" here is **our own small neural net**. It sees nine numbers about past prices, and nothing else. This does not say anything about every AI. All results are without dividends, also for the fund.

## The game

- Every January everybody sells everything and buys 20 stocks for equal money. Nine times, from January 2018. The last year ends on 27 November 2026.
- **A monkey** takes 20 random stocks from the list.
- **The AI** is trained again before every choice, only on months whose answer was already known. It learns which stocks grew more in the next 12 months. The first choice has only 12 months of examples.
- **The list:** stocks traded in the USA with a price of $5 or more, about 1,800 to 2,900 a year. Companies that died later are in.
- Buying costs 0.1% and selling costs 0.1%, for the monkeys and the AI. The fund is bought once, and we count no cost for it.

## Year by year

| Year | Typical monkey | AI | S&P 500 fund | Monkeys behind the AI |
|---|---|---|---|---|
| 2018 | -12% | -4% | -7% | 86% |
| 2019 | +20% | +21% | +30% | 56% |
| 2020 | +16% | +2% | +14% | 13% |
| 2021 | +14% | +1% | +30% | 10% |
| 2022 | -21% | -15% | -20% | 76% |
| 2023 | +9% | +21% | +24% | 88% |
| 2024 | +10% | +3% | +24% | 27% |
| 2025 | +10% | +9% | +17% | 45% |
| 2026, to 27 November | -1% | +9% | +7% | 84% |

## Was it luck?

| Version | AI | Typical monkey | Fund | Monkeys behind the AI |
|---|---|---|---|---|
| **The main one** | $1,515 | $1,475 | $2,710 | **54%** |
| Start in April | $1,784 | $1,670 | $2,829 | 58% |
| Start in July | $2,158 | $1,467 | $2,679 | 88% |
| Start in October | $1,398 | $1,429 | $2,497 | 47% |
| 10 stocks | $1,306 | $1,405 | $2,710 | 44% |
| 50 stocks | $1,375 | $1,513 | $2,710 | 31% |
| Price from $20 | $1,438 | $1,792 | $2,710 | 19% |
| Vanished for an unknown reason: zero | $1,515 | $1,403 | $2,710 | 60% |
| Average of 100 nets, not 20 | $1,654 | $1,475 | $2,710 | 65% |

The AI is the average of 20 nets, and every net starts from random numbers. With 2,000 other groups of 20 nets the AI made $1,246 to $1,602 in 90 cases of 100, usually $1,420, a little less than a monkey. Not one group beat the fund.

**Why did the monkeys lose to the fund?** They put the same money into small and big companies. The fund puts more into the big ones, and in these years the big ones won. In the average of the whole list $1,000 became only $1,547.

## The verdict

Written before the first count: "better than a monkey" **survives** if the AI is ahead of 95% of the monkeys, and of the typical one in 7 years of 9. It is **busted** if it is ahead of fewer than half. Otherwise it is **not proven**. It was ahead of 54%, and in 5 years of 9.

The second stamp, about the fund, was added later.

**We counted three times, and you should know it.** After count 1 and after count 2 we found mistakes in the list and repaired them with general rules:

| Count | What was wrong before it | AI | Typical monkey | Monkeys above the AI |
|---|---|---|---|---|
| 1 | | $1,438 | $1,458 | 5,202 |
| 2 | some funds were in the list | $1,374 | $1,461 | 5,798 |
| 3 | notes and shares of other companies stood in place of JPMorgan, Walmart and others; some companies marked bankrupt were really bought | $1,515 | $1,475 | 4,638 |

By the written rule counts 1 and 2 were "busted" and count 3 is "not proven". Such a jump from small repairs is the best sign that the AI and the monkeys are about equal. We had chosen the careful stamp before count 3.

## The real match: 2027

On history we could fool ourselves. So the AI has chosen 20 stocks for 2027, and the list is locked before the start. Its fingerprint (SHA-256):

```
f33ad7aec40035bba7bee667fcac33fb3182ffd329b9053bbfac500a072fcdb5
```

After the end we publish the list, and anybody can check it. [All rules](LIVE_RULES.md). We do not show the names now: this is a test, not advice.

## What we do not know

- **Dividends.** In most years the AI picked calm, expensive shares. We think dividends would help it a little against the monkeys, but not enough to reach the fund. We did not test this.
- **Other AIs.** A bigger net with more data may do better. A chatbot cannot be tested on the past: it has already read what happened.
- **The list is not perfect.** Some Canadian companies are in. A few big ones are missing in some years, because the source has no price for them in the last days of December; Broadcom is missing in all years. If older prices were allowed, the AI did worse in our check.
- A few funds and notes are still in the list, about 5 to 10 a year. Without them the result is almost the same: 4,591 monkeys beat the AI.
- Some large spin-offs are not corrected, among them three in the choices of the AI. With them the AI would have about $20 more, and about 4,455 monkeys would beat it.
- Nine years is a short time.

## Run it

```
pip install numpy
python monkeys.py
python monkeys.py --month 7
python monkeys.py --stocks 50
python monkeys.py --nets 5
```

The first command trains 180 nets and takes some minutes. On another computer the last digits can differ. The script does not make the row "Price from $20", the 2,000 groups, and counts 1 and 2.

## Data

Closing prices from the [fails-to-deliver files of the SEC](https://www.sec.gov/data-research/sec-markets-data/fails-deliver-data), a public source of the US government, with splits corrected by us. `data/stocks.npz` holds nine numbers for every stock and month and the growth over the next year, without names.

This is research, not investment advice.
