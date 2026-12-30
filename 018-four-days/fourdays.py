"""Four days a month: the last trading day and the first three. Did they make most of the profit of stocks, and do they still?

    pip install numpy
    python fourdays.py                             # the numbers of the video
    python fourdays.py --from 1933 --to 1987       # your own years
    python fourdays.py --last 2 --first 5          # your own days: the last two and the first five
    python fourdays.py --cost 0.1                  # every switch costs 0.1%
    python fourdays.py --windows                   # all other groups of days in a row, for example trading days 4 to 7
    python fourdays.py --luck                      # random days of every month, 10,000 tries

Stocks and treasury bills: Kenneth R. French Data Library, built from CRSP: all US stocks, dividends included, every day since July 1926.
The script downloads the data into data/. No taxes. This is research, not investment advice.
"""
import argparse
import io
import re
import urllib.request
import zipfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
FRENCH = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"
AGENT = {"User-Agent": "Mozilla/5.0 (research script)"}
LAST_DAY = 20261030  # the last day in the video. For newer data take the last trading day of a full month and delete the folder data/
PARTS = ((1926, 1987), (1988, 2006), (2007, 2026))


def fetch(url, name):
    path = HERE / "data" / name
    if not path.exists():
        print("downloading", name, flush=True)
        path.parent.mkdir(exist_ok=True)
        answer = urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=120).read()
        if url.endswith(".zip"):
            archive = zipfile.ZipFile(io.BytesIO(answer))
            answer = archive.read(archive.namelist()[0])
        path.write_bytes(answer)
    return path.read_bytes().decode("latin1")


def french(name, digits):
    """The first table of a file: dates as text and numbers (0.01 is 1%)."""
    rows = re.findall(r"^\s*(\d{%d})\s*,(.*)$" % digits, fetch(FRENCH + name + "_CSV.zip", name + ".csv"), re.M)
    return [r[0] for r in rows], np.array([[float(x) for x in r[1].split(",")] for r in rows]) / 100


def market():
    """Days (20261030), the change of all stocks and of treasury bills on every day."""
    days, v = french("F-F_Research_Data_Factors_daily", 8)
    months, w = french("F-F_Research_Data_Factors", 6)
    where = {m: i for i, m in enumerate(months)}
    m = np.array([where[d[:6]] for d in days])
    spread = lambda monthly: ((1 + monthly) ** (1 / np.bincount(m)))[m]
    # the daily file is rounded to 0.01%, so every month is made to end as in the monthly file
    stocks = 1 + v[:, 0] + v[:, 3]
    stocks = stocks * spread((1 + w[:, 0] + w[:, 3]) / np.exp(np.bincount(m, np.log(stocks))) - 1)
    days = np.array([int(d) for d in days])
    keep = days <= LAST_DAY
    return days[keep], stocks[keep] - 1, spread(w[:, 3])[keep] - 1


def places(days):
    """For every day: its number in the month from the start (0 is the first trading day) and from the end (0 is the last)."""
    months = days // 100
    first = np.flatnonzero(np.r_[True, months[1:] != months[:-1]])
    length = np.diff(np.r_[first, len(days)])
    start = np.arange(len(days)) - np.repeat(first, length)
    return start, np.repeat(length, length) - 1 - start


def money(on, stocks, bills, cost=0.0):
    """What $1,000 became: always in stocks, and in stocks only on the chosen days. Also the number of switches."""
    switches = int((on[1:] != on[:-1]).sum())
    return 1000 * np.prod(1 + stocks), 1000 * np.prod(1 + np.where(on, stocks, bills)) * (1 - cost) ** switches, switches


def share(on, stocks):
    """The part of the growth (sum of logarithms) that was made on the chosen days."""
    growth = np.log1p(stocks)
    return growth[on].sum() / growth.sum()


def difference(on, stocks):
    """Average chosen day minus average other day, in standard errors."""
    a, b = stocks[on], stocks[~on]
    return (a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b))


def luck(on, stocks, start, tries=10000):
    """As many random days in every month: how often is their average day as good?"""
    rng, total, chosen = np.random.default_rng(1), np.zeros(tries), 0
    edges = np.r_[np.flatnonzero(start == 0), len(stocks)]
    for a, b in zip(edges[:-1], edges[1:]):
        k = int(on[a:b].sum())
        if 0 < k < b - a:
            pick = rng.random((tries, b - a)).argpartition(k - 1, axis=1)[:, :k]
            total += stocks[a:b][pick].sum(1)
        else:
            total += stocks[a:b][on[a:b]].sum()
        chosen += k
    return total / chosen, stocks[on].mean()


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--from", dest="since", type=int, help="first year")
    p.add_argument("--to", dest="until", type=int, help="last year")
    p.add_argument("--last", type=int, default=1, help="how many last trading days of a month (default 1)")
    p.add_argument("--first", type=int, default=3, help="how many first trading days of a month (default 3)")
    p.add_argument("--cost", type=float, default=0, help="percent for every switch")
    p.add_argument("--windows", action="store_true", help="all other groups of as many trading days in a row")
    p.add_argument("--luck", action="store_true", help="random days of every month")
    args = p.parse_args()
    if not (0 <= args.last <= 7 and 0 <= args.first <= 7 and args.last + args.first > 0):
        p.error("--last and --first must be from 0 to 7, and not both 0")
    if not 0 <= args.cost < 100:
        p.error("--cost must be a percent from 0 to less than 100")
    days, stocks, bills = market()
    years = days // 10000
    since = years[0] if args.since is None else args.since
    until = years[-1] if args.until is None else args.until
    if not years[0] <= since <= until <= years[-1]:
        p.error(f"--from and --to must be years from {years[0]} to {years[-1]}, the first one not after the last one")
    start, end = places(days)
    on = (end < args.last) | (start < args.first)
    parts = ((since, until),) if args.since is not None or args.until is not None else PARTS + ((1988, 2026), (since, until))
    print(f"Chosen: the last {args.last} and the first {args.first} trading days of a month. The other days: treasury bills.\n")
    print(f"{'years':12s}{'of all days':>12s}{'of the profit':>15s}{'chosen day':>12s}{'other day':>11s}{'t':>6s}{'always in':>14s}{'chosen days':>13s}{'switches':>10s}")
    for a, b in parts:
        k = (years >= a) & (years <= b)
        hold, chosen, switches = money(on[k], stocks[k], bills[k], args.cost / 100)
        print(f"{a}-{b:<7d}{100 * on[k].mean():>11.0f}%{100 * share(on[k], stocks[k]):>14.0f}%{100 * stocks[k & on].mean():>+11.3f}%{100 * stocks[k & ~on].mean():>+10.3f}%"
              f"{difference(on[k], stocks[k]):>+6.1f}{'$' + format(hold, ',.0f'):>14s}{'$' + format(chosen, ',.0f'):>13s}{switches:>10,d}")
    if args.windows:
        size = args.last + args.first
        print(f"\nAverage day of {size} trading days in a row. -1 is the last trading day of a month, 1 is the first of the next.")
        print(f"{'days':12s}" + "".join(f"{f'{a}-{b}':>12s}" for a, b in parts))
        for first in range(-10, 11):
            w = np.zeros(len(days), bool)
            for j in range(first, first + size):
                w |= end == -j - 1 if j < 0 else start == j
            name = lambda j: str(j) if j < 0 else str(j + 1)
            print(f"{name(first) + ' to ' + name(first + size - 1):12s}" + "".join(f"{100 * stocks[(years >= a) & (years <= b) & w].mean():>+11.3f}%" for a, b in parts))
    if args.luck:
        print("\nRandom days, as many in every month, 10,000 tries:")
        for a, b in parts:
            k = (years >= a) & (years <= b)
            fake, real = luck(on[k], stocks[k], start[k])
            print(f"{a}-{b}   average chosen day {100 * real:+.3f}%, random days {100 * np.median(fake):+.3f}%, as good or better in {(fake >= real).sum():,} tries")


if __name__ == "__main__":
    main()
