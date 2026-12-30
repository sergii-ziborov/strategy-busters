"""We buy only stocks with funny tickers, like CAKE. Do they beat the market?

    pip install numpy
    python funny.py                          # the numbers of the video
    python funny.py --words CAKE BOOM LUV    # your own words, any tickers
    python funny.py --votes 3                # only words that all three judges found funny (1, 2 or 3)
    python funny.py --month 7                # a new purchase every July (1, 4, 7 or 10)
    python funny.py --since 2018             # the first year
    python funny.py --price 20               # only stocks from $20
    python funny.py --zero                   # a company that vanished for an unknown reason is worth zero
    python funny.py --list                   # all funny words and the years in which we held them
    python funny.py --more                   # food against animals, three words by chance, without the best and the worst stock

Once a year we sell everything and buy all funny tickers for equal money. 10,000 random portfolios buy as many random stocks of the same list.
data/stocks.npz: US stocks from $5, their tickers and the growth over the next 12 months, from public files of the SEC. data/words.csv: the votes
of three AI judges who saw only the tickers. In a year without any of your words the money waits as cash. Prices without dividends, also for the S&P 500 fund. This is research, not investment advice.
"""
import argparse
import csv
from pathlib import Path

import numpy as np

DATA = Path(__file__).parent / "data"
COST = 0.001  # of everything bought and of everything sold


def load():
    d = dict(np.load(DATA / "stocks.npz"))
    d["ticker"], d["growth"] = d["ticker"].astype(str), d["growth"].astype(float)
    return d


def votes():
    with open(DATA / "words.csv", encoding="utf8") as f:
        return {r["ticker"]: int(r["votes"]) for r in csv.DictReader(f)}


def groups():
    """Words of food and drink, words of animals."""
    with open(DATA / "words.csv", encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    return [{r["ticker"] for r in rows if r["group"] == g} for g in ("food", "animal")]


def few(r, words, count=3, tries=10000, seed=1):
    """Money of portfolios made of a few of our words drawn by chance. A year without any of them: cash."""
    years = [dict(zip(h.tolist(), e[0])) for h, e in zip(r["held"], r["each"])]
    rng, out, words = np.random.default_rng(seed), np.ones(tries), sorted(words)
    for k in range(tries):
        chosen = rng.choice(words, count, replace=False)
        for y in years:
            x = [y[w] for w in chosen if w in y]
            if x:
                out[k] *= np.mean(x) * (1 - COST) ** 2
    return 1000 * out


def play(d, words, month=1, since=2016, price=5.0, zero=False, tries=10000, seed=20):
    """Growth in every year, costs included: funny stocks, random portfolios [year, try], all stocks, the fund. And who was held."""
    rng, out = np.random.default_rng(seed), dict(year=[], funny=[], random=[], all=[], fund=[], held=[], each=[])
    words = np.array(sorted(words))
    for k, day in enumerate(d["day"]):
        if day // 100 % 100 != month or day // 10000 < since:
            continue
        i = np.flatnonzero((d["where"] == k) & (d["price"] >= price))
        g = d["growth"][i].copy()
        g[d["end"][i] == 3] = 0  # bankrupt
        if zero:
            g[d["end"][i] == 2] = 0
        funny = np.isin(d["ticker"][i], words)
        n = int(funny.sum())
        net = (1 - COST) ** 2
        out["year"].append(int(day) // 10000)
        out["funny"].append(g[funny].mean() * net if n else 1.0)  # nothing to buy: cash
        out["random"].append(np.ones(tries) if n == 0 else np.concatenate([g[np.argpartition(rng.random((500, len(g))), n - 1, axis=1)[:, :n]].mean(axis=1) for _ in range(tries // 500)]) * net)
        out["all"].append(g.mean() * net)
        out["fund"].append(d["fund"][k])
        out["held"].append(d["ticker"][i][funny])
        out["each"].append((g[funny], g))
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--words", nargs="+", metavar="TICKER", help="your own tickers instead of ours")
    p.add_argument("--votes", type=int, default=2, choices=(1, 2, 3))
    p.add_argument("--month", type=int, default=1, choices=(1, 4, 7, 10))
    p.add_argument("--since", type=int, default=2016)
    p.add_argument("--price", type=float, default=5)
    p.add_argument("--zero", action="store_true")
    p.add_argument("--list", action="store_true")
    p.add_argument("--more", action="store_true")
    a = p.parse_args()
    if not 2016 <= a.since <= 2026:
        p.error("--since from 2016 to 2026")
    if not 5 <= a.price <= 1000:
        p.error("--price from 5 to 1000: cheaper stocks are not in the data")
    d = load()
    words = {w.upper() for x in a.words for w in x.split(",") if w} if a.words else {w for w, v in votes().items() if v >= a.votes}
    r = play(d, words, a.month, a.since, a.price, a.zero)
    held = set(np.concatenate(r["held"]).tolist())
    if not held:
        p.error("no stock of the list had such a ticker on the days of purchase: " + " ".join(sorted(words)))
    if a.words and words - held:
        print("Never in the list on the days of purchase:", " ".join(sorted(words - held)), "\n")
    random = 1000 * np.prod(r["random"], axis=0)
    funny, average, fund = (1000 * np.prod(r[k]) for k in ("funny", "all", "fund"))
    print("Growth in one year. The last year ends on 27 November 2026.\n\nyear  stocks   funny  typical random  S&P 500 fund  random ones behind")
    for y, h, x, q, f in zip(r["year"], r["held"], r["funny"], r["random"], r["fund"]):
        print(f"{y}{len(h):8d}" + (f"{x - 1:+8.0%}{np.median(q) - 1:+16.0%}{f - 1:+14.0%}{(q < x).mean():20.0%}" if len(h) else f"{'cash':>8s}{'cash':>16s}{f - 1:+14.0%}"))
    print(f"\n$1,000 became: funny tickers ${funny:,.0f}, typical random portfolio ${np.median(random):,.0f}, S&P 500 fund ${fund:,.0f}, all stocks of the list ${average:,.0f}")
    print(f"Of {len(random):,} random portfolios {(random < funny).sum():,} had less than the funny one and {(random > fund).sum():,} had more than the fund")
    mine, every = (np.concatenate([e[k] > f for e, f in zip(r["each"], r["fund"])]).mean() for k in (0, 1))
    print(f"Better than the fund in their year: {mine:.0%} of the funny stocks, {every:.0%} of all stocks")
    if max(map(len, r["held"])) < 10:
        print("With so few stocks a win is mostly luck. See --more")
    if a.more and not a.words:
        food, zoo = groups()
        for name, w in (("food", food), ("animals", zoo), ("the other words", words - food - zoo)):
            g = play(d, w & words, a.month, a.since, a.price, a.zero, tries=500)
            print(f"{name:16s}${1000 * np.prod(g['funny']):,.0f}, {min(map(len, g['held']))} to {max(map(len, g['held']))} stocks a year")
        cut = lambda pick: 1000 * np.prod([(e[0].sum() - pick(e[0])) / (len(e[0]) - 1) * (1 - COST) ** 2 for e in r["each"]])
        print(f"Every year without its best stock ${cut(np.max):,.0f}, without its worst ${cut(np.min):,.0f}")
        three = few(r, words)
        print(f"Three of the words drawn by chance, 10,000 times: typical ${np.median(three):,.0f}, more than the fund in {(three > fund).mean():.0%} of the draws")
    if a.list:
        when = {}
        for y, h in zip(r["year"], r["held"]):
            for w in h:
                when.setdefault(str(w), []).append(y)
        print()
        for w in sorted(when):
            print(f"{w:6s}", *when[w])


if __name__ == "__main__":
    main()
