"""Do bots win on Polymarket? Very active wallets against everybody else, winners and losers together.

    pip install numpy
    python bots.py                          # the table of the video, a few seconds
    python bots.py --fills 10000 --a-day 50 # your own border for "very active"
    python bots.py --since 2025             # only wallets that began in 2025 or later (without those of unknown age)
    python bots.py --active                 # only wallets active in the last 30 days

data/wallets.csv is our own random sample of all 3,353,498 wallets plus the 920 largest ones, read from the public data API of Polymarket
on 24-28 December 2026. One row is one wallet, without its address, numbers rounded; the largest wallets can still be recognised by
their numbers. "weight": how many wallets of the whole site the row stands for. "turnover_usd": everything bought and sold.
"days": from the day the wallet was made to its last update. It is empty for some wallets, all of them with under 1,000 trades.
"result_usd": the whole life of the wallet with open bets, fees, rebates and rewards.
Nobody can see who presses the button: "very active" is our border, not a proof of a program. Bots are allowed on Polymarket.
This is research, not investment advice, and not an invitation to bet.
"""
import argparse
import csv
from pathlib import Path

import numpy as np

SIZES = (("under $100,000", 0, 1e5), ("$100,000 to $1m", 1e5, 1e6), ("$1m and more", 1e6, 1e99))


def load():
    with open(Path(__file__).parent / "data" / "wallets.csv") as f:
        rows = list(csv.DictReader(f))
    return {k: np.array([float(r[k] or "nan") for r in rows]) for k in rows[0]}


def draws(d, times=1000, seed=7):
    """The same sample drawn again and again inside every layer. Row = one new draw, column = how often a wallet is in it."""
    rng, sure = np.random.default_rng(seed), d["certain"] > 0
    counts = np.tile(sure.astype(np.float32), (times, 1))
    for k in np.unique(d["layer"]):
        i = np.flatnonzero((d["layer"] == k) & ~sure)
        for row in counts:
            row[i] = np.bincount(rng.integers(len(i), size=len(i)), minlength=len(i))
    return counts


def share(d, mask, good, again):
    """Percent of wallets in the group for which "good" is true, with a 95% range: how much can chance change the answer?"""
    part, whole = d["weight"] * mask * good, d["weight"] * mask
    low, high = np.percentile(100 * (again @ part) / np.maximum(again @ whole, 1e-9), [2.5, 97.5])
    return 100 * part.sum() / whole.sum(), low, high


def total(d, mask, again):
    """All results of the group together, in millions of dollars, with a 95% range."""
    money = d["weight"] * d["result_usd"] * mask / 1e6
    return money.sum(), *np.percentile(again @ money, [2.5, 97.5])


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--fills", type=int, default=5000, help="at least so many trades in the whole life")
    p.add_argument("--a-day", type=float, default=20, help="at least so many trades a day")
    p.add_argument("--since", type=int, default=0, help="first year of the wallet")
    p.add_argument("--active", action="store_true", help="only wallets active in the last 30 days")
    a = p.parse_args()
    if a.fills < 1000 or not a.a_day > 0:
        p.error("--fills must be 1000 or more and --a-day above zero")
    if a.since and not 2020 <= a.since <= 2026:
        p.error("--since must be a year from 2020 to 2026")
    d = load()
    again = draws(d)
    active = (d["fills"] >= a.fills) & (d["fills"] / d["days"] >= a.a_day)
    known, win, w = ((d["first_year"] >= a.since) | (a.since == 0)) & ((d["active_30d"] > 0) | (not a.active)), d["result_usd"] > 0, d["weight"]
    print(f"Very active: {a.fills:,} trades or more, {a.a_day:g} a day or more\n")
    print(f"{'turnover':18s}{'who':14s}{'in the sample':>14s}{'on the site':>13s}{'in profit':>11s}   95% range{'all together':>16s}   95% range")
    for name, low, high in SIZES:
        size = known & (d["turnover_usd"] >= low) & (d["turnover_usd"] < high)
        for who, m in (("very active", size & active), ("all others", size & ~active)):
            if m.sum() < 20:
                print(f"{name:18s}{who:14s}{m.sum():14d}   too few")
                continue
            x, lo, hi = share(d, m, win, again)
            money, least, most = total(d, m, again)
            print(f"{name:18s}{who:14s}{m.sum():14,d}{w[m].sum():13,.0f}{x:10.0f}%   {lo:3.0f}-{hi:.0f}%{money:+14.0f}m   {least:+.0f} to {most:+.0f}")
    m = known & active
    x, lo, hi = share(d, m, win, again)
    print(f"\nAll very active wallets: {w[m].sum():,.0f}, in profit {x:.0f}% ({lo:.0f}-{hi:.0f}%)")
    x, lo, hi = share(d, known & ~active, win, again)
    print(f"All other wallets: {w[known & ~active].sum():,.0f}, in profit {x:.0f}% ({lo:.0f}-{hi:.0f}%)")
    x, lo, hi = share(d, known, win, again)
    print(f"All wallets: {w[known].sum():,.0f}, in profit {x:.0f}% ({lo:.0f}-{hi:.0f}%)")
    gain = w * np.maximum(d["result_usd"], 0)
    print(f"Very active wallets took {100 * gain[m].sum() / gain[known].sum():.0f}% of the profit of all winners")


if __name__ == "__main__":
    main()
