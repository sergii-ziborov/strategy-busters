# 025. The same experts, new numbers: where will bitcoin end 2027?

<a href="https://www.youtube.com/shorts/PTOX9VnrXgg"><img src="cover.png" width="270" alt="Bitcoin 2027, they say: $150,000? $25,000? A sealed envelope and Buster in a Santa hat"></a>

**Video:** [Bitcoin 2027: The Experts Who Missed Have New Numbers](https://www.youtube.com/shorts/PTOX9VnrXgg) (50 seconds). [All tests](../README.md)

## Answer

We do not know yet. This is an envelope: we write the forecasts down on 1 January 2027 and open it on **31 December 2027**.

[A year ago](../023-bitcoin-2026) six big names said where bitcoin would end 2026. All six were far too high: $115,000 to $180,000, and it was $49,300. Four of them have a new number.

| Who | A year ago, for the end of 2026 | Now | For when |
|---|---|---|---|
| Standard Chartered, Geoff Kendrick | $150,000 | **$100,000** | end of 2027 |
| TD Cowen, Lance Vitanza | $177,000 | **$104,038** | end of 2027 |
| Citi | $143,000 | **$72,597** | 12 months from 17 December 2026 |
| Bernstein, Gautam Chhugani | $150,000 | **$150,000** | by the middle of 2027 |
| **Buster: "nothing will change"** | $87,500 | **$49,300** | end of 2027 |

The other two: for Brad Garlinghouse of Ripple we found no number for 2027. Sean Farrell of Fundstrat expects a low in the first half of 2027 and a higher price at the end of the year, but his numbers, if there are any, are behind a paywall.

> These are opinions of other people, not our forecast and not advice.

## Everybody else in the envelope

**The end of 2027**

| Who | Number | Said on |
|---|---|---|
| Sid Powell, Maple Finance | $120,000, after a high near $150,000 | 30 December 2026 |
| Jason Yanowitz, Blockworks | $85,000 | 22 December 2026 |
| Anthony Scaramucci, SkyBridge | $75,000 | 15 December 2026 |
| XTB Research | $75,000 | December 2026 |
| Bitfinex | $60,000 to $85,000 | 14 December 2026 |
| Bank of America | $65,000 | December 2026 |
| Santiago Roel Santos, investor | "in the 20s", about $25,000 | 22 December 2026 |

**A price to be reached**

| Who | Number | When |
|---|---|---|
| Alex Thorn, Galaxy | $250,000 | by the end of 2027. Repeated in October, before the fall |
| Michael Saylor, Strategy | above $100,000 | within 12 months. Said in October, before the fall |
| Michael Terpin | above $100,000 | by the end of 2027 or early 2028. At least $81,000 in December 2027 |
| Matthew Sigel, VanEck | $100,000 | by 2027, no month. Said in September, before the fall |
| Arthur Hayes | $70,000 to $90,000 | first quarter of 2027, then a crash |

**A range or a path for the year**

| Who | Number |
|---|---|
| Mike McGlone, Bloomberg Intelligence | $10,000 to $60,000 |
| Carol Alexander, University of Sussex | $25,000 to $75,000 |
| Nexo | $70,000 to $95,000 |
| James Butterfill, CoinShares | $60,000 to $90,000 |
| Felix Stratmann, Morgan Stanley | $87,000, the middle path, no date |

**No number for 2027:** Tom Lee (a new record, no price), Cathie Wood, Robert Kiyosaki, JPMorgan, Bitwise, Grayscale. The links are in [not_in.csv](not_in.csv).

**Not in the envelope:** Tim Draper's $250,000, because in September 2026 he spoke about the middle of 2028. Samson Mow's $1.33 million, because we could not find his own words about 2027.

## Rules, written before we know the result

1. The price is the last one of 31 December 2027 on Coinbase, midnight UTC.
2. **Ten experts compete with Buster:** Standard Chartered, TD Cowen, Citi and the seven of the "end of 2027" table. The smallest distance, in percent of the final price, wins. For a range we take the middle. Citi's 12 months end two weeks earlier, and we count it with the others, as last year.
3. A hit is within 20% of the final price.
4. "Experts know the price of bitcoin in a year" is busted again if Buster is closer than at least 8 of the 10, and survives if he is closer than at most 2. Anything between is "not proven".
5. Bernstein does not compete, because its date is the middle of the year. We check one thing: did bitcoin trade at $150,000 or more on Coinbase from 1 January to 30 June 2027?
6. "A price to be reached" is checked in the same way from 1 January 2027: Hayes until 31 March (at least $70,000; his crash is not checked), Saylor until 19 October, Thorn, Sigel and Terpin until 31 December. Terpin also named early 2028, so if it is not reached, his call stays open until 31 March 2028.
7. The ranges are not scored. We only say whether the final price is inside. Morgan Stanley gave no date, so it is not checked.
8. Later changes of a forecast do not count.
9. Viewers: one number for each person, the first one, written in the comments under the video before 1 February 2027. We save the comments on that day. The closest wins, and the earlier comment wins a tie.

## What we do not know

- We could not open every original report. Citi, Bank of America, Morgan Stanley, XTB and some others are taken from the press. Every link is in [forecasts.csv](forecasts.csv).
- Bernstein's number is from August 2026. The press says it was kept in early December.
- Bank of America's number was published between 17 and 21 December: the sources do not agree on the day.
- We surely missed some forecasts.
- One year says nothing about the skill of one person.

## Run it

```
python forecasts.py
python forecasts.py --price 60000
```

No installation is needed. Found a mistake or a forecast we missed? Open an issue before February.

This is research, not investment advice.
