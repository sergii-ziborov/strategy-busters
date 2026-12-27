# 001. Can you copy the winners on Polymarket?

<a href="https://www.youtube.com/shorts/GXKRDYiUTg0"><img src="cover.png" width="270" alt="Watch the video: copy the winners on Polymarket? We tested it"></a>

**Video:** [Copy the Winners on Polymarket? We Tested It](https://www.youtube.com/shorts/GXKRDYiUTg0) (84 seconds). [All tests](../README.md)

## Answer

**No. A few wallets are really good, but when you come one minute later, their profit is gone.** Copying the winners: **busted**. Real skill: **survived**, but very rare.

| Question | Result | Where it comes from |
|---|---|---|
| How many wallets have traded? | 3,353,498 | `who_wins.py` |
| How many made money? | 27 of 100. The typical wallet lost about $5 | `who_wins.py` |
| How many made more than $100? | 7 of 100 | `who_wins.py` |
| Do winners win again? | Of 100 winners of round 1, 49 won round 2, 29 won rounds 2 and 3, and 18 won all four. Luck alone: 42, 20 and 9 | two samples together; `who_wins.py` repeats it with a smaller one |
| Do they lose it later? | 57 of those 100 lost money in rounds 2 to 4 together. Of the losers of round 1, 63 of 100 | same |
| How many active wallets passed a strict test? | 37 of 1,832 | `luck.py` |
| How many would pass by luck? | about 12 | `luck.py` |
| Did the 37 keep winning? | Four rounds later, 29 of the 33 who still traded were in profit. All other active wallets: 51% | `luck.py` |
| Did they win every round? | 10 of the 26 who traded in all four rounds (38%). All others: 18% | `luck.py` |
| What did the 37 earn later? | +$6.2 for every $100 on the 2,253 trades we could copy | `copy_winners.py` |
| What did a copy earn on the same trades? | -$0.7 for every $100, close to zero. The price was already 2.4 cents higher | `copy_winners.py` |

Numbers from the whole history end on 24 December 2026. If you run the script later, they will be a little different.

## The copy bot

`copy_bot.py` copies any wallet **on paper**. It has no keys and cannot place a bet. No packages needed.

```
python copy_bot.py check 0xWALLET
python copy_bot.py watch 0xWALLET
```

- **check** takes the last purchases of the wallet and shows what you would get one minute later.
- **watch** waits for new purchases and copies them at the price the sellers really ask.

The address is on the public profile of a trader. The public feed of Polymarket is late by itself, sometimes by minutes. The bot writes the real delay next to every trade.

## Run the tests

**Luck and copying, a few seconds:**

```
pip install numpy
python luck.py
python copy_winners.py
```

**All wallets, about 50 minutes, no packages needed:**

```
python who_wins.py
```

## The four rounds

One more win proves little, so we look at four rounds in a row.

- **All wallets:** we take wallets active in at least 4 months and cut their active months into four equal parts. "Luck" means that every round is won with the usual chance of that round, and the past does not matter.
  We joined two samples, 6,918 random wallets with 1,094 winners of round 1, so the numbers can be wrong by about 3. `who_wins.py` takes only 1,500 wallets: expect a difference of up to 7. Our own run gave 52, 33 and 21.
- **The 37:** they were chosen on trades before 1 October 2026. The four rounds are 1 October to 14 November, cut into four equal pieces.

## The strict test

We took wallets with at least 30 markets, 20 events and 12 active days from 15 August to 30 September 2026. A wallet passes when all four are true:

1. its profit is at least two standard errors above zero, after prices and fees;
2. it is still in profit without its best event;
3. it made money in the first half of the period;
4. it made money in the second half too.

Then we did the same with luck. Every event kept its size, but a coin decided whether it was a win or a loss. We repeated this 3,000 times: about 12 wallets passed on average, most often 6 to 20.

So about 25 of the 37 probably have real skill. The test cannot say which ones.

## How we copied

- We took the first trade of a winner in every market and side, from 1 October to 14 November 2026: 7,248 trades.
- The copy pays the first real price on the same side, from 1 to 61 minutes later, and the fee. Then it holds until the end.
- Only 2,253 trades had such a price. For the others we do not know what you would pay. If it is 1 cent more than the winner paid, copying all trades loses $1.7 for every $100.
- The error is about 1 cent a share, so the copy may be slightly above or below zero.

## What the 37 do

- **14 buy bets that are almost settled,** at 95 to 99 cents, and earn 1 to 2 percent.
- **13 know one topic:** speeches, AI, the economy, new listings.
- **8 trade like bots,** hundreds of times a day.
- **2 do not fit any group.**

The grouping is ours, and it is rough.

## What we do not know

- A wallet is not a person. One person can have several.
- The luck test has no sports and covers a short time.
- Bets that protect a position somewhere else are not visible.
- Nobody knows how much money people put in, so there is no yearly return here.

## Data

Public data of Polymarket. We are not connected with Polymarket. The two files in `data` are our own calculations, without addresses and names: profit per wallet and event, and the prices of the copied trades.

This is research, not investment advice, and not an invitation to bet.
