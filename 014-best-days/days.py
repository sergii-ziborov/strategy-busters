"""You missed the 10 best days of the stock market. And if you missed the 10 worst?

    pip install numpy
    python days.py                                   # 30 years and all periods of 20 years
    python days.py --from 2007-01-03 --to 2026-10-30
    python days.py --count 20                        # the 20 best and the 20 worst days
    python days.py --list                            # the days themselves
    python days.py --cost 0.2                        # every trade of the 200-day rule costs 0.2%

Data: Kenneth R. French Data Library, built from CRSP: all US stocks, dividends included, every day since July 1926.
The script downloads it into data/. No taxes. This is research, not investment advice.
"""
import argparse
import datetime
import io
import re
import urllib.request
import zipfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
SITE = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"
AGENT = {"User-Agent": "Mozilla/5.0 (research script)"}
LAST_DAY = 20261030  # the last day in the video; for newer data make it larger and delete the folder data/
FIRST_DAY = 19961031  # the day of purchase in the video
AVERAGE = 200


def french(name, digits):
    """The first table of a file: dates as text and numbers (0.01 is 1%)."""
    path = HERE / "data" / (name + ".csv")
    if not path.exists():
        print("downloading", name, flush=True)
        path.parent.mkdir(exist_ok=True)
        answer = urllib.request.urlopen(urllib.request.Request(SITE + name + "_CSV.zip", headers=AGENT), timeout=60).read()
        archive = zipfile.ZipFile(io.BytesIO(answer))
        path.write_bytes(archive.read(archive.namelist()[0]))
    rows = re.findall(r"^\s*(\d{%d})\s*,(.*)$" % digits, path.read_text(encoding="latin1"), re.M)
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


def under_average(stocks):
    """True where the close is under the average of the last 200 closes."""
    level = np.cumprod(1 + stocks)
    total = np.concatenate([[0], np.cumsum(level)])
    out = np.zeros(len(level), bool)
    out[AVERAGE - 1:] = level[AVERAGE - 1:] < (total[AVERAGE:] - total[:-AVERAGE]) / AVERAGE
    return out


def careful(stocks, bills, under, cost=0.0):
    """The change of the one who is in bills after a close under the average. Signal at a close, trade at the next close."""
    out = np.concatenate([[False, False], under[:-2]])
    change = np.where(out, bills, stocks)
    trade = np.concatenate([[False], out[1:] != out[:-1]])
    return (1 + change) * np.where(trade, 1 - cost, 1) - 1, out


def extremes(stocks, a, b, n):
    """Places of the n best and the n worst days among a..b (b is not included)."""
    order = a + np.argsort(stocks[a:b], kind="stable")
    return order[-n:][::-1], order[:n]


def four(stocks, a, b, n):
    """$1 always in, without the best days, without the worst, without both."""
    best, worst = extremes(stocks, a, b, n)
    all_, up, down = np.prod(1 + stocks[a:b]), np.prod(1 + stocks[best]), np.prod(1 + stocks[worst])
    return all_, all_ / up, all_ / down, all_ / up / down


def deepest(change):
    level = np.concatenate([[1], np.cumprod(1 + change)])
    return (level / np.maximum.accumulate(level) - 1).min()


def periods(days, years, monthly=False):
    """(first day, end) of all periods that start with a year or a month since 1927."""
    unit = days // 100 if monthly else days // 10000
    for a in np.flatnonzero(np.diff(unit)) + 1:
        stop = days[a] // 100 * 100 + years * 10000  # the same month, so many years later
        if days[a] > 19270000 and (stop <= days[-1] // 100 * 100 + 100 or not monthly and stop // 100 == (days[-1] // 10000 + 1) * 100 + 1):
            yield int(a), int(np.searchsorted(days, stop))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--from", dest="first", help="day of purchase, at its close")
    p.add_argument("--to", dest="last", help="last day")
    p.add_argument("--count", type=int, default=10, help="how many best and worst days")
    p.add_argument("--cost", type=float, default=0, help="percent for every trade of the 200-day rule")
    p.add_argument("--list", action="store_true")
    args = p.parse_args()
    if not 0 <= args.cost < 100:
        p.error("--cost must be a percent, 0 or more")
    days, stocks, bills = market()

    def place(text, default):
        try:
            n = int(datetime.date.fromisoformat(text).strftime("%Y%m%d")) if text else default
        except ValueError:
            p.error(f"{text} is not a day like 1996-10-31")
        return int(np.searchsorted(days, n, "right")) - 1

    a, b = place(args.first, FIRST_DAY) + 1, place(args.last, LAST_DAY) + 1
    if a < 1 or b <= a:
        p.error(f"--from must be before --to, and both between {days[0]} and {days[-1]}")
    if b - a < 2:
        p.error("there must be at least two trading days between --from and --to")
    if not 1 <= args.count <= (b - a) // 2:
        p.error(f"--count must be between 1 and {(b - a) // 2} for these days")
    n = args.count
    under = under_average(stocks)
    change, out = careful(stocks, bills, under, args.cost / 100)
    best, worst = extremes(stocks, a, b, n)
    print(f"$1,000 from the close of {days[a - 1]} to the close of {days[b - 1]}")
    for name, v in zip(("always in", f"without the {n} best days", f"without the {n} worst days", "without both"), four(stocks, a, b, n)):
        print(f"{name:32s}${1000 * v:>12,.0f}")
    print(f"{'the 200-day rule':32s}${1000 * np.prod(1 + change[a:b]):>12,.0f}   missed {out[best].sum()} of the {n} best and {out[worst].sum()} of the {n} worst days, "
          f"{int((out[a:b] != out[a - 1:b - 1]).sum())} trades, deepest fall {100 * deepest(change[a:b]):.1f}% (always in: {100 * deepest(stocks[a:b]):.1f}%)")
    near = sum(abs(worst - i).min() <= 10 for i in best)
    print(f"Best days within 10 trading days of one of the worst: {near} of {n}")
    print(f"Best days after a close under the average of 200 days: {under[best - 1].sum()} of {n}; of all days {100 * under[a - 1:b - 1].mean():.0f}%")
    if a <= AVERAGE:
        print(f"The average of 200 days exists only since {days[AVERAGE - 1]}. Before that the rule stays in stocks.")
    if args.list:
        for name, x in (("best", best), ("worst", worst)):
            print(f"\nThe {n} {name} days")
            for i in x:
                print(f"{days[i]}  {100 * stocks[i]:+6.1f}%  {'under' if under[i - 1] else 'over'} the average the day before")
    if args.first or args.last:
        return
    print(f"\nAll periods since 1927{'':14s}without both not behind   the 200-day rule ahead   typical part of the money of 'always in': no best, no worst, neither, rule")
    for years in (10, 20, 30):
        for monthly in (False, True):
            spans = list(periods(days, years, monthly))
            x = np.array([four(stocks, i, j, n) for i, j in spans])
            r = np.array([np.prod(1 + change[i:j]) for i, j in spans])
            part = np.median(np.column_stack([x[:, 1:], r]) / x[:, :1], 0)
            print(f"{years} years, every {'month' if monthly else 'January':8s}{(x[:, 3] >= x[:, 0]).sum():>18d} of {len(x):<4d}{(r > x[:, 0]).sum():>20d} of {len(x):<4d}{'':18s}" + "  ".join(f"{100 * q:.0f}%" for q in part))


if __name__ == "__main__":
    main()
