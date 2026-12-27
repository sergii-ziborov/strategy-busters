"""Who picks coins better: a coin flip, the crowd, crypto Twitter or a neural net that never saw the future?

    pip install numpy
    python who_picks.py                    # every month since 2021, about 3 minutes
    python who_picks.py --month 2024-12    # what everybody bought that month

Everybody buys 20 coins for the same money at the first weekly close of a month and sells one year later.
  random    20 coins out of all that trade, 2,000 times
  popular   the 20 most traded coins of the last 12 weeks
  tweets    20 coins that known crypto accounts called in the last 30 days (data/tweeted_coins.csv, see tweets_to_coins.py)
  net       a small neural net, trained from zero for every purchase, only on results that were already known on that day
Bitcoin is not in the baskets, because we compare with it. Prices: Binance Vision, CC BY-NC-SA 4.0. Research, not advice.
"""
import argparse
import collections
import csv
import os
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")  # one core for each process

import numpy as np

from hundred_coins import load

HOLD, SIZE, COPIES = 52, 20, 40


def place(v):
    """The place of every coin among the others, from -1 to 1. Unknown is 0."""
    out, k = np.zeros(len(v)), np.flatnonzero(~np.isnan(v))
    out[k] = (np.argsort(np.argsort(v[k])) / max(len(k) - 1, 1) - 0.5) * 2
    return out


def pool(m, j):
    return np.sort(m.coins(j)[m.coins(j) != m.btc])


def features(m, j):
    """What was known about every coin in week j."""
    q, price, turnover, btc = pool(m, j), m.price, m.turnover, m.last[m.btc]
    move = lambda h: np.log(price[q, j] / price[q, j - h]) if j >= h else np.full(len(q), np.nan)
    swing = np.nanstd(np.diff(np.log(price[q, max(0, j - 26) : j + 1]), axis=1), axis=1)
    money, lately = np.nanmedian(turnover[q, max(0, j - 11) : j + 1], axis=1), np.nanmedian(turnover[q, max(0, j - 2) : j + 1], axis=1)
    age = (~np.isnan(price[q, : j + 1])).sum(axis=1).astype(float)
    coin = [place(v) for v in (move(4), move(13), move(26), move(52), price[q, j] / np.nanmax(price[q, : j + 1], axis=1), swing, money, lately / money, age)]
    past = lambda h: np.clip(np.log(btc[j] / btc[max(0, j - h)]), -2, 2)
    market = (past(13), past(52) / 2, 2 * btc[j] / np.nanmax(btc[: j + 1]) - 1)
    return q, np.array(coin + [np.full(len(q), v) for v in market]).T


def train(x, y, seed, layers=(16, 8), epochs=6, rate=0.004, decay=1e-3):
    """A plain network with two hidden layers and Adam."""
    rng, sizes = np.random.default_rng(seed), (x.shape[1], *layers, 1)
    weights = [rng.normal(0, np.sqrt(2 / a), (a, b)) for a, b in zip(sizes, sizes[1:])]
    shifts, step = [np.zeros(b) for b in sizes[1:]], 0
    params = weights + shifts
    first, second = [np.zeros_like(p) for p in params], [np.zeros_like(p) for p in params]
    for _ in range(epochs):
        order = rng.permutation(len(x))
        for k in range(0, len(order) - 1, 256):
            i = order[k : k + 256]
            out = [x[i]]
            for w, b in zip(weights[:-1], shifts[:-1]):
                out.append(np.maximum(out[-1] @ w + b, 0))
            error = 2 * ((out[-1] @ weights[-1] + shifts[-1])[:, 0] - y[i])[:, None] / len(i)
            grad_w, grad_b = [], []
            for n in range(len(weights) - 1, -1, -1):
                grad_w.insert(0, out[n].T @ error + decay * weights[n])
                grad_b.insert(0, error.sum(axis=0))
                if n:
                    error = (error @ weights[n].T) * (out[n] > 0)
            step += 1
            for p, g, a, b in zip(params, grad_w + grad_b, first, second):
                a += 0.1 * (g - a)
                b += 0.001 * (g * g - b)
                p -= rate * (a / (1 - 0.9**step)) / (np.sqrt(b / (1 - 0.999**step)) + 1e-8)

    def predict(z):
        for w, b in zip(weights[:-1], shifts[:-1]):
            z = np.maximum(z @ w + b, 0)
        return (z @ weights[-1] + shifts[-1])[:, 0]

    return predict


def net(m, known, j):
    """Only weeks whose one-year result was over by week j are used for training."""
    past = [s for s in range(12, j - HOLD + 1) if len(known(s)[0]) >= SIZE]
    x = np.concatenate([known(s)[1] for s in past])
    y = np.concatenate([place(m.result(s, HOLD)[known(s)[0]]) / 2 for s in past])
    q, now = known(j)
    score = np.mean([train(x, y, 100 + k)(now) for k in range(COPIES)], axis=0)
    return q[np.argsort(-score)]


def start(market):
    global M, SEEN
    M, SEEN = market, {}


def known(s):
    if s not in SEEN:
        SEEN[s] = features(M, s)
    return SEEN[s]


def everybody(job):
    j, called = job
    q = pool(M, j)
    busy = M.coins(j)
    index = {M.names[i][:-4]: i for i in q}
    picks = {"popular": busy[busy != M.btc], "net": net(M, known, j)}
    for archive, coins in called.items():
        coins = np.array([index[c] for c in coins if c in index], dtype=int)
        if len(coins) >= 10:
            picks["tweets " + archive] = coins
    return j, {k: v[:SIZE] for k, v in picks.items()}


def called_coins():
    out = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in csv.DictReader(open(Path(__file__).parent / "data/tweeted_coins.csv")):
        out[r["month"]][r["archive"]].append(r["coin"])
    return out


def percent(v):
    return f"{100 * (v - 1):+.0f}%"


def main():
    args = argparse.ArgumentParser(description="Who picks coins better? Research, not advice.")
    args.add_argument("--month", help="for example 2024-12")
    args = args.parse_args()
    market, called, rng = load(), called_coins(), np.random.default_rng(30)
    months = [(f"{y}-{n:02}", j) for y, n, j in market.months(2021, HOLD) if args.month in (None, f"{y}-{n:02}")]
    if not months:
        raise SystemExit("This month has no full year yet.")
    print(f"training {COPIES * len(months)} small networks", flush=True)
    with Pool(min(max((os.cpu_count() or 2) - 2, 1), len(months), 8), start, (market,)) as workers:
        picks = dict(workers.imap_unordered(everybody, [(j, dict(called[name])) for name, j in months]))
    rows = collections.defaultdict(list)
    for name, j in months:
        r, q = market.result(j, HOLD), pool(market, j)
        for who, coins in picks[j].items():
            luck = np.array([r[rng.choice(q, len(coins), replace=False)].mean() for _ in range(2000)])
            rows[who].append((r[coins].mean(), 100 * (luck < r[coins].mean()).mean(), r[market.btc], np.median(luck), name))
            if args.month:
                print(f"{who:9} $1,000 -> ${1000 * r[coins].mean():6,.0f}, better than {rows[who][-1][1]:.0f}% of random sets: " + " ".join(market.names[i][:-4] for i in coins))
        if args.month:
            print(f"random    $1,000 -> ${1000 * np.median(luck):6,.0f}\nbitcoin   $1,000 -> ${1000 * r[market.btc]:6,.0f}")
    if args.month:
        return
    for title, base in (("all months since 2021", "popular"), ("months of archive B", "tweets B"), ("months of archive A", "tweets A")):
        names = {r[4] for r in rows[base]}
        one = [r for r in rows["popular"] if r[4] in names]
        print(f"\n{title}: {len(one)} purchases, {one[0][4]} to {one[-1][4]}, one year each")
        print(f"  random    typical {percent(np.median([r[3] for r in one]))}")
        for who in ("popular", "tweets A", "tweets B", "net"):
            v = [r for r in rows[who] if r[4] in names]
            if len(v) == len(one):
                got, rank, btc = (np.array([r[k] for r in v]) for k in (0, 1, 2))
                print(f"  {who:9} typical {percent(np.median(got))}, in plus {(got > 1).sum()} of {len(v)}, better than bitcoin {(got > btc).sum()}, better than {rank.mean():.0f}% of random sets")
        print(f"  bitcoin   typical {percent(np.median([r[2] for r in one]))}, in plus {sum(r[2] > 1 for r in one)} of {len(one)}")


if __name__ == "__main__":
    main()
