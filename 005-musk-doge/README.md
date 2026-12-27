# 005. What if you believed Elon Musk about Dogecoin?

<a href="https://www.youtube.com/shorts/2Ps_D96a1cw"><img src="cover.png" width="270" alt="Watch the video: what if you believed Elon Musk about Dogecoin?"></a>

**Video:** [What If You Believed Elon Musk on Dogecoin? 68 Tweet Days vs Bitcoin](https://www.youtube.com/shorts/2Ps_D96a1cw) (74 seconds). [All tests](../README.md)

## Answer

**There was a window, and it is closed.** Elon Musk wrote about Dogecoin on 68 days from April 2019 to July 2024. We put $1,000 into Dogecoin after each of them and $1,000 into bitcoin at the same hour, and held both until 27 December 2026.

| Tweets of | Days | Dogecoin beat bitcoin | $1,000 in Dogecoin | in bitcoin |
|---|---|---|---|---|
| 2019 | 1 | **1 of 1** | $16,713 | $10,431 |
| 2020 | 4 | **4 of 4** | $16,186 | $4,108 |
| 2021 | 38 | 0 of 38 | $246 | $1,020 |
| 2022 | 12 | 0 of 12 | $600 | $1,705 |
| 2023 | 12 | 0 of 12 | $622 | $1,839 |
| 2024 | 1 | 0 of 1 | $294 | $718 |

The dollars are the middle result of the year.

**Believe early: survived.** But that is only five days, so it can be luck. **Believe late: busted.**

## Two tweets

| | Dogecoin after a year | Bitcoin after a year | Dogecoin today | Bitcoin today |
|---|---|---|---|---|
| "One word: Doge", 20 December 2020 | $34,770 | $1,939 | $10,401 | $2,098 |
| "The Dogefather, SNL May 8", 28 April 2021 | $474 | $727 | $164 | $914 |

Dogecoin had its top on 8 May 2021, the day of the TV show: 158 times the price of "One word: Doge".

## Wait first? Sixteen ways to trade

How often Dogecoin beat bitcoin after the 63 tweet days since 2021:

| | sell after a month | after a year | after 2 years | hold until today |
|---|---|---|---|---|
| buy at once | 30% | 35% | 25% | 0% |
| buy a month later | 38% | 35% | 21% | 5% |
| buy a year later | 27% | 27% | 2% | 0% |
| buy 2 years later | 33% | 18% | 0% | 0% |

No way won even half of the time. The dollars for all 16 ways are printed by the script.

## Do not trust one last day

The number "0 of 63" is true for one day. We also took every week since January 2022 as the last day:

- The five early tweets beat bitcoin on every last day.
- The late tweets were better in more than half of the cases only in two short periods: from the end of October 2022 to the middle of February 2023, and from the middle of November 2024 to the start of February 2025. In the middle of all last days it was one case of four.
- So the window opened twice more, and closed again. You see it only afterwards.

## The jump is over in one hour

In the hour of the tweet Dogecoin grew by 3.9% on average, and by more than 5% on 23 of 67 days (hourly prices, since July 2019). After "One word: Doge" it was 17%, on 4 February 2021 it was 28%. Bitcoin did not move in these hours. At the next full hour, when we buy, the jump was over: the next hour gave zero on average. A person who reads the tweet an hour later pays the new price.

## And Shiba Inu?

We found no tweet that advises to buy the coin SHIB. He wrote about his own dog, a Shiba Inu with the name Floki. When somebody asked how much SHIB he had, he [answered "None"](https://cointelegraph.com/news/shib-plummets-20-as-elon-musk-reveals-he-owns-none). People bought the coin after the dog tweets anyway.

$1,000 after "My Shiba Inu will be named Floki" (25 June 2021) became $428, in bitcoin $1,486. All nine dog tweets lost to bitcoin until today.

## What we do not know

- The tweets are close to each other. 38 of 68 days are in 2021, so this is not 68 independent tests.
- Tweets that he deleted can be missing in the archive.
- The past of one coin says nothing certain about the next one.

## Run it

```
pip install numpy
python musk.py
python musk.py --tweet 2020-12-20
```

The first run downloads hourly prices, about a minute. After that it takes a few seconds.

## The rules

1. A signal is a tweet or a reply with the word Doge or Dogecoin, one a day, the first one. We stop on 1 August 2024: later DOGE often means the government department.
2. We buy at the opening price of the next full hour, or exactly 30, 365 or 730 days later, and sell after the same times or on the last day.
3. 0.1% cost for each purchase and each sale. Taxes are not counted.
4. The rules were written down before the count. The comparison by years and the check of all last days were added after it.

## Data

- Tweets: Marc Owen Jones and George Mikros, [Profiling Elon Musk's Twitter/X evolution](https://zenodo.org/records/14836471), CC BY 4.0. We keep only the time and the number of likes in `tweets.csv`.
- Prices: Binance, downloaded by the script. Before July 2019: [Coin Metrics](https://github.com/coinmetrics/data), CC BY-NC 4.0. We earn nothing from the video.
- Check: with the prices of CoinGecko the answer is the same, 5 of 5 and 0 of 63.

Elon Musk has nothing to do with this test. This is research, not investment advice.
