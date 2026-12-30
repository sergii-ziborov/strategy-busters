"""Soybean oil beat Wall Street for 33 years. How did we find it?

    pip install numpy
    python soybean.py                                         # the numbers of the video
    python soybean.py --split 1987                            # search before 1987, test after
    python soybean.py --thing Copper --months 7 --when lower  # one rule of your own
    python soybean.py --cost 0.1                              # every switch costs 0.1%
    python soybean.py --shuffle 1000                          # the same search on shuffled prices
    python soybean.py --list                                  # the names of all things

A rule: if the price of a thing is lower (or higher) than some months ago, hold stocks in the next month, otherwise treasury bills.
Data: World Bank Commodity Price Data (The Pink Sheet), monthly average prices since 1960.
Stocks and treasury bills: Kenneth R. French Data Library, built from CRSP: all US stocks, dividends included.
The script downloads both into data/. No taxes. This is research, not investment advice.
"""
import argparse
import html
import io
import re
import urllib.request
import zipfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
FRENCH = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_CSV.zip"
BANK = "https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/CMO-Historical-Data-Monthly.xlsx"
AGENT = {"User-Agent": "Mozilla/5.0 (research script)"}
START, LAST = "1961-02", "2026-10"  # the first month for which all rules exist; the last month in the video
LONGEST = 12
WHEN = ("lower", "higher")


def fetch(url, name):
    path = HERE / "data" / name
    if not path.exists():
        print("downloading", name, flush=True)
        path.parent.mkdir(exist_ok=True)
        answer = urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=60).read()
        if url.endswith(".zip"):
            archive = zipfile.ZipFile(io.BytesIO(answer))
            answer = archive.read(archive.namelist()[0])
        path.write_bytes(answer)
    return path.read_bytes()


def sheet(name):
    """Rows of one sheet of the World Bank workbook as {column letters: text or number}."""
    book = zipfile.ZipFile(io.BytesIO(fetch(BANK, "CMO-Historical-Data-Monthly.xlsx")))
    read = lambda n: book.read("xl/" + n).decode("utf8")
    words = [html.unescape("".join(re.findall(r"<t[^>]*>(.*?)</t>", x, re.S))) for x in re.findall(r"<si>(.*?)</si>", read("sharedStrings.xml"), re.S)]
    files = {re.search(r'\bId="([^"]+)', x)[1]: re.search(r'Target="([^"]+)', x)[1] for x in re.findall(r"<Relationship [^>]*>", read("_rels/workbook.xml.rels"))}
    key = next(re.search(r'r:id="([^"]+)', x)[1] for x in re.findall(r"<sheet [^>]*>", read("workbook.xml")) if f'name="{name}"' in x)
    for row in re.findall(r"<row [^>]*?[^/]>(.*?)</row>", read(files[key].replace("/xl/", "")), re.S):
        cells = {}
        for head, body in re.findall(r"<c ([^>]*?)(?:/>|>(.*?)</c>)", row, re.S):
            v = re.search(r"<v>(.*?)</v>", body, re.S)
            if v:
                cells[re.search(r'r="([A-Z]+)', head)[1]] = words[int(v[1])].strip() if 't="s"' in head else v[1] if 't="' in head else float(v[1])
        yield cells


def load():
    """Months, things, their prices (thing x month), and the growth of $1 in stocks and in bills in every month."""
    text = fetch(FRENCH, "F-F_Research_Data_Factors.csv").decode("utf-8-sig", "replace")
    paid = {m[:4] + "-" + m[4:]: [float(x) / 100 for x in v.split(",")] for m, v in re.findall(r"^\s*(\d{6})\s*,(.*)$", text, re.M)}
    months = [m for m in sorted(paid) if "1960-01" <= m <= LAST]
    rows = list(sheet("Monthly Prices"))
    head = next(r for r in rows if "Gold" in r.values())
    price = {n.replace("*", "").strip(): {} for n in head.values() if n != "Natural gas index"}
    for r in rows:
        if re.fullmatch(r"\d{4}M\d\d", str(r.get("A"))):
            for k, n in head.items():
                if isinstance(r.get(k), float) and r[k] > 0 and n != "Natural gas index":
                    price[n.replace("*", "").strip()][r["A"].replace("M", "-")] = r[k]
    # only things with a price in every month; the price of the last month is not needed
    names = [n for n, p in price.items() if all(m in p for m in months[:-1])]
    prices = np.array([[price[n].get(m, np.nan) for m in months] for n in names])
    stocks = np.array([1 + paid[m][0] + paid[m][3] for m in months])
    bills = np.array([1 + paid[m][3] for m in months])
    return months, names, prices, stocks, bills


def signals(prices):
    """True where a rule holds stocks. Rules are in the order thing, look back, lower or higher."""
    things, months = prices.shape
    level = np.log(prices)
    out = np.zeros((things, LONGEST, 2, months), bool)
    for back in range(1, LONGEST + 1):
        change = level[:, back:-1] - level[:, :-back - 1]  # known at the end of a month
        out[:, back - 1, 0, back + 1:] = change < -1e-9  # used in the next month
        out[:, back - 1, 1, back + 1:] = change > 1e-9
    return out.reshape(-1, months)


def money(rules, stocks, bills, a, b, cost=0.0):
    """What $1,000 became in months a..b (b is not included), for every rule."""
    s, r = np.log(stocks[a:b]), np.log(bills[a:b])
    x = rules[:, a:b]
    switches = (x[:, 1:] != x[:, :-1]).sum(1)
    return 1000 * np.exp((x * (s - r)).sum(1) + r.sum() + switches * np.log(1 - cost))


def title(names, i):
    back = i // 2 % LONGEST + 1
    return f"{names[i // 2 // LONGEST]}, {WHEN[i % 2]} than {back} month{'s' if back > 1 else ''} ago"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--split", type=int, default=1994, help="year of the split: search until January, test from February")
    p.add_argument("--cost", type=float, default=0, help="percent for every switch")
    p.add_argument("--thing", help="the thing of your own rule, see --list")
    p.add_argument("--months", type=int, help="look back, 1 to 12 months")
    p.add_argument("--when", choices=WHEN, help="lower or higher than so many months ago")
    p.add_argument("--shuffle", type=int, default=0, metavar="N", help="repeat the search N times on shuffled prices")
    p.add_argument("--list", action="store_true")
    args = p.parse_args()
    if not 1965 <= args.split <= 2022:
        p.error("--split must be a year from 1965 to 2022")
    if not 0 <= args.cost < 100:
        p.error("--cost must be a percent from 0 to less than 100")
    if args.thing is None and (args.months is not None or args.when):
        p.error("--months and --when need --thing")
    if args.thing is not None and args.shuffle:
        p.error("--shuffle repeats the whole search, so it does not go with --thing")
    args.months, args.when = 1 if args.months is None else args.months, args.when or "lower"
    if not 1 <= args.months <= LONGEST:
        p.error("--months must be from 1 to 12")
    if args.shuffle < 0:
        p.error("--shuffle must be 0 or more")
    months, names, prices, stocks, bills = load()
    if args.list:
        print("\n".join(names))
        return
    a, c, b, cost = months.index(START), months.index(f"{args.split}-02"), len(months), args.cost / 100
    rules = signals(prices)
    before, after = money(rules, stocks, bills, a, c, cost), money(rules, stocks, bills, c, b, cost)
    hold = 1000 * np.prod(stocks[a:c]), 1000 * np.prod(stocks[c:b])
    print(f"$1,000 at the start of each part{'':22s}{months[a]} to {months[c - 1]}{'':4s}{months[c]} to {months[-1]}")

    def show(name, x, y):
        print(f"{name:52s}{'$' + format(x, ',.0f'):>20s}{'$' + format(y, ',.0f'):>22s}")

    show("Always in stocks", *hold)
    if args.thing is not None:
        found = [k for k, n in enumerate(names) if n.lower() == args.thing.lower()] or [k for k, n in enumerate(names) if args.thing.lower() in n.lower()]
        if len(found) != 1:
            p.error(f"{args.thing}: " + ("which one? " + "; ".join(names[k] for k in found) if found else "no such thing, see --list"))
        i = (found[0] * LONGEST + args.months - 1) * 2 + WHEN.index(args.when)
        show(title(names, i), before[i], after[i])
        print(f"In stocks {100 * rules[i, a:c].mean():.0f}% and {100 * rules[i, c:b].mean():.0f}% of the months")
        return
    print(f"\nThe best 5 of {len(rules):,} rules in the first part")
    for i in np.argsort(-before, kind="stable")[:5]:
        show(title(names, i), before[i], after[i])
    won, again = before > hold[0], after > hold[1]
    print(f"\nRules that beat stocks in the first part: {won.sum()} of {len(rules):,}")
    print(f"How many of these beat stocks in the second part too: {(won & again).sum()}")
    print(f"Of all {len(rules):,} rules, beat stocks in the second part: {again.sum()}")
    if args.shuffle:
        print(f"\nThe same search on shuffled prices, {args.shuffle:,} times")
        luck = np.random.default_rng(16)
        steps = np.diff(np.log(prices[:, :-1]), axis=1)
        best, winners = [], []
        for _ in range(args.shuffle):
            # the months are put into a random order, the same for all things
            level = np.cumsum(np.column_stack([np.zeros(len(names)), steps[:, luck.permutation(steps.shape[1])], np.zeros(len(names))]), 1)
            x = money(signals(np.exp(level)), stocks, bills, a, c, cost)
            best.append(x.max())
            winners.append((x > hold[0]).sum())
        best, winners = np.array(best), np.array(winners)
        print(f"At least one rule beat stocks in the first part: {(winners > 0).sum():,} times of {args.shuffle:,}")
        print(f"Rules that beat stocks, typical: {np.median(winners):.0f}. The best rule, typical: ${np.median(best):,.0f}")
        print(f"The best shuffled rule was as good as the best real one: {(best >= before.max()).sum():,} times of {args.shuffle:,}")


if __name__ == "__main__":
    main()
