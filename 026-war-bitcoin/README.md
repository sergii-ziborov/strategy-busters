# 026. Buy bitcoin when a war starts?

<img src="cover.png" width="270" alt="War starts. Buy bitcoin? One sign says BUY, the other SOLD ALL">

**Video:** coming soon (56 seconds). [All tests](../README.md)

## Answer

**Not proven.** 50 days after an attack bitcoin was higher in 14 cases of 17. But the typical gain was 6.1%, and after any day since 2015 it was 5.3%.

| 50 days later | After an attack | After any day |
|---|---|---|
| Bitcoin was higher | 14 of 17 (82%) | 59%, which is 10 of 17 |
| Typical result (the median: half were better, half worse) | **+6.1%** | **+5.3%** |
| Average | +17.0% | +11.0% |
| Highest and lowest result after an attack | +75.9% and -25.4% | |

We also took 20,000 random sets of 17 days. 46% of them had a median at least as good. By our rule the advice survives below 5% and is busted from 50%.

> People die in these wars. We only check a piece of advice about money.

## Who says it

- **Bitwise**, weekly report of 16 June 2025: major geopolitical risk events "tend to be good buying opportunities for bitcoin", above all when the mood is bad. Their count of the 20 biggest risk events since July 2010: +31.2% on average and +10.2% in the median after 50 days. They also write that such events have a rather short effect. Their list is different from ours and starts five years earlier. [Report](https://bitwiseinvestments.eu/blog/regular-updates/Bitwise_Crypto_Market_Compass_2025_25)
- **Arthur Hayes**, co-founder of BitMEX, wrote in October 2024 that bitcoin "will rise stupendously" as the war intensifies ([Decrypt](https://decrypt.co/286547/bitcoin-rise-stupendously-geopolitical-tensions-arthur-hayes)). On 2 January 2027, after the new strikes on Iran, he wrote that he has "no clue what will happen next" and "dumped the entire portfolio", and waits in US Treasury bills ([crypto.news](https://crypto.news/arthur-hayes-dumps-entire-portfolio-iran-war/)). He did not say which coins he sold, and he did not say that bitcoin will fall.

## Every attack

| Day (UTC) | What happened | 30 days | **50 days** | 60 days |
|---|---|---|---|---|
| 7 April 2017 | US cruise missile strike on Shayrat air base, Syria | +34.8% | +75.9% | +140.5% |
| 14 April 2018 | US, UK and France strike Syrian government sites | +8.3% | -3.7% | -21.3% |
| 25 February 2019 | India bombs Balakot, Pakistan | +5.4% | +36.2% | +35.1% |
| 2 January 2020 | US kills Iranian general Qasem Soleimani in Baghdad | +35.1% | +39.6% | +28.4% |
| 7 January 2020 * | Iran fires ballistic missiles at US bases in Iraq | +19.7% | +7.6% | +9.1% |
| 24 February 2022 | Russia launches full-scale invasion of Ukraine | +16.1% | +5.8% | +5.5% |
| 7 October 2023 | Hamas attack on Israel | +25.3% | +33.9% | +56.4% |
| 13 April 2024 | Iran's first direct drone and missile attack on Israel | -1.7% | +5.8% | +6.6% |
| 1 October 2024 | Iran fires ballistic missiles at Israel for the second time | +15.5% | +55.3% | +58.7% |
| 25 October 2024 | Israel's first openly acknowledged strikes on Iran | +47.3% | +52.3% | +48.1% |
| 6 May 2025 | India strikes Pakistan (Operation Sindoor) | +4.9% | +10.9% | +11.8% |
| 13 June 2025 | Israel attacks Iran: Twelve-Day War begins | +12.3% | +6.1% | +13.2% |
| 21 June 2025 * | US bombs Iranian nuclear sites (Midnight Hammer) | +14.9% | +16.8% | +11.9% |
| 23 June 2025 * | Iran fires missiles at Al Udeid air base, Qatar | +12.7% | +13.9% | +10.9% |
| 3 January 2026 | US strikes Venezuela and captures President Maduro | -13.2% | -25.4% | -19.8% |
| 28 February 2026 | US and Israel start the 2026 war on Iran | -0.3% | +10.2% | +13.1% |
| 7 May 2026 | US strikes Bandar Abbas and Qeshm, Iran | -23.9% | -25.0% | -20.0% |
| 7 June 2026 | Iran fires missiles at Israel; Israel strikes back within hours | +0.0% | +0.6% | +1.5% |
| 26 June 2026 | US strikes Iran after an attack on a cargo ship | +8.9% | +5.0% | +30.9% |
| 7 July 2026 * | US hits about 80 targets in Iran; June ceasefire collapses | +1.5% | +24.8% | +26.1% |
| 30 August 2026 | US strikes Larak Island, Iran; Iran answers at US bases in Jordan | +7.7% | +5.4% | +0.1% |
| 28 December 2026 | US air strike on a military site in Havana, Cuba | open | open | open |
| 1 January 2027 * | US and Israel resume large-scale strikes on Iran | open | open | open |

Dates are in UTC, so some are one day earlier than in the local news.

\* Less than 14 days after the one before, so it is not in the main count.

Attacks we left out, and why: [not_in.csv](not_in.csv). Links: [events.csv](events.csv).

## Other periods

| Days held | Attacks: median | Any day: median | Attacks: higher | Random sets at least as good |
|---|---|---|---|---|
| 1 | +0.1% | +0.1% | 9 of 18 | 54% |
| 7 | +2.2% | +0.6% | 12 of 17 | 19% |
| 30 | +8.3% | +2.8% | 13 of 17 | 14% |
| **50** | **+6.1%** | **+5.3%** | **14 of 17** | **46%** |
| 60 | +13.1% | +7.4% | 14 of 17 | 23% |
| 90 | +9.6% | +10.4% | 10 of 17 | 53% |

No period passes our 5% line.

## Rules

1. Prices: Coinbase, from 20 July 2015, its first day in our data. Buy at the close of the day of the attack (midnight UTC), sell at the close 50 days later. No fees, no taxes.
2. An attack is in if the armed forces of one state openly attack the territory of another state, or it is the Hamas attack of 7 October 2023; and it starts a war or is a clear new step (the first direct attack between two states, a new state enters, or strikes return after a ceasefire or a pause of 30 days); and it was the top world news of that day. Not counted: strikes only on armed groups in a third country, attacks nobody admitted, aircraft or drones that were only shot down, and routine strikes inside a running war. Killing a general of another state abroad counts (Soleimani).
3. Attacks under 14 days apart count once: the first one.
4. Two lists were made separately, without looking at prices. A third check decided the differences.
5. Verdict by the median: better than 95% of the random sets, the advice survives; not better than half of them, busted; anything between, not proven.

The rules were written before the list and the count, but after a rough count of nine attacks from memory, which looked good for the advice. At first the main period was 30 days. We changed it to 50, because Bitwise wrote 50, before we saw the result of the full list. With 30 days the verdict would be the same.

## What speaks for the advice

- 14 or more of 17 higher is rare: only 3.3% of the random sets did it.
- Most of the 17 attacks are from 2024 to 2026, when bitcoin rose less than before. Compared with the typical day of the same year, 15 of the 17 did better. Days drawn from the same years had a typical gain of 2.1%, not 5.3%. Still, 22% of such random sets were at least as good as the attacks.

We did not choose these measures before the count, so they do not change the verdict.

## What we do not know

- 17 attacks are few, and they are not 17 separate wars: five belong to the Iran war of 2026, and some of the 50-day periods overlap.
- Some choices can be made in another way. The strikes of India on Pakistan are in, the strikes of Iran on Pakistan in 2024 and of Israel on Qatar in 2025 are out. We tried seven other lists, and `war.py` prints them all: the median went from +5.8% to +10.9%, and 23% to 48% of the random sets were at least as good. The verdict stayed the same.
- "Top news of the day" is partly our judgment. The attack of 30 August 2026 is the closest case.
- Bitcoin rose very much in these years. That helps every rule that buys.

## This time

On 1 January 2027 the US and Israel attacked Iran again. Bitcoin closed that day at $47,320. We look again on **20 February 2027**, 50 days later. By rule 3 this day is not in the count, because it came four days after the strike on Havana. The next case that counts is Havana, and its 50 days end on 16 February. We will show both. One more case will not prove anything.

## Data

The prices come from the public interface of Coinbase. The script downloads them to your computer; they are not in this folder, and the terms of Coinbase apply to them. The median and the 14 of 17 are the same with the prices of Bitstamp.

## Run it

```
python war.py
```

No installation is needed. The first run downloads the prices, then it takes about ten seconds.

This is research, not investment advice.
