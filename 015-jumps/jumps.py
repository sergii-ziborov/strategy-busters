"""This stock jumped 30% today. Should you buy it?

    pip install numpy
    python jumps.py                      # jumps of 30% and more, held for 63 trading days (about 90 days)
    python jumps.py --jump 100           # only jumps of 100% and more
    python jumps.py --days 21            # hold 5, 21, 63, 126 or 252 trading days
    python jumps.py --price 10           # only stocks that cost $10 or more before the jump
    python jumps.py --fallen 70          # only stocks 70% or more below their highest close of 12 months

Data: data/jumps.npz, made from the public fails-to-deliver files of the SEC. No names of companies.
No costs, no taxes, no dividends. This is research, not investment advice.
"""
import argparse
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent


def load():
    with np.load(HERE / "data" / "jumps.npz") as z:
        return {k: z[k] for k in z.files}


def choose(z, jump=0.3, days=63, price=1.0, fallen=0.0):
    """Places of the jumps: long enough before the end of the data, and one company at most once in 63 trading days."""
    h = int(np.flatnonzero(z["days"] == days)[0])
    ok = (z["jump"] >= jump - 1e-6) & (z["price"] >= price) & (z["high"] <= 1 - fallen) & ~np.isnan(z["own"][:, h, 0])
    last, out = {}, []
    for i in np.flatnonzero(ok):  # the file is in the order of the day of purchase
        company, day = int(z["company"][i]), int(z["index"][i])
        if day - last.get(company, -999) >= 63:
            last[company] = day
            out.append(i)
    return np.array(out, int), h


def summary(z, i, h):
    """Numbers for the jumps and for similar stocks. Every jump has the same weight."""
    own, similar = z["own"][i, h].astype(float), z["similar"][i, h].astype(float)
    return dict(
        typical=(np.median(own[:, 0]), np.median(z["spread"][i, h])),
        average=(own[:, 0].mean(), similar[:, 0].mean()),
        loss=((own[:, 0] < 0).mean(), similar[:, 4].mean()),
        half=(own[:, 2].mean(), similar[:, 2].mean()),
        double=(own[:, 1].mean(), similar[:, 1].mean()),
        gone=((own[:, 3] > 0).mean(), similar[:, 3].mean()),
    )


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--jump", type=float, default=30, help="smallest jump in one day, percent, 20 or more")
    p.add_argument("--days", type=int, default=63, choices=(5, 21, 63, 126, 252), help="trading days to hold")
    p.add_argument("--price", type=float, default=1, help="lowest price before the jump, $1 or more")
    p.add_argument("--fallen", type=float, default=0, help="at least so many percent below the highest close of 12 months")
    args = p.parse_args()
    if not args.jump >= 20:
        p.error("--jump must be 20 or more: smaller jumps are not in the data")
    if not args.price >= 1:
        p.error("--price must be 1 or more: cheaper stocks are not in the data")
    if not 0 <= args.fallen < 100:
        p.error("--fallen must be from 0 to 99")
    z = load()
    i, h = choose(z, args.jump / 100, args.days, args.price, args.fallen / 100)
    if len(i) < 20:
        p.error(f"too few jumps to say anything (found {len(i)})")
    s = summary(z, i, h)
    print(f"{len(i):,} jumps of {args.jump:g}% or more in one day, {len(np.unique(z['company'][i])):,} companies. "
          f"Bought at the next close, held {args.days} trading days\n")
    print(f"{'':34s}{'after a jump':>14s}{'similar stocks':>17s}")
    for name, k in (("typical result", "typical"), ("average result", "average")):
        print(f"{name:34s}{100 * s[k][0]:>+13.1f}%{100 * s[k][1]:>+16.1f}%")
    print(f"{'$1,000 became, typical':34s}{'$' + format(1000 + 1000 * s['typical'][0], ',.0f'):>14s}{'$' + format(1000 + 1000 * s['typical'][1], ',.0f'):>17s}")
    for name, k in (("ended with a loss", "loss"), ("lost half at some close", "half"), ("doubled at some close", "double"), ("vanished", "gone")):
        print(f"{name:34s}{100 * s[k][0]:>13.1f}%{100 * s[k][1]:>16.1f}%")
    fund = z["fund"][i, h].astype(float)
    print(f"\nThe S&P 500 fund on the same days: typical {100 * np.median(fund):+.1f}%, average {100 * fund.mean():+.1f}%")
    years = z["bought"][i] // 10000
    print(f"\n{'year':6s}{'jumps':>7s}{'average after a jump':>24s}{'average of similar stocks':>29s}")
    worse = 0
    for y in np.unique(years):
        k = years == y
        a, b = z["own"][i, h, 0][k].astype(float).mean(), z["similar"][i, h, 0][k].astype(float).mean()
        worse += a < b
        print(f"{y:<6d}{k.sum():>7d}{100 * a:>+23.1f}%{100 * b:>+28.1f}%")
    print(f"\nAfter a jump it was worse than similar stocks in {worse} of {len(np.unique(years))} years")


if __name__ == "__main__":
    main()
