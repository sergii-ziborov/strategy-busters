# 027. Kiyosaki, Tom Lee, Cathie Wood: 81 predictions checked

<img src="cover.png" width="270" alt="81 predictions, how many true? Kiyosaki, Tom Lee, Cathie Wood, 10 years">

**Video:** coming soon (70 seconds). [All tests](../README.md)

## Answer

We found 81 predictions with a date that has passed, made from 2016 to 2026. **24 came true on time**, 26 came late, 31 did not come true by the end of 2026.

| | Predictions | On time | Late | No | Prices: the expert was closer | Prices: Buster was closer |
|---|---|---|---|---|---|---|
| Robert Kiyosaki | 26 | 4 | 11 | 11 | 7 | 14 |
| Tom Lee | 39 | 16 | 13 | 10 | 16 | 21 |
| Cathie Wood | 16 | 4 | 2 | 10 | 3 | 9 |
| **All** | **81** | **24** | **26** | **31** | **26** | **44** |

Buster is our dumb rival. He always says: the price will not change. He was closer in 44 of 70 price predictions, which is 63%.

**Can these three see the future? Not proven.** We borrow the limits of [test 023](../023-bitcoin-2026): busted if Buster is closer in at least three quarters of the cases, passed if he is closer in at most one quarter. There we counted experts, here predictions, and we give one verdict for all three together. Cathie Wood alone is exactly on the limit (9 of 12), but her predictions overlap too much for a verdict of her own.

In their favour: the price moved in the predicted direction in 45 of 70 cases, and Tom Lee's typical miss (21%) was smaller than Buster's (24%). Buster wins mostly when a target is far too high.

> Do not read this table as a ranking. Almost half of Tom Lee's targets were within 17% of the price. Cathie Wood has targets five years away and several times higher, which is much harder.

## Best and worst

| | Closest price | Farthest price |
|---|---|---|
| Kiyosaki | Bitcoin at $105,000 by August 2025. It was $108,237. | Bitcoin at $1.2 million by April 2026. It was $68,982. |
| Tom Lee | S&P 500 at 4,750 for the end of 2023. It was 4,770. | The coin NEO at $225 for the end of 2018. It was $7.53. |
| Cathie Wood | Tesla over $6,000 in five years, $400 after stock splits (one share was cut into several), said in January 2020 at $35. It was $396. (disputed, see below) | Zoom at $1,500 in 2026. It was $88. |

Other things we noticed:

- Kiyosaki gave a date for a stock market crash five times: 2016, October 2021, February 2025, summer 2025 and the end of 2025. None came on time. In 2016 the date comes from a reporter and his book of 2002, and in October 2025 he did not name a market. Two came closer later: during the day, but not at the close, the S&P 500 was 20% lower in October 2022 and in April 2025. By a softer rule those two are late.
- His gold target of $5,000 came 26 days late. 15 of his 21 price targets were reached by the end of 2026, 4 of them on time.
- His silver target of $100 for 2026 came true in January. Silver ended the year at $42, lower than on the day he said it.

## Right calls that our rules leave out

- **Kiyosaki**, [May 2022](https://x.com/theRealKiyosaki/status/1524811335829098497): bitcoin goes down to $20,000. It did, in June 2022. He gave no date.
- **Kiyosaki**, [March 2025](https://x.com/theRealKiyosaki/status/1905486819535499709): silver at $70 in 2025, when it was about $35. It came in December. But he already had a number for that date, $500.
- **Tom Lee**, [24 March 2020](https://www.cnbc.com/2020/03/24/tom-lee-the-sp-500-could-be-back-to-2800-soon.html), one day after the lowest close of the crash: maybe new records by the end of the year. They came in August. He already had a number for 2020, and only the first one counts.
- **Cathie Wood**, [December 2019](https://www.cnbc.com/2019/12/09/tesla-investor-catherine-wood-sees-worst-case-a-stock-double-by-2024.html): even in the bad case Tesla nearly doubles by 2024. It did much better. We do not count bad cases.

## Rules

1. Said in public from 1 January 2016, and the date has passed by 31 December 2026.
2. It names a price or an event, and a date. "Soon" does not count.
3. For the same person, thing, date and kind only the first number counts. Later changes do not.
4. A range counts from its nearer end. "By 2025" means 31 December 2025. Targets are adjusted for stock splits.
5. **On time:** the price touched the target at least once before the date. **Late:** it did so after the date, by the end of 2026. **No:** neither.
6. A crash is a fall of the S&P 500 (500 large US companies) by 20% or more, by closing price, from the last close before the words. With 10% the result is the same: 0 of 5. Tom Lee's smaller falls are measured from the highest close.
7. **Closer:** whose number was nearer to the last price on the date. We count how many times it was too high or too low: double and half are equal misses. In ordinary percent Buster wins 46 of 70, and the verdict is the same. Buster's number is the last price before the expert spoke.
8. Every prediction we found that clearly passes is in the table, right or wrong.
9. Optimistic and pessimistic cases do not count, and a prediction with a condition counts only if the condition came true. Targets of Cathie Wood's company ARK (its base case) count as hers.

The rules for choosing and counting were written before the first count, but after we had seen some of the results while searching. So this is not a blind test. What we changed later:

- The first count had 53 predictions. While checking the sources we found 28 more. The share on time stayed at 30%.
- We took the verdict rule from test 023 after the count.
- We limited the duel with Buster to the 70 price predictions. With all 81 he wins 52, or 64%.
- We broke rule 9 twice: Cathie Wood's two optimistic Tesla cases and her bitcoin target with a condition stay in.
- Tom Lee's "major low" of $9,000 for bitcoin in 2018 is a miss, because the price fell on to about $3,200.

**Found, but left out:** Cathie Wood, November 2023: prices in the US could fall in 2024 (she did not say if for a month or for a year; one month had -0.1%, the year did not). Tom Lee: bitcoin at $27,000 by summer 2020 (only in a headline), and a fall of 10% to 15% in the first half of 2026 (the page did not open). Kiyosaki: a crash of the dollar by January 2023 (no number).

## Disputed cases

A strict reader takes some predictions out, a kind reader forgives some. The columns `strict_reader` and `kind_reader` in [calls.csv](calls.csv) show every change.

| | Strict | Our count | Kind |
|---|---|---|---|
| Kiyosaki, on time | 3 of 24 | 4 of 26 | 4 of 25 |
| Tom Lee, on time | 12 of 36 | 16 of 39 | 18 of 38 |
| Cathie Wood, on time | 2 of 14 | 4 of 16 | 4 of 14 |

- Cathie Wood's $4,000 and $6,000 for Tesla were her company's optimistic case, which our rules leave out, and "over $6,000" was a "could". We kept them because without them she has 2 of 14, and these are her best calls.
- Her bitcoin target of $500,000 had a condition that we could not confirm.

## What we do not know

- These are the predictions we found, not all they ever made.
- For 21 predictions we read the person's own post or note, for 60 a news report. Reporters use their own words.
- Some predictions are careful ("could", "up to"). They are marked "hedged", which means said with care.
- One touch is an easy test: one of Tom Lee's 16 hits was only 0.3% away. Roku was bought by Fox, so we use its last price.
- Only Tom Lee's predictions cover almost the whole period.
- Many predictions overlap: 8 of Wood's 16 are about Tesla or her own funds. Three of her four hits are the same rise of Tesla.

## Data

Daily prices of Yahoo Finance, for bitcoin compared with Coinbase. Gold and silver are prices of futures. The table holds only the few prices that each prediction needs. Inflation: US Bureau of Economic Analysis. Electric cars: International Energy Agency.

## Run it

```
python check.py
python check.py kiyosaki
```

No installation is needed. It counts the totals again, and who was closer, from the prices in the table. The dates of late hits are taken from the table.

Did we miss a prediction, right or wrong? Open an issue.

This is research about public predictions, not investment advice.
