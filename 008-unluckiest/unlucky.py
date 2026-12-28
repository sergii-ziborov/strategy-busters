"""One person buys stocks every year, always on the worst day. Does bad luck ruin them?

    pip install numpy
    python unlucky.py                        # 40 years, 1987-2026, and all periods since 1927
    python unlucky.py --from 1960 --to 1999  # your own years
    python unlucky.py --days                 # every purchase of the unlucky one

Data: Kenneth R. French Data Library, built from CRSP: all US stocks, dividends included, every day since July 1926.
Prices of other things: consumer price index of the US Bureau of Labor Statistics, from FRED. The script downloads both into data/.
$1,000 every year. No taxes, no trading costs. This is research, not investment advice.
"""
import argparse
import io
import re
import urllib.request
import zipfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
SITE = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"
CPI = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCNS"
AGENT = {"User-Agent": "Mozilla/5.0 (research script)"}
FALL = 0.25  # a crash is a fall of 25% or more from the highest close so far
LAST_DAY = 20261030  # the last day in the video; make it larger when the library has newer data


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
    """Days (20261030), growth of $1 in all stocks and growth of $1 in treasury bills."""
    days, v = french("F-F_Research_Data_Factors_daily", 8)
    months, w = french("F-F_Research_Data_Factors", 6)
    stocks, index, bills = v[:, 0] + v[:, 3], w[:, 0] + w[:, 3], w[:, 3]
    where = {m: i for i, m in enumerate(months)}
    m = np.array([where[d[:6]] for d in days])
    spread = lambda monthly: ((1 + monthly) ** (1 / np.bincount(m)))[m]
    # the daily file is rounded to 0.01%, so every month is made to end as in the monthly file
    stocks = (1 + stocks) * spread((1 + index) / np.exp(np.bincount(m, np.log1p(stocks))) - 1)
    days = np.array([int(d) for d in days])
    keep = days <= LAST_DAY
    return days[keep], np.cumprod(stocks)[keep], np.cumprod(spread(bills))[keep]


def prices():
    """{202610: consumer prices of that month}. A missing month takes the month before it."""
    path = HERE / "data" / "CPIAUCNS.csv"
    if not path.exists():
        print("downloading consumer prices", flush=True)
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(urllib.request.urlopen(CPI, timeout=60).read())
    out, last = {}, None
    for year, month, value in re.findall(r"^(\d{4})-(\d\d)-\d\d,([\d.]*)\s*$", path.read_text(), re.M):
        last = float(value) if value else last
        out[int(year + month)] = last
    return out


def real_cost(level, days, bought, end):
    """The money put in, every $1,000 in prices of the last month."""
    return sum(1000 * level[days[end] // 100] / level[days[t] // 100] for t in bought)


def tops(days, stocks, first, last, fall=FALL):
    """The last highest close before every fall of 25% or more, first..last are places in the list of days."""
    top, out = 0, []
    for t in range(last + 1):
        if stocks[t] >= stocks[top]:
            top = t
        elif stocks[t] / stocks[top] - 1 <= -fall and top not in out:
            out.append(top)
    return [t for t in out if first <= t]


def saver(days, stocks, bills, a, b, fall=FALL):
    """Money at the last close of year b, $1,000 in every year a..b."""
    year = days // 10000
    end = np.flatnonzero(year == b)[-1]
    out = dict(perfect=0.0, ordinary=0.0, unlucky=0.0, careful=0.0)
    bought, starts = [], []
    for y in range(a, b + 1):
        i = np.flatnonzero(year == y)
        starts.append(i[0])
        high = i[stocks[i].argmax()]
        bought.append(high)
        for who, t in (("perfect", i[stocks[i].argmin()]), ("ordinary", i[0]), ("unlucky", high)):
            out[who] += 1000 * stocks[end] / stocks[t]
        out["careful"] += 1000 * bills[end] / bills[i[0]]
    # the unluckiest: saves in bills, buys only on the last top before a crash
    crash = tops(days, stocks, starts[0], end, fall)
    cash, shares, k = 0.0, 0.0, 0
    for t in crash + [end]:
        while k < len(starts) and starts[k] <= t:
            cash += 1000 / bills[starts[k]]  # counted in units of bills
            k += 1
        if t != end:
            shares += cash * bills[t] / stocks[t]
            cash = 0.0
    out["unluckiest"] = shares * stocks[end] + cash * bills[end]
    return out, bought, crash


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--from", dest="first", type=int, default=1987)
    p.add_argument("--to", dest="last", type=int, default=2026)
    p.add_argument("--fall", type=float, default=25, help="what a crash is, percent")
    p.add_argument("--days", action="store_true")
    args = p.parse_args()
    days, stocks, bills = market()
    n = args.last - args.first + 1
    if not 1927 <= args.first <= args.last <= days[-1] // 10000:
        p.error(f"years from 1927 to {days[-1] // 10000}, please")
    money, bought, crash = saver(days, stocks, bills, args.first, args.last, args.fall / 100)
    print(f"$1,000 every year, {args.first}-{args.last}, {n} times: ${1000 * n:,} put in\n")
    for who, v in sorted(money.items(), key=lambda x: -x[1]):
        print(f"{who:12s} ${v:>10,.0f}")
    level = prices()
    year = days // 10000
    end = np.flatnonzero(year == args.last)[-1]
    first_days = [np.flatnonzero(year == y)[0] for y in range(args.first, args.last + 1)]
    print(f"\nThe money put in, in prices of {days[end] // 100}: ${real_cost(level, days, bought, end):,.0f}, if every $1,000 came in January ${real_cost(level, days, first_days, end):,.0f}")
    print("Tops before a crash:", ", ".join(str(days[t]) for t in crash))
    if args.days:
        print("The unlucky one bought on:", ", ".join(str(days[t]) for t in bought))
    if (args.first, args.last) == (1987, 2026):
        print("\nThe unlucky one, all periods since 1927   unlucky/ordinary: median, worst   beats bills   less than put in   the same after inflation")
        for n in (10, 20, 30, 40):
            z = [(a, *saver(days, stocks, bills, a, a + n - 1)) for a in range(1927, 2028 - n)]
            w = [(a, m) for a, m, _, _ in z]
            q = [m["unlucky"] / m["ordinary"] for _, m in w]
            real = [real_cost(level, days, b, np.flatnonzero(year == a + n - 1)[-1]) for a, _, b, _ in z]
            print(f"{n} years, {len(w)} periods {np.median(q):18.2f} {min(q):8.2f} {sum(m['unlucky'] > m['careful'] for _, m in w):14d} {sum(m['unlucky'] < 1000 * n for _, m in w):14d} {sum(m['unlucky'] < r for (_, m), r in zip(w, real)):18d}")


if __name__ == "__main__":
    main()
