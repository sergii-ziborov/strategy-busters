"""What if a fund with three times the daily move of the stock market had existed since 1929?

    pip install numpy
    python triple.py                          # the numbers of the video
    python triple.py --from 1929-09-03        # your own first day, bought at the close
    python triple.py --from 1995-01-03 --to 2004-12-31
    python triple.py --times 2                # a fund with two times the move
    python triple.py --spread 0 --fee 0       # a fund that costs almost nothing
    python triple.py --fund                   # the model next to a real fund since 2009

Data: Kenneth R. French Data Library, built from CRSP: all US stocks, dividends included, every day since July 1926.
Old rates for loans to buy stocks: NBER, from FRED. The script downloads both into data/.
No taxes, no trading costs. This is research, not investment advice.
"""
import argparse
import csv
import datetime
import io
import re
import urllib.request
import zipfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
SITE = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"
CALL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=M13001USM156NNBR"
FUND = "https://accounts.profunds.com/etfdata/ByFund/UPRO-historical_nav.csv"
AGENT = {"User-Agent": "Mozilla/5.0 (research script)"}
LAST_DAY = 20261030  # the last day in the video; make it larger when the library has newer data
FEE = 0.009  # the fund's own fee, a year
SPREAD = 0.008  # what the fund pays for borrowed money above treasury bills, a year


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
    """Days (20261030), the change of all stocks and of treasury bills on every day."""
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
    return days[keep], stocks[keep] - 1, spread(bills)[keep] - 1


def old_rate(days, bills, spread=SPREAD):
    """Cost of borrowed money a day: the New York rate for loans on stocks until November 1970, then bills + spread."""
    call = {int(y + m): float(v) / 100 for y, m, v in re.findall(r"^(\d{4})-(\d\d)-\d\d,([\d.]+)\s*$", fetch(CALL, "M13001USM156NNBR.csv"), re.M)}
    return np.array([call[d // 100] / 252 if d // 100 in call else b + spread / 252 for d, b in zip(days, bills)])


def fund(stocks, cost, times=3, fee=FEE):
    """The fund's change on every day: set back to `times` x every evening. It cannot lose more than everything."""
    return np.maximum(times * stocks - (times - 1) * cost - fee / 252, -1)


def growth(change, buy, end):
    """$1 put in at the close of day `buy`, counted at every close up to `end`."""
    return np.concatenate([[1.0], np.cumprod(1 + change[buy + 1:end + 1])])


def periods(days, stocks, triple, n, monthly=False):
    """(first day, ordinary, triple) for all periods of n years, bought at the last close before the first day."""
    unit = days // 100 if monthly else days // 10000
    a, b = np.cumsum(np.log1p(stocks)), np.cumsum(np.log1p(np.maximum(triple, -1 + 1e-12)))
    out = []
    for i in np.flatnonzero(np.diff(unit)) + 1:  # the first trading day of every year or month
        stop = days[i] // 100 * 100 + n * 10000  # the same month n years later
        # the year 2026 is not finished, so a period of whole years may end on the last day we have
        if days[i] > 19270000 and (stop <= days[-1] // 100 * 100 + 100 or not monthly and stop // 100 == (days[-1] // 10000 + 1) * 100 + 1):
            j = np.searchsorted(days, stop) - 1
            out.append((days[i], np.exp(a[j] - a[i - 1]), np.exp(b[j] - b[i - 1])))
    return out


def story(days, stocks, triple, buy, end):
    """One purchase: final money, the lowest day, the first day with the money back after it, and the day since when it is there for good."""
    one, three = growth(stocks, buy, end), growth(triple, buy, end)
    low = three.argmin()
    under = np.flatnonzero(three < 1)
    back = under[-1] + 1 if len(under) else 0
    again = np.flatnonzero(three[low:] >= 1)
    return dict(buy=days[buy], first=days[buy + low + again[0]] if len(again) else None, one=one[-1], three=three[-1], low=three[low], low_day=days[buy + low], low_one=one.min(),
                back=days[buy + back] if buy + back <= end else None)


def turning_points(days, stocks):
    """The highest closes of 1929, 2000 and 2007, the lowest of 2009, and ten years before the end."""
    level, year = np.cumprod(1 + stocks), days // 10000
    pick = lambda y, f: (lambda i: i[f(level[i])])(np.flatnonzero(year == y))
    return [("the top of 1929", pick(1929, np.argmax)), ("the top of 2000", pick(2000, np.argmax)), ("the top of 2007", pick(2007, np.argmax)),
            ("the bottom of 2009", pick(2009, np.argmin)), ("ten years ago", np.searchsorted(days, LAST_DAY - 100000 + 1) - 1)]


def money(v):
    return f"${1000 * v:,.0f}" if v >= .1 else f"${1000 * v:,.2f}"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--from", dest="first")
    p.add_argument("--to", dest="last")
    p.add_argument("--times", type=float, default=3)
    p.add_argument("--fee", type=float, default=100 * FEE, help="percent a year")
    p.add_argument("--spread", type=float, default=100 * SPREAD, help="percent a year above treasury bills")
    p.add_argument("--fund", action="store_true")
    args = p.parse_args()
    days, stocks, bills = market()
    end = len(days) - 1
    def number(s):
        try:
            return int(datetime.date.fromisoformat(s).strftime("%Y%m%d"))
        except ValueError:
            p.error(f"{s} is not a day like 1929-09-03")

    if args.last and not args.first:
        p.error("--to needs --from")
    if args.fund and (args.times != 3 or args.first):
        p.error("--fund works only with 3x and without your own days")
    make = lambda cost: fund(stocks, cost, args.times, args.fee / 100)
    main_cost = bills + args.spread / 100 / 252
    triple = make(main_cost)
    if args.last:
        end = int(np.searchsorted(days, number(args.last), "right")) - 1
    if args.first:
        buy = int(np.searchsorted(days, number(args.first), "right")) - 1
        if not 0 <= buy < end:
            p.error(f"--from must be before --to, and both between {days[0]} and {days[-1]}, please")
        s = story(days, stocks, triple, buy, end)
        print(f"$1,000 at the close of {s['buy']}, counted at the close of {days[end]}")
        print(f"ordinary market   {money(s['one'])}\n{args.times:g}x every day      {money(s['three'])}\nlowest day of it  {money(s['low'])} on {s['low_day']}")
        print("the money is back for the first time after that on", s["first"] or "- not yet", "and for good since", s["back"] or "- not yet")
        return
    if args.fund:
        nav = {int(r["Date"][6:] + r["Date"][:2] + r["Date"][3:5]): float(r["NAV"]) for r in csv.DictReader(io.StringIO(fetch(FUND, "UPRO-historical_nav.csv")))}
        i = [k for k, d in enumerate(days) if d in nav]
        real = np.array([nav[days[b]] / nav[days[a]] - 1 for a, b in zip(i, i[1:])])
        model = np.array([np.prod(1 + triple[a + 1:b + 1]) - 1 for a, b in zip(i, i[1:])])
        print(f"{days[i[0]]}-{days[i[-1]]}: real fund x{np.prod(1 + real):.1f} without its own dividends, model x{np.prod(1 + model):.1f}, days move together {np.corrcoef(real, model)[0, 1]:.4f}")
        print("The real fund follows the 500 largest companies, the model follows all US stocks.")
        return
    print(f"$1,000 bought at one close and held until {days[end]}\n{'':20s}{'day':>10s}{'ordinary':>14s}{f'{args.times:g}x':>14s}{'lowest':>12s}{'on':>10s}   $1,000 back   for good")
    for name, buy in turning_points(days, stocks):
        s = story(days, stocks, triple, buy, end)
        print(f"{name:20s}{s['buy']:>10d}{money(s['one']):>14s}{money(s['three']):>14s}{money(s['low']):>12s}{s['low_day']:>10d}   {s['first']}      {s['back']}")
    print(f"\nAll periods since 1927, {args.times:g}x    has more money   less than put in   less than half   typical ordinary   typical {args.times:g}x")
    for label, change, monthly in (("every January", triple, False), ("every month", triple, True), ("January, old loan rates", make(old_rate(days, bills, args.spread / 100)), False)):
        for n in (10, 20, 30):
            w = np.array(periods(days, stocks, change, n, monthly))
            a, b = w[:, 1], w[:, 2]
            print(f"{label:24s}{n} years {(b > a).sum():5d} of {len(w):4d} {(b < 1).sum():14d} {(b < .5).sum():16d} {money(np.median(a)):>18s} {money(np.median(b)):>12s}")


if __name__ == "__main__":
    main()
