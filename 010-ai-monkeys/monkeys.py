"""AI against 10,000 monkeys: who picks stocks better?

    pip install numpy
    python monkeys.py                      # the match of the video, a few minutes
    python monkeys.py --stocks 50          # everybody buys 50 stocks, not 20
    python monkeys.py --month 7            # new stocks every July, not every January
    python monkeys.py --zero               # a company that vanished for an unknown reason is worth zero
    python monkeys.py --nets 5             # fewer nets in the AI, faster

Once a year everybody sells everything and buys 20 stocks traded in the USA for equal money. The monkeys choose blindly. The AI is a
small neural net that is trained again before every choice and sees only past prices. data/stocks.npz has one row for every stock and month:
9 numbers known on the evening before, and the growth over the next 12 months. Names are left out. Prices without dividends, also for
the S&P 500 fund. This is research, not investment advice.
"""
import argparse
import os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

COST = 0.001  # of everything bought and of everything sold
FIRST = 2018  # the first year of the match; the years before are only for learning


def load():
    d = {k: v for k, v in np.load(Path(__file__).parent / "data" / "stocks.npz").items()}
    return ranks(d)


def ranks(d):
    """Everything is compared with the other stocks of the same day: from -1, the lowest, to 1, the highest."""
    d["x"], d["growth"] = d["x"].astype(np.float32), d["growth"].astype(float)
    d["rank"], d["answer"] = np.zeros(d["x"].shape, np.float32), np.zeros(len(d["growth"]), np.float32)
    for m in np.unique(d["month"]):
        i = np.flatnonzero(d["month"] == m)
        place = lambda v: 2 * np.argsort(np.argsort(v, axis=0, kind="stable"), axis=0) / (len(i) - 1) - 1
        d["rank"][i], d["answer"][i] = place(d["x"][i]), place(d["growth"][i])
    return d


def train(x, y, seed):
    """A net with two hidden layers, 32 and 16. Plain Adam, 10 passes."""
    rng = np.random.default_rng(seed)
    sizes = (x.shape[1], 32, 16, 1)
    net = [p for a, b in zip(sizes, sizes[1:]) for p in (np.float32(rng.normal(size=(a, b)) / np.sqrt(a)), np.zeros(b, np.float32))]
    m, v, step = [np.zeros_like(p) for p in net], [np.zeros_like(p) for p in net], 0
    for _ in range(10):
        order = rng.permutation(len(x))
        for s in range(0, len(x), 512):
            i = order[s:s + 512]
            h1 = np.tanh(x[i] @ net[0] + net[1])
            h2 = np.tanh(h1 @ net[2] + net[3])
            e3 = 2 * (h2 @ net[4] + net[5] - y[i, None]) / len(i)
            e2 = e3 @ net[4].T * (1 - h2**2)
            e1 = e2 @ net[2].T * (1 - h1**2)
            grads = (x[i].T @ e1, e1.sum(0), h1.T @ e2, e2.sum(0), h2.T @ e3, e3.sum(0))
            step += 1
            for p, g, a, b in zip(net, grads, m, v):
                g = g + 1e-4 * p
                a += 0.1 * (g - a)
                b += 0.001 * (g * g - b)
                p -= 0.001 * (a / (1 - 0.9**step)) / (np.sqrt(b / (1 - 0.999**step)) + 1e-8)
    return net


def opinion(net, x):
    return (np.tanh(np.tanh(x @ net[0] + net[1]) @ net[2] + net[3]) @ net[4] + net[5])[:, 0]


def job(a):
    x, y, now, seed = a
    return opinion(train(x, y, seed), now)


def opinions(d, choices, nets, workers=None):
    """What every net thinks about every stock on every day of choice. Learns only from months whose answer was known a month before."""
    jobs = []
    for m in choices:
        old, now = d["known"] < m, d["month"] == m
        jobs += [(d["rank"][old], d["answer"][old], d["rank"][now], seed) for seed in range(nets)]
    with ProcessPoolExecutor(workers) as pool:
        out = list(pool.map(job, jobs))
    return [np.array(out[k * nets:(k + 1) * nets]) for k in range(len(choices))]


def monkeys(growth, stocks, count, rng):
    """Growth of the money of every monkey in one year: random stocks, no stock twice."""
    out = np.empty(count)
    for s in range(0, count, 1000):
        n = min(1000, count - s)
        pick = np.argpartition(rng.random((n, len(growth))), stocks, axis=1)[:, :stocks]
        out[s:s + n] = growth[pick].mean(axis=1)
    return out


def match(d, month=1, stocks=20, nets=20, count=10000, zero=False, workers=None, seed=2027, views=None):
    """Growth by year, costs included: monkeys [year, monkey], the AI [year], the average of all stocks [year], the fund [year]."""
    choices = [m for m in np.unique(d["month"]) if d["year"][m] >= FIRST and d["calendar"][m] == month and d["fund"][m] > 0]
    views = views or opinions(d, choices, nets, workers)
    rng, out = np.random.default_rng(seed), dict(year=[int(d["year"][m]) for m in choices], monkeys=[], ai=[], all=[], fund=[], single=[])
    for m, view in zip(choices, views):
        i = d["month"] == m
        g = d["growth"][i].copy()
        g[d["end"][i] == 3] = 0  # bankrupt
        if zero:
            g[d["end"][i] == 2] = 0
        net = lambda x: x * (1 - COST) ** 2
        best = lambda v: g[np.argsort(-v, kind="stable")[:stocks]].mean()
        out["monkeys"].append(net(monkeys(g, stocks, count, rng)))
        out["ai"].append(net(best(view.mean(axis=0))))
        out["single"].append([net(best(v)) for v in view])
        out["all"].append(net(g.mean()))
        out["fund"].append(d["fund"][m])
    return {k: np.array(v) for k, v in out.items()} | {"views": views}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--stocks", type=int, default=20)
    p.add_argument("--month", type=int, default=1, choices=range(1, 13), metavar="1-12")
    p.add_argument("--nets", type=int, default=20)
    p.add_argument("--zero", action="store_true")
    a = p.parse_args()
    if not 1 <= a.stocks <= 500 or not 1 <= a.nets <= 200:
        p.error("--stocks from 1 to 500, --nets from 1 to 200")
    r = match(load(), a.month, a.stocks, a.nets, zero=a.zero)
    end = 1000 * r["monkeys"].prod(axis=0)
    ai, fund, average = (1000 * r[k].prod() for k in ("ai", "fund", "all"))
    print("Growth in one year. The last year ends on 27 November 2026.\n\nyear  typical monkey      AI  S&P 500 fund  monkeys behind the AI")
    for y, m, x, f in zip(r["year"], r["monkeys"], r["ai"], r["fund"]):
        print(f"{y}  {np.median(m) - 1:+14.0%}{x - 1:+8.0%}{f - 1:+14.0%}{(m < x).mean():23.0%}")
    print(f"\n$1,000 became: AI ${ai:,.0f}, typical monkey ${np.median(end):,.0f}, S&P 500 fund ${fund:,.0f}, all stocks of the list ${average:,.0f}")
    print(f"The best monkey ${end.max():,.0f}, the worst ${end.min():,.0f}")
    print(f"Of {len(end):,} monkeys {(end > ai).sum():,} beat the AI and {(end > fund).sum():,} beat the fund")


if __name__ == "__main__":
    main()
