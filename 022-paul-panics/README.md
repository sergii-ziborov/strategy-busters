# 022. He sold in the crash of 1929. Genius or mistake?

<a href="https://www.youtube.com/shorts/tVioORvqcas"><img src="cover.png" width="270" alt="He sold in 1929. Money back: Paul after 16 years, Wendy, who did nothing, after 15"></a>

**Video:** [He Sold in the 1929 Crash. Genius or Mistake?](https://www.youtube.com/shorts/tVioORvqcas) (78 seconds). The long story with all five people: [test 021](../021-five-people). [All tests](../README.md)

## Answer

Paul put $1,000 into US stocks at the top of 1929 and sold when they were down by a quarter. For years he looked like a genius. He still had his money back later than his neighbor Wendy, who did nothing at all.

| | Paul | Wendy |
|---|---|---|
| 3 September 1929, the top | $1,000 | $1,000 |
| 28 October 1929, Paul sells | $729 | $729 |
| 8 July 1932, the bottom | **$767** | $162 |
| 3 January 1945, stocks are at the old top, Paul comes back | $784 | **$1,004** |
| All the money is back after | 16.1 years | **15.3 years** |

**"Sell in the crash and come back when it is safe": busted.** Paul was later in 10 of 10 crashes.

> This is history of one lucky country, not a forecast and not advice. Paul and Wendy are invented, the prices are real.

## All ten crashes

Years until the money was back for the first time, bought at the top before every fall of 25% or more since 1926.

| Top of | Wendy waits | Paul, back at the old top | Paul, back after 1 year | Paul, back after 2 years |
|---|---|---|---|---|
| 1929 | 15.3 | 16.1 | **7.2** | **3.8** |
| 1946 | 3.5 | 4.6 | 3.9 | 4.0 |
| 1961 | 1.5 | 3.4 | 3.3 | 5.3 |
| 1968 | 2.4 | 9.5 | 9.5 | 9.7 |
| 1973 | 4.0 | 5.6 | **3.2** | 5.5 |
| 1987 | 1.7 | 3.6 | 2.8 | 4.3 |
| 2000 | 6.6 | 12.0 | **6.5** | **3.4** |
| 2007 | 4.4 | 6.1 | **4.4** | 5.3 |
| 2020 | 0.5 | 1.5 | 4.4 | 4.4 |
| 2021 | 2.1 | 3.0 | 2.6 | 4.0 |

Bold: faster than Wendy. After one year that is 4 of 10, in 2000 and 2007 by only 6 days. After two years it is 2 of 10.

## Is this fair to Paul?

It is close to arithmetic. He sells low and buys back at the old top. On that day Wendy already has all her money, and only his interest could save him.

- He was richer than Wendy on 86% of the days between the sale and his return. A person who needed the money in 1932 was better off as Paul.
- Paul waits in US treasury bills. Dividends are put back in. Taxes and trading costs are not counted, and Paul would pay most of them.
- The rule for the verdict was written down for [test 021](../021-five-people), before the count. This page has no new test, it checks the video.

## Check the video

```
pip install numpy
python paul.py
python paul.py --table
```

The script goes through 16 statements of the video, counts each of them again from the prices and prints `ok` or `WRONG`. It uses the rules of test 021, so download the whole repository, or keep the folder `021-five-people` next to this one. The first run downloads five small files.

The data and their licences are described in [test 021](../021-five-people#data).

This is research, not investment advice.
