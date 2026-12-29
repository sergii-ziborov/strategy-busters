"""You bought US stocks on the worst day, right before a crash. How long until your money is back?

    pip install numpy
    python crashes.py                      # every crash since 1926
    python crashes.py --monthly 50         # another sum every month
    python crashes.py --fall 20            # a crash is a fall of 20% or more
    python crashes.py --from 2007-10-09    # your own worst day

Data: Kenneth R. French Data Library, built from CRSP: all US stocks, dividends included, every day since July 1926.
Prices of other things: consumer price index of the US Bureau of Labor Statistics, from FRED. The script downloads both into data/.
$1,000 on the worst day. No taxes, no trading costs. This is research, not investment advice.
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
CPI = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCNS"
AGENT = {"User-Agent": "Mozilla/5.0 (research script)"}
LAST_DAY = 20261030  # the last day in the video; make it larger when the library has newer data


def fetch(url, name):
    path = HERE / "data" / name
    if not path.exists():
        print("downloading", name, flush=True)
        path.parent.mkdir(exist_ok=True)
        answer = urllib.request.urlopen(urllib.request.Request(url, headers={} if "fred." in url else AGENT), timeout=60).read()
        if url.endswith(".zip"):
            archive = zipfile.ZipFile(io.BytesIO(answer))
            answer = archive.read(archive.namelist()[0])
        path.write_bytes(answer)
    return path.read_text(encoding="utf-8-sig", errors="replace")


def french(name, digits):
    """The first table of a file: dates as text and numbers (0.01 is 1%)."""
    rows = re.findall(r"^\s*(\d{%d})\s*,(.*)$" % digits, fetch(SITE + name + "_CSV.zip", name + ".csv"), re.M)
    return [r[0] for r in rows], np.array([[float(x) for x in r[1].split(",")] for r in rows]) / 100


def market():
    """Days (20261030), growth of $1 in all stocks, consumer prices on every day."""
    days, v = french("F-F_Research_Data_Factors_daily", 8)
    months, w = french("F-F_Research_Data_Factors", 6)
    stocks, index = 1 + v[:, 0] + v[:, 3], 1 + w[:, 0] + w[:, 3]
    where = {m: i for i, m in enumerate(months)}
    m = np.array([where[d[:6]] for d in days])
    # the daily file is rounded to 0.01%, so every month is made to end as in the monthly file
    stocks = stocks * ((index / np.exp(np.bincount(m, np.log(stocks)))) ** (1 / np.bincount(m)))[m]
    level, last = {}, None
    for year, month, value in re.findall(r"^(\d{4})-(\d\d)-\d\d,([\d.]*)\s*$", fetch(CPI, "CPIAUCNS.csv"), re.M):
        last = level[year + month] = float(value) if value else last  # a missing month takes the month before it
    prices = np.array([level.get(d[:6], last) for d in days])
    days = np.array([int(d) for d in days])
    keep = days <= LAST_DAY
    return days[keep], np.cumprod(stocks)[keep], prices[keep]


def crashes(stocks, fall):
    """(top, lowest day, first day back or None): every fall of this size from the highest close so far."""
    out, top = [], 0
    for t in range(1, len(stocks) + 1):
        if t == len(stocks) or stocks[t] >= stocks[top]:
            low = top + int(stocks[top:t].argmin())
            if stocks[low] / stocks[top] - 1 <= -fall:
                out.append((top, low, t if t < len(stocks) else None))
            top = t
    return out


def back(days, stocks, prices, top, low, monthly, real):
    """(first day after the lowest one with all the money back, the first day since when it is so for good), or None."""
    new_month = np.flatnonzero(np.diff(days // 100)) + 1
    put = np.zeros(len(days))
    put[top] = 1000
    put[new_month[new_month > top]] = monthly
    shares = np.cumsum(put / stocks)
    paid = np.cumsum(put / prices) * prices if real else np.cumsum(put)
    good = shares * stocks >= paid * (1 - 1e-12)
    first = np.flatnonzero(good[low:])
    bad = np.flatnonzero(~good[top:])
    last = top + int(bad[-1]) + 1 if len(bad) else top  # the day after the last one below
    return low + int(first[0]) if len(first) else None, last if last < len(days) else None


def years(days, a, b):
    if b is None:
        return None
    date = lambda d: datetime.date(d // 10000, d // 100 % 100, d % 100)
    return (date(int(days[b])) - date(int(days[a]))).days / 365.25


def whole_market(name):
    """Monthly change of all stocks, put together from five industries: {month: change}."""
    text = fetch(SITE + name + "_CSV.zip", name + ".csv")
    parts = []
    for title in ("Average Value Weighted Returns -- Monthly", "Number of Firms in Portfolios", "Average Firm Size"):
        block = re.split(r"\r?\n\s*\r?\n", text[text.index(title):], maxsplit=1)[0]
        parts.append({m: np.array([float(x) for x in v.split(",")]) for m, v in re.findall(r"^\s*(\d{6})\s*,(.*)$", block, re.M)})
    change, firms, size = parts
    return {m: float((change[m] * firms[m] * size[m]).sum() / (firms[m] * size[m]).sum()) / 100 for m in change}


def spend_dividends(days, stocks):
    """The same stocks when every dividend is spent. Inside a month the dividends leave evenly."""
    full, bare = whole_market("5_Industry_Portfolios"), whole_market("5_Industry_Portfolios_Wout_Div")
    month = days // 100
    size = {m: int((month == m).sum()) for m in np.unique(month)}
    return stocks * np.cumprod([((1 + bare[str(m)]) / (1 + full[str(m)])) ** (1 / size[m]) for m in month])


def show(days, x):
    return "not yet" if x is None else f"{x:.1f}"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--monthly", type=float, default=100, help="dollars every month after the worst day")
    p.add_argument("--fall", type=float, default=25, help="percent")
    p.add_argument("--from", dest="first", help="your own day of purchase")
    p.add_argument("--spend", action="store_true", help="spend the dividends")
    args = p.parse_args()
    if not 5 <= args.fall <= 99:
        p.error("--fall must be between 5 and 99")
    if not 0 <= args.monthly <= 1e9:
        p.error("--monthly must be a sum of money, 0 or more")
    days, stocks, prices = market()
    if args.spend:
        stocks = spend_dividends(days, stocks)
    if args.first:
        try:
            n = int(datetime.date.fromisoformat(args.first).strftime("%Y%m%d"))
        except ValueError:
            p.error(f"{args.first} is not a day like 1929-09-03")
        top = int(np.searchsorted(days, n, "right")) - 1
        if not 0 <= top < len(days) - 1:
            p.error(f"--from must be between {days[0]} and {days[-2]}")
        if days[top] != n:
            print(f"{args.first} was not a trading day, so this is the close of {days[top]}.")
        deep = np.flatnonzero(stocks[top:] / stocks[top] - 1 <= -args.fall / 100)
        start = top + int(deep[0]) if len(deep) else top
        ahead = np.flatnonzero(stocks[start:] >= stocks[top]) if len(deep) else []
        end = start + int(ahead[0]) if len(ahead) else len(days)
        found = [(top, start + int(stocks[start:end].argmin()), None)]
        if not len(deep):
            print(f"Stocks never closed {args.fall:g}% below this price. The lowest day is the lowest close until today.")
    else:
        found = crashes(stocks, args.fall / 100)
        if not found:
            print(f"Stocks never fell by {args.fall:g}% from their highest close.")
            return
    print(f"$1,000 at the close of the worst day, and ${args.monthly:g} at the first close of every month after it. All US stocks, dividends {'spent' if args.spend else 'put back'}.")
    print("Years until all the money put in is back for the first time after the lowest day / for good\n")
    print(f"{'bought':>10s}{'lowest':>10s}{'fall':>8s}{'only once':>20s}{'keep buying':>20s}   after inflation:{'only once':>18s}{'keep buying':>20s}")
    for top, low, _ in found:
        cell = []
        for monthly, real in ((0, False), (args.monthly, False), (0, True), (args.monthly, True)):
            a, b = back(days, stocks, prices, top, low, monthly, real)
            cell.append(f"{show(days, years(days, top, a))} / {show(days, years(days, top, b))}")
        print(f"{days[top]:>10d}{days[low]:>10d}{100 * (stocks[low] / stocks[top] - 1):>7.1f}%{cell[0]:>20s}{cell[1]:>20s}{cell[2]:>37s}{cell[3]:>20s}")


if __name__ == "__main__":
    main()
