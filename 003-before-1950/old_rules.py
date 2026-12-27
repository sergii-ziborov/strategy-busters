"""Nine trading rules invented before 1950: how did they work then, and how do they work now?

    pip install numpy
    python old_rules.py              # all nine rules, about 15 seconds the first time
    python old_rules.py --free       # the same without trading costs
    python old_rules.py --from 2000-01 --to 2009-12

Data: Kenneth R. French Data Library, built from CRSP. The script downloads it into data/. All US stocks since July 1926.
A rule decides at one close and trades at the next close. Rules that only need the calendar trade on the day itself.
Money outside stocks earns the rate of treasury bills. Signals look at prices without dividends, as traders did then; results include dividends.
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

HERE = Path(__file__).parent
SITE = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"
THEN, NOW = ("1927-08", "1949-12"), ("2016-11", "2026-10")
# The exchange was closed on these weekdays, but they were not holidays: storms, mourning, wars, crises, too much paper work.
# On the day before nobody could buy "because of a holiday". In 1968 the exchange also rested on most Wednesdays from June.
NOT_HOLIDAYS = set("""1927-06-13 1929-11-01 1929-11-29 1933-03-06 1945-08-15 1963-11-25 1968-04-09 1969-02-10 1969-03-31 1969-07-21 1972-12-28
1973-01-25 1977-07-14 1985-09-27 1994-04-27 2001-09-11 2004-06-11 2007-01-02 2012-10-29 2018-12-05 2025-01-09""".split())


def french(name, daily, table=None):
    """One table of a file, the first one if no title is given: dates, column names and numbers (returns: 0.01 is 1%)."""
    path = HERE / "data" / (name + ".csv")
    if not path.exists():
        print("downloading", name, flush=True)
        path.parent.mkdir(exist_ok=True)
        request = urllib.request.Request(SITE + name + "_CSV.zip", headers={"User-Agent": "Mozilla/5.0 (research script)"})
        archive = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(request, timeout=60).read()))
        path.write_bytes(archive.read(archive.namelist()[0]))
    lines = path.read_text(encoding="latin1").splitlines()
    row = re.compile(r"\s*(\d{%d})\s*,(.*)" % (8 if daily else 6))
    start = next(i for i, line in enumerate(lines) if table in line) if table else 0
    k = next(i for i in range(start, len(lines)) if row.match(lines[i]))
    names, dates, values = [c.strip() for c in lines[k - 1].split(",")][1:], [], []
    while k < len(lines) and row.match(lines[k]):
        date, rest = row.match(lines[k]).groups()
        dates.append(f"{date[:4]}-{date[4:6]}" + (f"-{date[6:]}" if daily else ""))
        values.append([float(x) for x in rest.split(",")])
        k += 1
    values = np.array(values)
    if table:
        return dates, names, values
    values[values <= -99] = np.nan
    return dates, names, values / 100


def cost(year):
    """One purchase or one sale of large US stocks, commission and spread. After C. Jones (2002), later years are our estimate."""
    table = ((1929, 0.5), (1933, 1.0), (1952, 0.8), (1975, 1.1), (1982, 0.8), (1990, 0.5), (1997, 0.3), (2000, 0.2), (2009, 0.1), (9999, 0.05))
    return next(c for last, c in table if year <= last) / 100


def dividends(months):
    """What the market and the transport companies paid each month: the return with dividends minus the return without them."""
    name = "17_Industry_Portfolios"
    dates, names, full = french(name, False)
    assert dates == months
    paid = full - french(name + "_Wout_Div", False)[2]
    size = french(name, False, "Number of Firms")[2] * french(name, False, "Average Firm Size")[2]
    return (paid * size).sum(axis=1) / size.sum(axis=1), paid[:, names.index("Trans")]


def average(x, n):
    total = np.cumsum(np.r_[0, x])
    return np.r_[np.full(n - 1, np.nan), (total[n:] - total[:-n]) / n]


def highest(x, n):
    """The highest of the n days before today."""
    return np.r_[np.full(n, np.nan), np.lib.stride_tricks.sliding_window_view(x, n)[:-1].max(axis=1)]


def direction(price, n):
    """1 after a new high of n days, -1 after a new low, and it stays so until the opposite happens."""
    up, down, state, out = price > highest(price, n), -price > highest(-price, n), 0, np.zeros(len(price))
    for t in range(len(price)):
        state = 1 if up[t] else -1 if down[t] else state
        out[t] = state
    return out


def all_rules(free=False, dow_days=63):
    days, names, v = french("F-F_Research_Data_Factors_daily", True)
    stocks = v[:, names.index("Mkt-RF")] + v[:, names.index("RF")]
    transport_days, names, v = french("17_Industry_Portfolios_daily", True)
    assert transport_days == days
    transport = v[:, names.index("Trans")]
    months, names, v = french("F-F_Research_Data_Factors", False)
    index = v[:, names.index("Mkt-RF")] + v[:, names.index("RF")]
    n = len(days)
    dates = [dt.date.fromisoformat(d) for d in days]
    month, year = np.array([d.month for d in dates]), np.array([d.year for d in dates])
    fee = np.zeros(n) if free else np.array([cost(y) for y in year])
    where = {m: i for i, m in enumerate(months)}
    month_of_day = np.array([where[d[:7]] for d in days])
    days_in_month = np.bincount(month_of_day)

    def spread(monthly):
        """A monthly growth, cut into equal daily parts."""
        return ((1 + monthly) ** (1 / days_in_month))[month_of_day]

    # The daily file is rounded to 0.01%, which is a lot for the tiny rates of the 1930s. Every month must end as in the monthly file.
    monthly_bills = v[:, names.index("RF")]
    bills = spread(monthly_bills) - 1
    stocks = (1 + stocks) * spread((1 + index) / np.exp(np.bincount(month_of_day, np.log1p(stocks))) - 1) - 1
    paid, paid_transport = dividends(months)
    price = np.cumprod((1 + stocks) / spread(paid))
    transport = np.cumprod((1 + transport) / spread(paid_transport))

    def timing(hold, wait):
        """hold: 1 in stocks, 0 in bills. wait 2: decided at the close of day t, bought at the close of t+1, so it earns from t+2."""
        hold = np.r_[np.zeros(wait), np.asarray(hold, float)[: n - wait]]
        traded = np.abs(np.diff(np.r_[0, hold]))
        growth = np.log1p(np.where(hold > 0, stocks, bills)) + np.log1p(-traded * fee)
        return np.expm1(np.bincount(month_of_day, growth, len(months)))

    def tenth(file, column, turnover, times):
        """One of ten groups of companies, weighted by size. turnover: the share of the basket that is changed every month, our estimate."""
        dates, names, v = french(file, False)
        out = np.full(len(months), np.nan)
        for d, r in zip(dates, v[:, names.index(column)]):
            out[where[d]] = r
        return out - 2 * turnover * times * monthly_fee

    monthly_fee = np.zeros(len(months)) if free else np.array([cost(int(m[:4])) for m in months])

    # 1922. Stocks and transport must confirm each other
    both, dow, state = direction(price, dow_days) + direction(transport, dow_days), np.zeros(n), 0
    for t in range(n):
        state = 1 if both[t] == 2 else 0 if both[t] == -2 else state
        dow[t] = state
    # 1923. Buy a new high of the year, leave at a low of 50 days
    top, bottom, new_high, state = price > highest(price, 252), -price > highest(-price, 50), np.zeros(n), 0
    for t in range(n):
        state = 1 if top[t] else 0 if bottom[t] else state
        new_high[t] = state
    # 1934. Only the day before a holiday
    holiday = np.zeros(n)
    for t in range(n - 1):
        closed = [dates[t] + dt.timedelta(k) for k in range(1, (dates[t + 1] - dates[t]).days)]
        closed = [d for d in closed if d.weekday() < 5 and not (d.year == 1968 and d.month >= 6 and d.weekday() == 2 and d.day != 25)]
        holiday[t] = bool(closed) and str(closed[0]) not in NOT_HOLIDAYS
    # 1942. The smallest companies in January, the index in other months. Two switches a year; small companies cost 2.5 times more to trade
    january = np.array([m.endswith("-01") for m in months])
    small = tenth("Portfolios_Formed_on_ME", "Lo 10", 0, 0)
    switch = (january | np.roll(january, 1)) * (1 + 2.5) * monthly_fee
    rules = {
        "1922 Dow Theory": timing(dow, 2),
        "1923 Buy new highs": timing(new_high, 2),
        "1930 Skip Mondays": timing([d.weekday() != 0 for d in dates], 0),
        "1934 Cheap stocks": tenth("Portfolios_Formed_on_BE-ME", "Hi 10", 0.035, 1.5),
        "1934 Day before a holiday": timing(holiday, 0),
        "1935 Sell in May": timing((month >= 11) | (month <= 4), 0),
        "1935 200-day average": timing(price > average(price, 200), 2),
        "1937 Last year's winners": tenth("10_Portfolios_Prior_12_2", "Hi PRIOR", 0.30, 1.5),
        "1942 Small ones in January": np.where(january, small, index) - switch,
    }
    return months, index, rules


def summary(r):
    """Growth a year and the worst fall, seen on month ends."""
    path = np.cumprod(1 + r)
    return path[-1] ** (12 / len(r)) - 1, (path / np.maximum.accumulate(np.r_[1, path])[1:] - 1).min()


def window(months, index, rules, first, last):
    w = np.array([first <= m <= last for m in months])
    out = {"Just hold all stocks": (*summary(index[w]), 0.0, 0.0)}
    for name, r in rules.items():
        gap = r[w] - index[w]
        out[name] = (*summary(r[w]), summary(r[w])[0] - summary(index[w])[0], gap.mean() / gap.std(ddof=1) * np.sqrt(w.sum()))
    return out


def main():
    args = argparse.ArgumentParser(description="Nine rules from before 1950. Research, not advice.")
    args.add_argument("--free", action="store_true", help="no trading costs")
    args.add_argument("--from", dest="first", help="for example 2000-01")
    args.add_argument("--to", dest="last", default="2026-10")
    args = args.parse_args()
    months, index, rules = all_rules(args.free)
    for first, last in [(args.first, args.last)] if args.first else [THEN, ("1950-01", "2026-10"), ("2000-01", "2026-10"), NOW]:
        table = window(months, index, rules, first, last)
        print(f"\n{first} to {last}{', no costs' if args.free else ''}\n{'':28}a year   to the index   t     worst fall")
        for name, (year, fall, gap, t) in table.items():
            print(f"{name:28}{100 * year:5.1f}%" + (f"{100 * gap:+11.1f}  {t:+9.1f}" if gap else " " * 22) + f"{100 * fall:11.0f}%")
        print("better than the index:", sum(v[2] > 0 for v in table.values()), "of", len(rules))


if __name__ == "__main__":
    main()
