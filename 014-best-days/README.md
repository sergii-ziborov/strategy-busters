# 014. Missed the 10 best days? The half they don't show

<a href="https://www.youtube.com/shorts/KTJy4GmWUTA"><img src="cover.png" width="270" alt="$1,000 after 30 years: always in $19,000, miss the 10 best days $8,500, miss the 10 worst $45,000"></a>

**Video:** [Missed the 10 Best Days? The Half They Don't Show](https://www.youtube.com/shorts/KTJy4GmWUTA) (68 seconds). [All tests](../README.md)

## Answer

"Miss the 10 best days and you end with less than half the money." For the last 30 years it is true. But it is half of the story: **miss the 10 worst days, and you end with more than twice as much.** Miss both, and you are about where you would be if you had stayed in.

**"The 10 best days show that stepping out costs you": not proven.** They do not show that stepping out is good either. We tried a simple rule for it, and it had less money after 30 years.

> **Nobody knows the best or the worst day before it comes.** This is history, not a forecast and not advice.

## $1,000 for 30 years

31 October 1996 to 30 October 2026, all US stocks, dividends included, no taxes and no costs.

| | Money |
|---|---|
| Always in | $18,861 |
| Without the 10 best days | **$8,540** |
| Without the 10 worst days | **$44,976** |
| Without both | $20,364 |

## The best days live next to the worst

- 5 of the 10 best days came within 10 trading days of one of the 10 worst.
- All 10 best days came after a close under the average of the last 200 days. Only 25% of all days did.
- Between 29 September and 1 December 2008 there were four of the ten best days and four of the ten worst.

So whoever runs away from bad times runs away from the best days too.

## We tried to skip only the bad ones

A known simple rule: if stocks close under the average of their last 200 closes, sell at the next close and hold treasury bills. If they close above it, buy back at the next close.

| 30 years | Always in | The rule | The rule, 0.1% for every trade |
|---|---|---|---|
| $1,000 became | $18,861 | $12,876 | $10,647 |
| Worst days missed, of 10 | 0 | 9 | 9 |
| Best days missed, of 10 | 0 | 10 | 10 |
| Deepest fall | -54.7% | -23.2% | -24.6% |

It made 190 trades in 30 years. It had less money, but its deepest fall was less than half as deep.

This depends on details. With an average of 50, 100, 150 or 250 days it also had less than always in: between $5,546 and $14,697. If you could trade at the same close that gives the signal, it would be $11,495.

## All periods since 1927

The last 30 years were harder than usual. In a typical period of 20 years you keep about two thirds of the money without the 10 best days, and less than half only in 14 of 81.

Periods of 10, 20 and 30 years that start on the first trading day of every year. "Typical" is the median part of the money of the one who stayed in.

| Years | Periods | Typical: without 10 best | without 10 worst | without both | Without both not behind | The rule ahead |
|---|---|---|---|---|---|---|
| 10 | 91 | 69% | 164% | 106% | 65 | 39 |
| 20 | 81 | 64% | 190% | 109% | **61** | 31 |
| 30 | 71 | 60% | 202% | 115% | 57 | 35 |

The last period of each row ends on 30 October 2026, two months short. With a start in every month: without both not behind in 728 of 959 periods of 20 years, the rule ahead in 366.

**The verdict** was fixed before this count: "busted" if the one who missed both the best and the worst days is not behind in at least 90% of the periods of 20 years, "survived" if in less than 50%, otherwise "not proven". It was 75%.

The rule over 20 years is not a clear winner or loser: ahead in 31 of 81 periods, in 22 with costs of 0.1%, but in 47 if the trade could be made at the same close as the signal. Its deepest fall was smaller in all 81. Over the whole time from July 1926 to October 2026 it was ahead without costs ($27.7 million against $19.4 million) and behind with 0.1% for every trade ($16.0 million).

## What we do not know

- The best and worst days are chosen after the fact. The four people in the first table cannot exist.
- A missed day here earns nothing. Ten days of interest would change almost nothing.
- The periods overlap. 81 periods of 20 years are not 81 separate tests, there are only about five that do not share years.
- It is one country, and one of the luckiest.
- Taxes are not counted. The rule sells often, so taxes would hurt it more.
- We had seen a rough count of the four people, and of where the best days fall, for periods from 1927, 1997 and 2007 before we wrote the rules down. The periods that decide the verdict, and the 200-day rule in this test, we had not seen. The one from 1997 is almost our 30 years.
- An independent check then found that we said "it is true" without saying for which years, and that we did not say that the rule sometimes won. Both are corrected.

## Run it

```
pip install numpy
python days.py
python days.py --from 2007-01-03 --to 2026-10-30
python days.py --count 20
python days.py --list
python days.py --cost 0.1
```

`--from` buys at the close of that day, or of the last trading day before it. The first run downloads two small files, then it takes a few seconds. The script stops at 30 October 2026, as the video does; for newer data change `LAST_DAY` and delete the `data` folder.

## Data

[Kenneth R. French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), copyright Eugene F. Fama and Kenneth R. French, made from CRSP. The authors let others use it for statistics, charts and figures, but not redistribute it. So the script downloads the files from their site, and there are no data files here. Please keep it so in your copy. We earn nothing from the video. The daily file is rounded to 0.01%, so every month is made to end as in the monthly file.

This is research, not investment advice.
