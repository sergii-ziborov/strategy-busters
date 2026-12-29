"""Gold, bananas or stocks: what became of $1,000?

    pip install numpy
    python bananas.py                            # the numbers of the video
    python bananas.py --from 1980-01 --to 2000-01
    python bananas.py --from 2000-01 --all       # every thing of the price list
    python bananas.py --list                     # the names of all things
    python bananas.py --thing "Coffee, Arabica"  # your own thing in place of bananas

Data: World Bank Commodity Price Data (The Pink Sheet), monthly average prices since 1960.
Stocks and treasury bills: Kenneth R. French Data Library, built from CRSP: all US stocks, dividends included.
Consumer prices: US Bureau of Labor Statistics, from FRED. The script downloads all of it into data/.
No storage, no taxes, no trading costs. This is research, not investment advice.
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
FRENCH = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"
BANK = "https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/CMO-Historical-Data-Monthly.xlsx"
PRICES = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCNS"
AGENT = {"User-Agent": "Mozilla/5.0 (research script)"}
FIRST, LAST = "1971-09", "2026-10"  # the dollar left gold in August 1971; the last month in the video
STOCKS, NO_DIVIDENDS, BILLS, LIFE = "US stocks", "US stocks without dividends", "Treasury bills", "Consumer prices"
OURS = (STOCKS, NO_DIVIDENDS, BILLS, LIFE)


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


def french(name, digits):
    text = fetch(FRENCH + name + "_CSV.zip", name + ".csv").decode("utf-8-sig", "replace")
    rows = re.findall(r"^\s*(\d{%d})\s*,(.*)$" % digits, text, re.M)
    return [r[0] for r in rows], np.array([[float(x) for x in r[1].split(",")] for r in rows]) / 100


def shares():
    """{month: average value of $1 over its days} for stocks with dividends and for treasury bills."""
    days, v = french("F-F_Research_Data_Factors_daily", 8)
    months, w = french("F-F_Research_Data_Factors", 6)
    where = {m: i for i, m in enumerate(months)}
    m = np.array([where[d[:6]] for d in days])
    spread = lambda monthly: ((1 + monthly) ** (1 / np.bincount(m)))[m]
    stocks, bills = 1 + v[:, 0] + v[:, 3], spread(w[:, 3])
    # the daily file is rounded to 0.01%, so every month is made to end as in the monthly file
    stocks = stocks * spread((1 + w[:, 0] + w[:, 3]) / np.exp(np.bincount(m, np.log(stocks))) - 1)
    mean = lambda x: dict(zip([q[:4] + "-" + q[4:] for q in months], np.bincount(m, np.cumprod(x)) / np.bincount(m)))
    return mean(stocks), mean(bills)


def industries(name):
    """Monthly change of the whole market, put together from five industries: {month: change}."""
    text = fetch(FRENCH + name + "_CSV.zip", name + ".csv").decode("utf-8-sig", "replace")
    parts = {}
    for title in ("Average Value Weighted Returns -- Monthly", "Number of Firms in Portfolios", "Average Firm Size"):
        block = re.split(r"\r?\n\s*\r?\n", text[text.index(title):], maxsplit=1)[0]
        parts[title[:9]] = {m: np.array([float(x) for x in v.split(",")]) for m, v in re.findall(r"^\s*(\d{6})\s*,(.*)$", block, re.M)}
    change, firms, size = parts.values()
    return {m: float((change[m] * firms[m] * size[m]).sum() / (firms[m] * size[m]).sum()) / 100 for m in change}


def without_dividends(stocks):
    """The same stocks when every dividend is spent: the monthly average, made smaller by the dividends paid so far."""
    full, bare = industries("5_Industry_Portfolios"), industries("5_Industry_Portfolios_Wout_Div")
    months = sorted(set(full) & set(bare))
    left = np.cumprod([(1 + bare[m]) / (1 + full[m]) for m in months])
    middle = np.sqrt(left * np.concatenate([[1], left[:-1]]))  # the average of a month is about its middle
    return {m[:4] + "-" + m[4:]: stocks[m[:4] + "-" + m[4:]] * x for m, x in zip(months, middle) if m[:4] + "-" + m[4:] in stocks}


def load():
    """{thing: {month: price}}. The World Bank things keep their own names."""
    rows = list(sheet("Monthly Prices"))
    head = next(r for r in rows if "Gold" in r.values())
    out = {n.replace("*", "").strip(): {} for n in head.values() if n != "Natural gas index"}
    for r in rows:
        if re.fullmatch(r"\d{4}M\d\d", str(r.get("A"))):
            for k, n in head.items():
                if isinstance(r.get(k), float) and r[k] > 0 and n != "Natural gas index":
                    out[n.replace("*", "").strip()][r["A"].replace("M", "-")] = r[k]
    out[STOCKS], out[BILLS] = shares()
    out[NO_DIVIDENDS] = without_dividends(out[STOCKS])
    out[LIFE] = {a: float(b) for a, b in re.findall(r"^(\d{4}-\d\d)-01,([\d.]+)\s*$", fetch(PRICES, "CPIAUCNS.csv").decode(), re.M)}
    return {n: {m: v for m, v in s.items() if m <= LAST} for n, s in out.items()}


def later(month, years):
    return f"{int(month[:4]) + years}{month[4:]}"


def became(series, a, b):
    """What $1,000 became, or None if there is no price in one of the months."""
    return 1000 * series[b] / series[a] if a in series and b in series else None


def duel(one, two, years, january=False):
    """(start, one, two) for every period of this length since September 1971."""
    starts = [m for m in sorted(one) if m >= FIRST and (not january or m.endswith("-01"))]
    out = [(m, became(one, m, later(m, years)), became(two, m, later(m, years))) for m in starts]
    return [x for x in out if x[1] and x[2]]


def table(data, a, b, names=None):
    rows = [(became(s, a, b), n) for n, s in data.items() if (names is None or n in names) and became(s, a, b)]
    return sorted(rows, reverse=True)


def month(text):
    if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", text):
        raise argparse.ArgumentTypeError(f"{text} is not a month like 1980-01")
    return text


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--from", dest="first", type=month)
    p.add_argument("--to", dest="last", type=month, default=LAST)
    p.add_argument("--thing", default="Banana, US")
    p.add_argument("--all", action="store_true", help="show every thing of the price list")
    p.add_argument("--list", action="store_true", help="show the names of all things")
    args = p.parse_args()
    data = load()
    if args.list:
        for n in sorted(data):
            print(f"{n:34s}{min(data[n])} - {max(data[n])}")
        return
    found = [n for n in data if args.thing.lower() == n.lower()] or [n for n in data if args.thing.lower() in n.lower()]
    if len(found) != 1:
        p.error(f"which one: {', '.join(found)}?" if found else f"there is no {args.thing}; see --list")
    mine = found[0]
    things = [n for n in data if n not in OURS]
    if args.first or args.last != LAST or args.all:
        a, b = args.first or "1980-01", args.last
        if a >= b:
            p.error("--from must be before --to")
        rows = table(data, a, b, None if args.all else {"Gold", mine, *OURS})
        if args.thing != p.get_default("thing") and not became(data[mine], a, b):
            p.error(f"no price of {mine} in {a if a not in data[mine] else b}; see --list")
        if not rows:
            p.error(f"no prices for {a} and {b}: the data end in {LAST}")
        print(f"$1,000 in the average month {a}, counted in {b}")
        for v, n in rows:
            print(f"{n:34s}${v:>10,.0f}")
        return
    print(f"$1,000 in{'':25s}1980-01 to 2000-01{'to ' + LAST:>14s}{'2000-01 to ' + LAST:>22s}")
    spans = (("1980-01", "2000-01"), ("1980-01", LAST), ("2000-01", LAST))
    for n in dict.fromkeys(("Gold", mine, "Banana, US", "Chicken", "Tea, avg 3 auctions", "Shrimps, Mexican", "Coffee, Arabica", "Crude oil, average", "Silver", STOCKS, NO_DIVIDENDS, BILLS, LIFE)):
        v = [became(data[n], a, b) for a, b in spans]
        print(f"{n:34s}" + "".join(f"{'-' if x is None else f'${x:,.0f}':>{w}s}" for x, w in zip(v, (18, 14, 22))))
    for a, b in spans:
        got = {n: became(data[n], a, b) for n in data}
        got = {n: v for n, v in got.items() if v}
        rest = [v for n, v in got.items() if n in things]
        better = lambda n: sum(v > got[n] for v in rest)
        print(f"{a} to {b}: {len(rest)} things, ahead of gold {better('Gold')}, of consumer prices {better(LIFE)}, of treasury bills {better(BILLS)}, of stocks {better(STOCKS)}")
    print(f"\n{FIRST} to {LAST}: " + ", ".join(f"{n} ${became(data[n], FIRST, LAST):,.0f}" for n in ("Gold", NO_DIVIDENDS, STOCKS)))
    near = [x for x in duel(data["Banana, US"], data["Gold"], 20) if "1978-01" <= x[0] <= "1982-12"]
    print(f"Bananas ahead of gold after 20 years, starts 1978 to 1982: {sum(x[1] > x[2] for x in near)} of {len(near)}")
    year = lambda n, y: np.mean([v for m, v in data[n].items() if m[:4] == y])
    print("Average of the year 1980 to average of 2000: " + ", ".join(f"{n} ${1000 * year(n, '2000') / year(n, '1980'):,.0f}" for n in ("Gold", "Banana, US")))
    print(f"\nEvery start month since {FIRST}, who has more money at the end")
    for one, two in dict.fromkeys((("Gold", STOCKS), (mine, "Gold"), (mine, STOCKS), ("Gold", LIFE), ("Gold", NO_DIVIDENDS))):
        if one == two:
            continue
        for n in (10, 20, 30):
            line = []
            for january in (False, True):
                w = duel(data[one], data[two], n, january)
                line.append(f"{sum(x[1] > x[2] for x in w):4d} of {len(w):3d}")
            print(f"{one + ' ahead of ' + two:52s}{n} years{line[0]:>13s}   only January starts{line[1]:>13s}")


if __name__ == "__main__":
    main()
