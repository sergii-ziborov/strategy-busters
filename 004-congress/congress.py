"""Can you copy the stock trades of the US Congress?

    pip install numpy
    python congress.py                       # all portfolios, a few seconds
    python congress.py --from 2022-05        # another start
    python congress.py --weeks 13            # the big portfolio uses the reports of the last 13 weeks, not 26

Every Friday the portfolio is built again, only from reports that were already public. Prices are closing prices without dividends,
and so are the S&P 500 fund (SPY) and the Nasdaq-100 fund (QQQ). This is research, not investment advice.
"""
import argparse
import csv
import gzip
from datetime import date
from pathlib import Path

import numpy as np

DATA = Path(__file__).parent / "data"
COST = 0.001  # of everything that is bought or sold


def load():
    """Prices by week, and dollars in the reports that became public since the Friday before: money[group][week, stock]."""
    p = {k: v for k, v in np.load(DATA / "prices.npz").items()}
    p["price"], p["market"], p["nasdaq"] = (p[k].astype(float) for k in ("price", "market", "nasdaq"))
    row = {s: i for i, s in enumerate(p["stock"])}
    money = {group: np.zeros(p["price"].shape) for group in ("bought", "sold", "big bought", "big sold", "with pay")}
    with gzip.open(DATA / "trades.csv.gz", "rt") as f:
        for r in csv.DictReader(f):
            week, stock = np.searchsorted(p["week"], r["filed"], side="right"), row[r["stock"]]
            if week == len(p["week"]):
                continue
            kind, usd = r["kind"], float(r["usd"])
            if kind in ("bought", "sold"):
                money[kind][week, stock] += usd
            if r["paper"] == "0":  # the amounts in scanned paper reports are often read wrong, so the big portfolios do not use them
                if kind in ("bought", "sold"):
                    money["big " + kind][week, stock] += usd
                if kind == "bought" or (kind == "award" and r["side"] == "buy"):
                    money["with pay"][week, stock] += usd
    return p, money


def recent(money, weeks):
    """Dollars in the reports of the last weeks."""
    total = np.vstack([np.zeros(money.shape[1]), np.cumsum(money, axis=0)])
    end = np.arange(1, len(money) + 1)
    return total[end] - total[np.maximum(end - weeks, 0)]


def late(money, weeks):
    """The same reports, but we hear about them later."""
    return np.vstack([np.zeros((weeks, money.shape[1])), money[:-weeks]])


def equal(dollars):
    """The same money in every stock."""
    chosen = dollars > 0
    return chosen / np.maximum(chosen.sum(axis=1, keepdims=True), 1)


def by_size(dollars, top=10, cap=0.5):
    """The ten largest: more dollars - more weight, but not more than half of the money in one stock."""
    out = np.zeros_like(dollars)
    for t, d in enumerate(dollars):
        best = np.argsort(-d, kind="stable")[:top]
        best = best[d[best] > 0]
        if len(best):
            w = d[best] / d[best].sum()
            if w.max() > cap and len(w) > 1:
                k = w.argmax()
                rest = np.arange(len(w)) != k
                w[rest] *= (1 - cap) / w[rest].sum()
                w[k] = cap
            out[t, best] = w
    return out


def run(weight, p, first, last, cost=COST):
    """Weekly growth of a portfolio between two weeks."""
    price, held, growth = p["price"], np.zeros(p["price"].shape[1]), []
    for t in range(first, last):
        target = weight[t] * (p["traded"][t] | (held > 0))  # no price this week: nothing is bought, what we have we keep
        target = target / target.sum() if target.sum() > 0 else target
        fee = cost * np.abs(target - held).sum()
        have = np.flatnonzero(target)
        change = price[t + 1, have] / price[t, have] - 1
        g = target[have] @ change
        growth.append((1 + g) * (1 - fee) - 1)
        held = np.zeros(price.shape[1])
        held[have] = target[have] * (1 + change) / (1 + g)
    return np.array(growth)


def yearly(growth, weeks, first, last):
    days = (date.fromisoformat(str(weeks[last])) - date.fromisoformat(str(weeks[first]))).days
    return np.prod(1 + growth) ** (365.25 / days) - 1


def fall(growth):
    path = np.cumprod(np.r_[1, 1 + growth])
    return (path / np.maximum.accumulate(path) - 1).min()


def wins(one, other, weeks, first):
    """Periods of one year, a new one starts every month: how often did the first portfolio grow more?"""
    one, other = (np.r_[0, np.cumsum(np.log1p(g))] for g in (one, other))
    starts = [i for i in range(1, len(one) - 52) if weeks[first + i][:7] != weeks[first + i - 1][:7]]
    return sum(one[i + 52] - one[i] > other[i + 52] - other[i] for i in starts), len(starts)


def players(money, weeks=26):
    return {
        "Everyone: all they bought": equal(recent(money["bought"], 26)),
        "Everyone: all they SOLD": equal(recent(money["sold"], 26)),
        "Big: the largest purchases": by_size(recent(money["big bought"], weeks)),
        "Big, reports a year old": by_size(recent(late(money["big bought"], 52), weeks)),
        "Big: the largest SALES": by_size(recent(money["big sold"], weeks)),
        "Big, with pay in shares": by_size(recent(money["with pay"], weeks)),
    }


def main():
    args = argparse.ArgumentParser(description="Copy Congress. Research, not advice.")
    args.add_argument("--from", dest="first", help="for example 2022-05")
    args.add_argument("--weeks", type=int, default=26, help="how old the reports of the big portfolio may be")
    args = args.parse_args()
    p, money = load()
    weeks, teams = p["week"], players(money, args.weeks)
    last = len(weeks) - 1
    for start in [args.first] if args.first else ["2016-01", "2020-04", "2022-05"]:
        first = int(np.searchsorted(weeks, start))
        rows = {name: p[key][first + 1:] / p[key][first:-1] - 1 for name, key in (("The market: S&P 500", "market"), ("Nasdaq-100", "nasdaq"))}
        rows |= {name: run(weight, p, first, last) for name, weight in teams.items()}
        print(f"\n{weeks[first]} to {weeks[last]}\n{'':28}a year   $1,000 became   worst fall   t to the S&P 500   years ahead of it")
        for name, growth in rows.items():
            gap = growth - rows["The market: S&P 500"]
            won, n = wins(growth, rows["The market: S&P 500"], weeks, first)
            t = f"{gap.mean() / gap.std(ddof=1) * np.sqrt(len(gap)):12.1f}{won:18} of {n}" if gap.any() else ""
            print(f"{name:28}{100 * yearly(growth, weeks, first, last):5.1f}%{1000 * np.prod(1 + growth):14,.0f}{100 * fall(growth):13.0f}%{t}")
        big = rows["Big: the largest purchases"]
        for name, other in (("reports a year old", "Big, reports a year old"), ("their largest sales", "Big: the largest SALES")):
            print("Fresh purchases beat {} in {} of {} one-year periods".format(name, *wins(big, rows[other], weeks, first)))


if __name__ == "__main__":
    main()
