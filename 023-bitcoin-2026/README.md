# 023. Who knew the price of bitcoin at the end of 2026?

<a href="https://www.youtube.com/shorts/WSlNpau6PoY"><img src="cover.png" width="270" alt="Bitcoin 2026, who knew? Six experts said $115,000 to $180,000, the price on the last day was about $51,000"></a>

**Video:** [6 Experts Predicted Bitcoin for the End of 2026. Not One Was Close.](https://www.youtube.com/shorts/WSlNpau6PoY) (80 seconds). [All tests](../README.md)

## Answer

Nobody of the six big names whose forecast for the end of the year we could confirm. The lowest of them was $115,000. Bitcoin ended 2026 at about **$49,300**.

> **Correction, 1 January 2027:** the video says about $51,000. That was the price at midday on 31 December, and bitcoin fell before the day was over. This page now uses the closing price. Every forecast is even further away, and the verdict is the same.

| Who | Said on | End of 2026 | Too high by |
|---|---|---|---|
| **Buster: "nothing will change"** | 31 December 2025 | **$87,500** | **77%** |
| Sean Farrell, Fundstrat | 17 December 2025 | $115,000 | 133% |
| Citi, 12 months ahead | 19 December 2025 | $143,000 | 190% |
| Gautam Chhugani, Bernstein | 8 December 2025 | $150,000 | 204% |
| Geoff Kendrick, Standard Chartered | 9 December 2025 | $150,000 | 204% |
| Lance Vitanza, TD Cowen | 14 January 2026 | $177,000 | 259% |
| Brad Garlinghouse, Ripple | 4 December 2025 | $180,000 | 265% |

**"Experts know the price of bitcoin in a year": busted, for 2026.**

> This is history, not a forecast and not advice.

## Some day in 2026

Others did not speak about the last day of the year. Bitcoin moved between about $40,800 (5 December) and $97,900 (14 January).

| Too high: the price was never reached | | Lower: the price was reached | |
|---|---|---|---|
| Samson Mow | $1,330,000 | Gareth Soloway | $69,000 to $74,000 |
| Tom Lee, Robert Kiyosaki, Tim Draper, Charles Hoskinson | $250,000 | Benjamin Cowen | $60,000 to $70,000 |
| Arthur Hayes | $200,000 | Peter Brandt | $60,000 |
| Nexo | $150,000 to $200,000 | Michael Terpin | $60,000 |
| Sidney Powell | $175,000 | Mike McGlone | $50,000 |
| James Butterfill | $120,000 to $170,000 | Sean Farrell, first half of the year | $60,000 to $65,000 |

Carol Alexander ($75,000 to $150,000) and Youwei Yang ($75,000 to $225,000) gave a wide range for the whole year, so they fit neither side. The price fell below both ranges.

So some people did expect a fall. "Reached" is an easy test: it does not check the month they named or what came after. Mike McGlone called $50,000 a bias, not a promise, and in December 2025 he also named $10,000, ["potentially in 2026"](https://www.dlnews.com/articles/markets/bitcoin-price-collapse-to-10000-why-postinflation-deflation-mirrors-2008-crash/), which was never reached. Sean Farrell is in both tables: he expected a fall to about $60,000 in the first half of the year, which came, and then $115,000 at the end, which did not.

## One year earlier

For the end of 2025 Standard Chartered and Bernstein had said $200,000 in October 2024. It was $87,500.

## How the count was made

The rules were written down before we collected the forecasts. We had already seen a few of the numbers in the news.

1. A known person or company, a number in dollars, said between 1 October 2025 and 31 January 2026.
2. The first number counts, later changes do not. Standard Chartered went down to $100,000 in February and $60,000 in December 2026.
3. A forecast is in only if its source confirms it. A second checker tried to disprove each one.
4. "It could reach" does not count as a forecast for the end of the year.
5. A hit is within 20%. "Busted" if Buster is closer than at least three quarters of the experts. With fewer than six forecasts there is no verdict.

Decisions we made after we saw the numbers:

- **Citi** speaks about 12 months, not about 31 December. On 1 October 2025 it had said $181,000, for October 2026. We took the $143,000 of December, because it ends with the year. Without Citi there would be five forecasts, all of them too high, and by rule 5 no verdict.
- **Standard Chartered:** until 9 December 2025 its older target of $300,000 still stood. We found no new statement of it inside the window, so we took $150,000. With $300,000 the result would be the same.
- **Tom Lee** said on 4 December 2025 $250,000 "within a few months", and that about $300,000 was possible by the end of 2026. Because of rule 4 he is in the second table.
- **Bitwise and Grayscale** expected a new record but gave no number. They are not here.

## What we do not know

- **Six forecasts in one year say nothing about the skill of one person.** They all looked at the same market, so this is closer to one mistake than to six.
- We surely missed some forecasts. The loud ones are easier to find, and the loud ones are high.
- "Nothing will change" is not a good forecast. It was only less wrong this time. In a year when bitcoin doubles it would lose.
- The year ends at midnight UTC here. The last price of 31 December 2026 was $49,316 on Coinbase and $49,331 on Kraken, rounded to $49,300. The video used the price of 12:47 UTC, $50,979 on Coinbase. During that day bitcoin traded between about $48,800 and $51,700.

## Run it

```
python forecasts.py
python forecasts.py --price 60000
python forecasts.py --near 30
```

No installation is needed. Every forecast with its date and link is in [forecasts.csv](forecasts.csv). Found an earlier or a better source? Open an issue, and we will correct it.

This is research, not investment advice.
