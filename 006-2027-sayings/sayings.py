"""Six old Wall Street sayings against one hundred years of data. What do they say about 2027?

    pip install numpy
    python sayings.py                    # all six sayings, a few seconds after the first download
    python sayings.py --from 1950        # only since 1950
    python sayings.py --years            # every third year of a US presidential term

Data: Kenneth R. French Data Library, built from CRSP: all US stocks, dividends included, every day since July 1926.
The script downloads it into data/. No trading costs: a saying is a statement about the market, not a trade.
This is research, not investment advice.
"""
import argparse
import datetime as dt
import io
import re
import urllib.request
import zipfile
from pathlib import Path

import numpy as np

FILE = Path(__file__).parent / "data" / "F-F_Research_Data_Factors_daily.csv"
SITE = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_daily_CSV.zip"
# The first full year after the first printed source we found, see README. For September we found no early source: 1968 is our choice.
PRINTED = {"Third year": 1968, "September": 1968, "Santa rally": 1973, "January": 1973, "Friday 13th": 1908, "Full moon": 1979}
BAR = 2.64  # six sayings are tried at once, so 5% is divided by six


def market():
    """Dates and daily returns of all US stocks (0.01 is 1%)."""
    if not FILE.exists():
        print("downloading", flush=True)
        FILE.parent.mkdir(exist_ok=True)
        request = urllib.request.Request(SITE, headers={"User-Agent": "Mozilla/5.0 (research script)"})
        archive = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(request, timeout=60).read()))
        FILE.write_bytes(archive.read(archive.namelist()[0]))
    rows = [line.split(",") for line in FILE.read_text(encoding="latin1").splitlines() if re.match(r"\d{8},", line)]
    dates = [dt.date(int(r[0][:4]), int(r[0][4:6]), int(r[0][6:])) for r in rows]
    return dates, np.array([float(r[1]) + float(r[4]) for r in rows]) / 100  # above the bills + bills


def moon_age(day):
    """0 is a new moon, 0.5 a full moon. Mean length of a month from a mean new moon; wrong by up to 14 hours."""
    close = dt.datetime(day.year, day.month, day.day, 21)  # New York, in world time
    return ((close - dt.datetime(2000, 1, 6, 14, 20)).total_seconds() / 86400 / 29.530588853) % 1


def groups(dates, returns):
    """For each saying: {year: [numbers of the special group]}, the same for the group it is compared with, and the promised sign."""
    year = np.array([d.year for d in dates])
    month = np.array([d.month for d in dates])
    grow = lambda mask: float(np.prod(1 + returns[mask]) - 1)
    full = [y for y in range(year[0] + 1, year[-1] + 1) if (year == y).any() and dates[np.flatnonzero(year == y)[-1]] >= dt.date(y, 12, 28)]  # full calendar years only
    out = {}

    def add(name, sign):
        out[name] = ({}, {}, sign)
        return lambda special, y, value: out[name][0 if special else 1].setdefault(int(y), []).append(float(value))

    put = add("Third year", +1)
    for y in full:
        put(y % 4 == 3, y, grow(year == y))
    put = add("September", -1)
    for y in full:
        for m in range(1, 13):
            put(m == 9, y, grow((year == y) & (month == m)))
    put = add("Santa rally", +1)
    first = {int(y): int(np.flatnonzero(year == y)[0]) for y in range(year[0] + 1, year[-1] + 1)}
    for y in full:  # the year that ends; its rally needs the first days of the next one
        if y + 1 in first:
            i = first[y + 1]
            put(True, y, np.prod(1 + returns[i - 5:i + 2]) - 1)
    starts = {i - 5 for i in first.values()}
    for i in range(len(returns) - 6):
        if i not in starts and year[i] in full:
            put(False, year[i], np.prod(1 + returns[i:i + 7]) - 1)
    put = add("January", +1)
    for y in full:
        put(grow((year == y) & (month == 1)) > 0, y, grow((year == y) & (month > 1)))
    put = add("Friday 13th", -1)
    for d, r in zip(dates, returns):
        if d.weekday() == 4 and d.year in full:
            put(d.day == 13, d.year, r)
    put = add("Full moon", -1)
    for d, r in zip(dates, returns):
        if d.year not in full:
            continue
        age = moon_age(d) * 29.530588853
        if abs(age - 29.530588853 / 2) <= 3.75:
            put(True, d.year, r)
        elif min(age, 29.530588853 - age) <= 3.75:
            put(False, d.year, r)
    return out


def compare(group, first, last):
    """Mean, how many are above zero and how many there are, for both groups, and the t value of the difference."""
    a, b = (np.array([v for y, x in g.items() if first <= y <= last for v in x]) for g in group[:2])
    if min(len(a), len(b)) < 2:
        return None
    t = (a.mean() - b.mean()) / np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
    return dict(mean=a.mean(), up=int((a > 0).sum()), n=len(a), other=b.mean(), other_up=int((b > 0).sum()), other_n=len(b), t=float(t))


def stamp(name, group):
    """The conditions were written down before the final count."""
    sign = group[2]
    everything, printed, recent = (compare(group, y, 9999) for y in (0, PRINTED[name], 2007))
    side = lambda c: sign * (c["mean"] - c["other"]) > 0
    if not side(everything) or abs(everything["t"]) < 1:
        return "BUSTED"
    return "SURVIVED" if abs(everything["t"]) >= BAR and side(printed) and side(recent) else "NOT PROVEN"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--from", dest="first", type=int, default=0)
    p.add_argument("--to", dest="last", type=int, default=9999)
    p.add_argument("--years", action="store_true", help="show every third year")
    args = p.parse_args()
    dates, returns = market()
    data = groups(dates, returns)
    print(f"All US stocks, {dates[0]} to {dates[-1]}, {len(dates):,} days. We count full years only\n")
    if args.years:
        for y, v in data["Third year"][0].items():
            if args.first <= y <= args.last:
                print(y, f"{100 * v[0]:+6.1f}%")
        return
    for name, group in data.items():
        print(f"{name:12s} {stamp(name, group)}" + (" (on all years)" if args.first or args.last < 9999 else ""))
        for label, a, b in (("your years", args.first, args.last),) if args.first or args.last < 9999 else (("everything", 0, 9999), (f"since {PRINTED[name]}, in print", PRINTED[name], 9999), ("since 2007", 2007, 9999)):
            c = compare(group, a, b)
            if c:
                print(f"   {label:22s} {100 * c['mean']:+7.2f}%, up {c['up']} of {c['n']}   | others {100 * c['other']:+7.2f}%, up {c['other_up']} of {c['other_n']}   | t {c['t']:+.1f}")
            else:
                print(f"   {label:22s} too few years")


if __name__ == "__main__":
    main()
