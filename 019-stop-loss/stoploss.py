"""Stop loss on the whole stock market: does it save you or cost you?

    pip install numpy
    python stoploss.py                              # the numbers of the video: three stops, three ways back
    python stoploss.py --stop 15 --wait 63          # your own stop: sell at -15%, come back after 63 trading days
    python stoploss.py --fixed                      # the stop is counted from the purchase price
    python stoploss.py --from 2000 --to 2012        # your own years
    python stoploss.py --cost 0.1                   # every sale and every purchase costs 0.1%
    python stoploss.py --starts 20                  # start in every month since 1926 and hold for 20 years
    python stoploss.py --mix                        # a plain mix of stocks and treasury bills with the same worst fall
    python stoploss.py --sales                      # every sale since 2007 of the first stop, back after a month

The stop: at the close of a day stocks are 5%, 10% or 20% below their highest close since the last purchase. Sell, and hold treasury bills.
Three ways back: after 21 trading days (a month), when stocks are back at the old top, or when they are above their 200-day average.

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
PARTS = ((1926, 2006), (2007, 2026))
STOPS = (5, 10, 20)
BACK = ("month", "top", "average")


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


def average200(stocks):
    """The average of the last 200 closes for every day (of all closes so far in the first 200 days)."""
    total = np.r_[0, np.cumsum(np.cumprod(1 + stocks))]
    n = np.minimum(np.arange(1, len(stocks) + 1), 200)
    return (total[1:] - total[np.arange(1, len(stocks) + 1) - n]) / n


def stop(stocks, average, percent, back, fixed=False):
    """On which days are we in stocks? back: "top", "average" or a number of trading days. Also the days of sales and purchases.
    fixed: the stop is counted from the purchase price and not from the highest close since the purchase.

    A sale or purchase at the close of day i changes what we hold from day i + 1 on."""
    price = np.cumprod(1 + stocks)
    values, line, limit = price.tolist(), average.tolist(), 1 - percent / 100
    inside, held, top, paid, sold = True, np.ones(len(price), bool), 1.0, 1.0, 0
    sales, purchases = [], []
    for i, p in enumerate(values):
        held[i] = inside
        if inside:
            top = max(top, p)
            if p <= (paid if fixed else top) * limit:
                inside, sold = False, i
                sales.append(i)
        elif p >= top if back == "top" else p > line[i] if back == "average" else i - sold >= back:
            inside, top, paid = True, p, p
            purchases.append(i)
    return held, sales, purchases


def path(held, stocks, bills, trades=(), cost=0.0):
    """The value of $1,000 after every day."""
    change = np.where(held, 1 + stocks, 1 + bills)
    change[list(trades)] *= 1 - cost
    return 1000 * np.cumprod(change)


def worst_fall(value):
    """The deepest fall from a highest close to a later close."""
    value = np.r_[1000, value]
    return 1 - (value / np.maximum.accumulate(value)).min()


def mix_with_fall(stocks, bills, fall):
    """The part in stocks, set right every day, whose worst fall is as deep."""
    low, high = 0.0, 1.0
    for _ in range(40):
        part = (low + high) / 2
        if worst_fall(1000 * np.cumprod(1 + part * stocks + (1 - part) * bills)) < fall:
            low = part
        else:
            high = part
    return low, 1000 * np.prod(1 + low * stocks + (1 - low) * bills)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--from", dest="since", type=int, help="first year")
    p.add_argument("--to", dest="until", type=int, help="last year")
    p.add_argument("--stop", type=float, help="your own stop in percent, for example 15")
    p.add_argument("--wait", type=int, help="come back after so many trading days")
    p.add_argument("--fixed", action="store_true", help="count the stop from the purchase price, not from the highest close")
    p.add_argument("--cost", type=float, default=0, help="percent for every sale and every purchase")
    p.add_argument("--starts", type=int, metavar="YEARS", help="start in every month and hold for so many years")
    p.add_argument("--mix", action="store_true", help="a mix of stocks and bills with the same worst fall (100%% stocks if the stop fell deeper)")
    p.add_argument("--sales", action="store_true", help="every sale of the first stop and the first way back in the last part")
    args = p.parse_args()
    if args.stop is not None and not 0 < args.stop < 100:
        p.error("--stop must be a percent between 0 and 100")
    if args.wait is not None and args.wait < 1:
        p.error("--wait must be 1 trading day or more")
    if not 0 <= args.cost < 100:
        p.error("--cost must be a percent from 0 to less than 100")
    if args.starts is not None and not 1 <= args.starts <= 60:
        p.error("--starts must be from 1 to 60 years")
    days, stocks, bills = market()
    years, average = days // 10000, average200(stocks)
    since = years[0] if args.since is None else args.since
    until = years[-1] if args.until is None else args.until
    if not years[0] <= since <= until <= years[-1]:
        p.error(f"--from and --to must be years from {years[0]} to {years[-1]}, the first one not after the last one")
    parts = ((since, until),) if args.since is not None or args.until is not None else PARTS
    stops = STOPS if args.stop is None else (args.stop,)
    backs = [(b, 21 if b == "month" else b) for b in BACK] if args.wait is None else [(f"{args.wait} days", args.wait)]
    price = np.cumprod(1 + stocks)
    for a, b in parts:
        k = (years >= a) & (years <= b)
        s, r, m, q = stocks[k], bills[k], (average / price)[k] * np.cumprod(1 + stocks[k]), days[k]
        hold = 1000 * np.cumprod(1 + s)
        print(f"\n{a} to {b}. Always in stocks: ${hold[-1]:,.0f}, worst fall {100 * worst_fall(hold):.0f}%")
        print(f"{'stop':>6s}  {'back':10s}{'$1,000 became':>15s}{'worst fall':>12s}{'sales':>7s}{'back higher':>13s}{'days in stocks':>16s}" + (f"{'mix, same fall':>28s}" if args.mix else ""))
        for x in stops:
            for name, how in backs:
                held, sales, purchases = stop(s, m, x, how, args.fixed)
                value = path(held, s, r, sales + purchases, args.cost / 100)
                higher = sum(hold[j] > hold[i] for i, j in zip(sales, purchases))
                line = f"{-x:>5g}%  {name:10s}{'$' + format(value[-1], ',.0f'):>15s}{100 * worst_fall(value):>11.0f}%{len(sales):>7d}{f'{higher} of {len(purchases)}':>13s}{100 * held.mean():>15.0f}%"
                if args.mix:
                    part, money = mix_with_fall(s, r, worst_fall(value))
                    line += f"{f'{100 * part:.0f}% stocks':>14s}{'$' + format(money, ',.0f'):>14s}"
                print(line)
                if args.sales and x == stops[0] and how == backs[0][1] and (a, b) == parts[-1]:
                    for n, i in enumerate(sales):
                        j = purchases[n] if n < len(purchases) else None
                        print(f"        sold {q[i]}  " + (f"back {q[j]}  stocks meanwhile {100 * (hold[j] / hold[i] - 1):+.1f}%" if j is not None else "not back yet"))
    if args.starts:
        first = np.r_[np.flatnonzero(np.r_[True, days[1:] // 100 != days[:-1] // 100]), len(days)]
        length = args.starts * 12
        begin = first[:-length] if length < len(first) else first[:0]
        end = first[length:]
        print(f"\nStart in every month since July 1926, {args.starts} years each ({len(begin)} starts that overlap). The stop had more money:")
        for x in stops:
            for name, how in backs:
                wins = 0
                for i, j in zip(begin, end):
                    s, r = stocks[i:j], bills[i:j]
                    held, sales, purchases = stop(s, (average / price)[i:j] * np.cumprod(1 + s), x, how, args.fixed)
                    wins += path(held, s, r, sales + purchases, args.cost / 100)[-1] > 1000 * np.prod(1 + s)
                print(f"{-x:>5g}%  {name:10s}{wins:>6d} of {len(begin)}")


if __name__ == "__main__":
    main()
