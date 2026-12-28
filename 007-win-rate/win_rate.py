"""A strategy wins 90% of its trades. Do you make money? Four famous signals and one trick on all US stocks.

    pip install numpy
    python win_rate.py                            # the last ten years and the trick since 1928
    python win_rate.py --from 2006-11 --to 2016-10
    python win_rate.py --settings                 # the same signals with other settings
    python win_rate.py --trades                   # the longest trades of the trick

Data: Kenneth R. French Data Library, built from CRSP: all US stocks, every day since July 1926. The script downloads it into data/.
A signal at one close, the trade at the next close. Signals look at prices without dividends, results include dividends.
Money outside stocks earns the rate of treasury bills. Every rule begins with cash and waits for its first signal. This is research, not investment advice.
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
FEE = 0.0005  # one purchase or one sale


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


def market():
    """Days, growth of $1 with dividends, growth of $1 in treasury bills, and the price without dividends."""
    days, names, v = french("F-F_Research_Data_Factors_daily", True)
    stocks = v[:, names.index("Mkt-RF")] + v[:, names.index("RF")]
    months, names, v = french("F-F_Research_Data_Factors", False)
    index, bills = v[:, names.index("Mkt-RF")] + v[:, names.index("RF")], v[:, names.index("RF")]
    where = {m: i for i, m in enumerate(months)}
    m = np.array([where[d[:7]] for d in days])
    spread = lambda monthly: ((1 + monthly) ** (1 / np.bincount(m)))[m]  # a monthly growth, cut into equal daily parts
    # the daily file is rounded to 0.01%, so every month is made to end as in the monthly file
    stocks = (1 + stocks) * spread((1 + index) / np.exp(np.bincount(m, np.log1p(stocks))) - 1)
    name = "17_Industry_Portfolios"
    full, without = french(name, False)[2], french(name + "_Wout_Div", False)[2]
    size = french(name, False, "Number of Firms")[2] * french(name, False, "Average Firm Size")[2]
    paid = ((full - without) * size).sum(axis=1) / size.sum(axis=1)
    return np.array(days), np.cumprod(stocks), np.cumprod(spread(bills)), np.cumprod(stocks / spread(paid))


def average(x, n):
    total = np.cumsum(np.r_[0, x])
    return np.r_[np.full(n - 1, np.nan), (total[n:] - total[:-n]) / n]


def smooth(x, share):
    out = np.empty(len(x))
    out[0] = x[0]
    for t in range(1, len(x)):
        out[t] = out[t - 1] + (x[t] - out[t - 1]) * share
    return out


def rsi(price, n):
    """Relative strength index of W. Wilder."""
    change = np.diff(price, prepend=price[0])
    up, down = smooth(np.maximum(change, 0), 1 / n), smooth(np.maximum(-change, 0), 1 / n)
    return 100 * up / np.maximum(up + down, 1e-15)


def golden_cross(p, fast=50, slow=200):
    a, b = average(p, fast), average(p, slow)
    return a > b, a < b


def rsi_14(p, low=30, high=70):
    r = rsi(p, 14)
    return r < low, r > high


def macd(p, fast=12, slow=26, signal=9):
    line = smooth(p, 2 / (fast + 1)) - smooth(p, 2 / (slow + 1))
    s = smooth(line, 2 / (signal + 1))
    return line > s, line < s


def rsi_2(p, low=10):
    return (rsi(p, 2) < low) & (p > average(p, 200)), p > average(p, 5)


SIGNALS = {"Golden cross 50/200": golden_cross, "RSI 14, 30/70": rsi_14, "MACD 12/26/9": macd, "RSI 2 under 10": rsi_2}
OTHERS = {"Golden cross 20/100": (golden_cross, 20, 100), "Golden cross 100/200": (golden_cross, 100, 200), "RSI 14, 35/65": (rsi_14, 35, 65), "RSI 14, 20/80": (rsi_14, 20, 80),
          "MACD 8/17/9": (macd, 8, 17, 9), "MACD 5/35/5": (macd, 5, 35, 5), "RSI 2 under 5": (rsi_2, 5), "RSI 2 under 15": (rsi_2, 15)}


def run(enter, leave, wealth, bills, first, last, fee=FEE):
    """Trades [(bought, sold, result after costs)], $1,000 at the end, and the share of days in stocks. Days first..last are closes."""
    money, bought, trades, inside = 1000.0, None, [], 0
    for t in range(first + 1, last + 1):
        money *= (wealth if bought is not None else bills)[t] / (wealth if bought is not None else bills)[t - 1]
        inside += bought is not None
        if t == last:
            break
        if bought is None and enter[t - 1]:
            bought, money = t, money * (1 - fee)
        elif bought is not None and leave[t - 1] and t > bought:
            trades.append((bought, t, wealth[t] / wealth[bought] * (1 - fee) ** 2 - 1))
            bought, money = None, money * (1 - fee)
    if bought is not None:  # still open: sold at the last price
        trades.append((bought, last, wealth[last] / wealth[bought] * (1 - fee) ** 2 - 1))
        money *= 1 - fee
    return trades, money, inside / (last - first)


def old_costs(days):
    """One purchase or one sale of large US stocks. After C. Jones (2002), later years are our estimate. The same table as in test 003."""
    table = ((1929, 0.5), (1933, 1.0), (1952, 0.8), (1975, 1.1), (1982, 0.8), (1990, 0.5), (1997, 0.3), (2000, 0.2), (2009, 0.1), (9999, 0.05))
    return np.array([next(c for last, c in table if int(d[:4]) <= last) / 100 for d in days])


def trick(wealth, bills, first, last, take=0.01, fee=0.0):
    """Buy. Sell at the first close that is up 1% or more after costs, never at a loss. Buy again at the next close."""
    fee = np.broadcast_to(fee, len(wealth))
    trades, money, t = [], 1000.0, first
    while t < last:
        left = wealth[t + 1:last + 1] / wealth[t] * (1 - fee[t]) * (1 - fee[t + 1:last + 1])
        up = np.flatnonzero(left >= 1 + take)
        end = t + 1 + up[0] if len(up) else last
        result = float(left[end - t - 1] - 1)
        trades.append((t, int(end), result))
        money *= 1 + result
        if end < last:
            money *= bills[end + 1] / bills[end]
        t = end + 1
    return trades, money


def show(name, trades, money, inside=None):
    r = np.array([x[2] for x in trades])
    gain, loss = r[r > 0], r[r <= 0]
    print(f"{name:24s}{len(gain):4d} of {len(r):4d} won, {100 * np.mean(r > 0) if len(r) else 0:5.1f}%   average win {100 * gain.mean() if len(gain) else 0:+6.1f}%   average loss {100 * loss.mean() if len(loss) else 0:+6.1f}%   $1,000 became ${money:>12,.0f}"
          + (f"   in stocks {100 * inside:3.0f}% of days" if inside is not None else ""))


def place(days, first, last):
    """The last close before the first month and the last close of the last month."""
    return max(int(np.searchsorted(days, first)) - 1, 0), int(np.searchsorted(days, last + "-99")) - 1


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--from", dest="first", default="2016-11", help="for example 2006-11")
    p.add_argument("--to", dest="last", default="2026-10")
    p.add_argument("--settings", action="store_true")
    p.add_argument("--trades", action="store_true")
    args = p.parse_args()
    days, wealth, bills, price = market()
    a, b = place(days, args.first, args.last)
    print(f"{args.first} to {args.last}, {100 * FEE:.2f}% for every purchase and every sale\n")
    print(f"{'Just hold':24s}$1,000 became ${1000 * wealth[b] / wealth[a]:,.0f}, treasury bills ${1000 * bills[b] / bills[a]:,.0f}\n")
    for name, signal in SIGNALS.items():
        show(name, *run(*signal(price), wealth, bills, a, b))
    if args.settings:
        print()
        for name, (signal, *numbers) in OTHERS.items():
            show(name, *run(*signal(price, *numbers), wealth, bills, a, b))
    show("Take 1%, never lose", *trick(wealth, bills, a, b, fee=FEE))
    a, b = place(days, "1928-01", "2026-10")
    trades, money = trick(wealth, bills, a, b)
    print(f"\nThe trick since January 1928, no costs. Just hold: ${1000 * wealth[b] / wealth[a]:,.0f}")
    show("Take 1%, never lose", trades, money)
    show("with costs of the time", *trick(wealth, bills, a, b, fee=old_costs(days)))
    print("The longest trades without costs:")
    for x, y, r in sorted(trades, key=lambda q: q[0] - q[1])[:8 if args.trades else 1]:
        low = x + int(np.argmin(wealth[x:y + 1]))
        print(f"   bought {days[x]}, {"still open" if y == b else "sold"} {days[y]}: {(np.datetime64(days[y]) - np.datetime64(days[x])).astype(int) / 365.25:.1f} years for {100 * r:+.1f}%, at the worst {100 * (wealth[low] / wealth[x] - 1):+.0f}% on {days[low]}")


if __name__ == "__main__":
    main()
