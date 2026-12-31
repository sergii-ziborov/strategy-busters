"""Five people buy US stocks at the very top, right before a crash. Whose money is back first?

    pip install numpy
    python five.py                       # all ten crashes since 1929
    python five.py --sell 35             # the scared one sells after a fall of 35%
    python five.py --return 1            # and comes back one year after selling (0 = never)
    python five.py --falls               # how often a fall of 10% became a crash
    python five.py --later 20            # the money 20 years after each top
    python five.py --from 2007-10-09     # your own worst day
    python five.py --monthly 10          # $10 a month in place of $100
    python five.py --prices              # the one who waits, counted in what the money can buy

waits      buys once, dividends put back in
panics     sells on the day the fall reaches 25%, holds treasury bills, comes back when stocks are at the old top again
borrows    holds a fund with 3x the daily move (a calculation, see test 011)
spends     buys once and spends every dividend
keeps on   buys for $100 more at the first close of every month

Data: Kenneth R. French Data Library, built from CRSP: all US stocks, dividends included, every day since July 1926.
Consumer prices: US Bureau of Labor Statistics, from FRED. The script downloads all of it into data/.
No taxes, no trading costs. This is research, not investment advice.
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
CRASH = 0.25  # a crash is a fall of 25% or more from the highest close so far
FEE, SPREAD = 0.009, 0.008  # the 3x fund: its fee, and the price of loans above treasury bills, a year
WHO = ("waits", "panics", "borrows", "spends", "keeps on")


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


def whole_market(name):
    """Monthly change of all stocks, put together from five industries: {month: change}."""
    text = fetch(SITE + name + "_CSV.zip", name + ".csv")
    parts = []
    for title in ("Average Value Weighted Returns -- Monthly", "Number of Firms in Portfolios", "Average Firm Size"):
        block = re.split(r"\r?\n\s*\r?\n", text[text.index(title):], maxsplit=1)[0]
        parts.append({m: np.array([float(x) for x in v.split(",")]) for m, v in re.findall(r"^\s*(\d{6})\s*,(.*)$", block, re.M)})
    change, firms, size = parts
    return {m: float((change[m] * firms[m] * size[m]).sum() / (firms[m] * size[m]).sum()) / 100 for m in change}


class Market:
    """Every array has one number a day: the day (20261030) and what $1 grew to."""

    def __init__(self):
        days, v = french("F-F_Research_Data_Factors_daily", 8)
        months, w = french("F-F_Research_Data_Factors", 6)
        where = {m: i for i, m in enumerate(months)}
        m = np.array([where[d[:6]] for d in days])
        spread = lambda monthly: (monthly ** (1 / np.bincount(m)))[m]
        stocks = 1 + v[:, 0] + v[:, 3]
        # the daily file is rounded to 0.01%, so every month is made to end as in the monthly file
        stocks = stocks * spread((1 + w[:, 0] + w[:, 3]) / np.exp(np.bincount(m, np.log(stocks))))
        bills = spread(1 + w[:, 3])
        level, last = {}, None
        for year, month, value in re.findall(r"^(\d{4})-(\d\d)-\d\d,([\d.]*)\s*$", fetch(CPI, "CPIAUCNS.csv"), re.M):
            last = level[year + month] = float(value) if value else last  # a missing month takes the month before it
        prices = np.array([level.get(d[:6], last) for d in days])
        full, bare = whole_market("5_Industry_Portfolios"), whole_market("5_Industry_Portfolios_Wout_Div")
        size = np.bincount(m)
        no_dividends = np.array([((1 + bare[d[:6]]) / (1 + full[d[:6]])) ** (1 / size[k]) for d, k in zip(days, m)])
        triple = np.maximum(1 + 3 * (stocks - 1) - 2 * (bills - 1 + SPREAD / 252) - FEE / 252, 0)
        days = np.array([int(d) for d in days])
        keep = days <= LAST_DAY
        self.days, self.prices = days[keep], prices[keep]
        self.stocks, self.bills, self.triple, self.spent = (np.cumprod(x[keep]) for x in (stocks, bills, triple, stocks * no_dividends))

    def crashes(self, fall=CRASH):
        """(top, lowest day): every fall of this size from the highest close so far."""
        out, top, s = [], 0, self.stocks
        for t in range(1, len(s) + 1):
            if t == len(s) or s[t] >= s[top]:
                low = top + int(s[top:t].argmin())
                if s[low] / s[top] - 1 <= -fall:
                    out.append((top, low))
                top = t
        return out

    def years(self, a, b):
        date = lambda d: datetime.date(d // 10000, d // 100 % 100, d % 100)
        return None if b is None else (date(int(self.days[b])) - date(int(self.days[a]))).days / 365.25

    def panic(self, top, sell=CRASH, wait=None):
        """(money every day since the top, day of selling, day of buying back). wait: years in treasury bills, 0 = for ever."""
        s, b, n = self.stocks, self.bills, len(self.days)
        out = np.flatnonzero(s[top:] / s[top] - 1 <= -sell)
        if not len(out):
            return None
        out = top + int(out[0])
        if wait is None:
            home = np.flatnonzero(s[out:] >= s[top])
        elif wait:
            home = np.flatnonzero(self.days[out:] >= self.days[out] + round(wait) * 10000)
        else:
            home = []
        home = out + int(home[0]) if len(home) else n - 1
        money = np.empty(n - top)
        money[:out - top + 1] = s[top:out + 1] / s[top]
        money[out - top:home - top + 1] = money[out - top] * b[out:home + 1] / b[out]
        money[home - top:] = money[home - top] * s[home:] / s[home]
        return 1000 * money, out, home

    def paths(self, top, monthly=100, sell=CRASH, wait=None):
        """{who: (money, everything put in)} for every day since the top."""
        flat = np.full(len(self.days) - top, 1000.0)
        put = np.zeros(len(self.days))
        put[top] = 1000
        month = np.flatnonzero(np.diff(self.days // 100)) + 1
        put[month[month > top]] = monthly
        grow = lambda x: 1000 * x[top:] / x[top]
        p = self.panic(top, sell, wait)
        return {"waits": (grow(self.stocks), flat), "panics": (p[0], flat) if p else None, "borrows": (grow(self.triple), flat),
                "spends": (grow(self.spent), flat), "keeps on": ((np.cumsum(put / self.stocks) * self.stocks)[top:], np.cumsum(put)[top:])}

    def back(self, top, low, path, who, sell=CRASH):
        """(first day all the money is back, the day since when it is back for good), each None if not yet.
        We look after the lowest day of the crash; for the one who sells, from the day of selling."""
        money, paid = path
        good = money >= paid * (1 - 1e-12)
        start = low - top
        if who == "panics":
            start = int(np.flatnonzero(self.stocks[top:] / self.stocks[top] - 1 <= -sell)[0])
        first, bad = np.flatnonzero(good[start:]), np.flatnonzero(~good)
        last = int(bad[-1]) + 1 if len(bad) else 0
        return top + start + int(first[0]) if len(first) else None, top + last if top + last < len(self.days) else None

    def falls(self):
        """The deepest fall after every top that was followed by a fall of 10% or more."""
        return [(int(self.days[top]), float(self.stocks[low] / self.stocks[top] - 1)) for top, low in self.crashes(.10)]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--monthly", type=float, default=100, help="dollars every month for the one who keeps on buying")
    p.add_argument("--sell", type=float, default=100 * CRASH, help="the scared one sells after this fall, percent")
    p.add_argument("--return", dest="wait", type=float, help="he comes back so many years after selling; 0 = never")
    p.add_argument("--falls", action="store_true")
    p.add_argument("--later", type=int, help="years")
    p.add_argument("--from", dest="first", help="your own day of purchase, like 2007-10-09")
    p.add_argument("--prices", action="store_true")
    args = p.parse_args()
    if not 5 <= args.sell <= 80:
        p.error("--sell must be between 5 and 80")
    if not 0 <= args.monthly <= 1e6 or args.wait is not None and args.wait not in range(0, 51) or args.later is not None and not 1 <= args.later <= 90:
        p.error("--monthly must be from 0 to 1000000, --return whole years from 0 to 50, --later from 1 to 90")
    m = Market()
    found = m.crashes()
    if args.first:
        try:
            day = int(datetime.date.fromisoformat(args.first).strftime("%Y%m%d"))
        except ValueError:
            p.error(f"{args.first} is not a day like 1929-09-03")
        top = int(np.searchsorted(m.days, day, "right")) - 1
        if not 0 <= top < len(m.days) - 1:
            p.error(f"--from must be between {m.days[0]} and {m.days[-2]}")
        if m.days[top] != day:
            print(f"{args.first} was not a trading day, so this is the close of {m.days[top]}.")
        s = m.stocks
        deep = np.flatnonzero(s[top:] / s[top] - 1 <= -CRASH)
        if not len(deep):
            print("Stocks never closed 25% below the price of that day, so there was no crash to wait out. The deepest fall since then is shown.")
        start = top + int(deep[0]) if len(deep) else top
        ahead = np.flatnonzero(s[start:] >= s[top]) if len(deep) else []
        end = start + int(ahead[0]) if len(ahead) else len(s)
        found = [(top, start + int(s[start:end].argmin()))]
        if found[0][1] == top:
            print("Stocks never closed below the price of that day at all: the money was never gone.")
            return
    if args.falls:
        f = m.falls()
        print(f"After {len(f)} tops stocks fell by 10% or more before the next top.")
        for n in (15, 20, 25, 30, 40, 50):
            print(f"  {n}% or more: {sum(x <= -n / 100 for _, x in f)}")
        print(*(f"{d}: {100 * x:.1f}%" for d, x in f), sep="\n")
        return
    if args.prices:
        print("Years until the $1,000 of the one who waits is back for the first time\n    bought   in dollars   in what it can buy")
        a = b = 0
        for top, low in found:
            grown = m.stocks[top:] / m.stocks[top]
            real = grown / (m.prices[top:] / m.prices[top])
            one, two = (m.years(top, top + low - top + int(np.flatnonzero(x[low - top:] >= 1)[0])) if (x[low - top:] >= 1).any() else None for x in (grown, real))
            a += one is not None and one <= 5
            b += two is not None and two <= 5
            print(f"{m.days[top]:>10d}{'not yet' if one is None else f'{one:.1f}':>13s}{'not yet' if two is None else f'{two:.1f}':>21s}")
        print(f"\nBack within five years: {a} of {len(found)} in dollars, {b} of {len(found)} in what it can buy.")
        return
    if args.later:
        print(f"$1,000 at each top, {args.later} years later\n{'bought':>10s}{'stocks':>10s}{'after inflation':>17s}{'treasury bills':>16s}{'after inflation':>17s}")
        for top, _ in found:
            end = int(np.searchsorted(m.days, m.days[top] + args.later * 10000, "right")) - 1
            if m.days[top] + args.later * 10000 <= m.days[-1]:
                a, b, c = (x[end] / x[top] for x in (m.stocks, m.bills, m.prices))
                print(f"{m.days[top]:>10d}{1000 * a:>10,.0f}{1000 * a / c:>17,.0f}{1000 * b:>16,.0f}{1000 * b / c:>17,.0f}")
            else:
                print(f"{m.days[top]:>10d}   not enough data yet")
        return
    show = lambda x: "not yet" if x is None else f"{x:.1f}"
    print("Years from the top until all the money put in is back: for the first time / for good\n")
    print(f"{'bought':>10s}{'fall':>8s}" + "".join(f"{w:>20s}" for w in WHO))
    later = earlier = n = 0
    for top, low in found:
        cells, first = [], {}
        for who, path in m.paths(top, args.monthly, args.sell / 100, args.wait).items():
            if path is None:
                cells.append("did not sell")
                continue
            a, b = (m.years(top, x) for x in m.back(top, low, path, who, args.sell / 100))
            first[who] = 1e9 if a is None else a
            cells.append(f"{show(a)} / {show(b)}")
        if "panics" in first:
            n += 1
            later += first["panics"] > first["waits"]
            earlier += first["panics"] < first["waits"]
        print(f"{m.days[top]:>10d}{100 * (m.stocks[low] / m.stocks[top] - 1):>7.1f}%" + "".join(f"{c:>20s}" for c in cells))
    if n:
        print(f"\nThe one who sold was back later than the one who waited in {later} of {n}, earlier in {earlier}.")


if __name__ == "__main__":
    main()
