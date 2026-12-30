"""Does rain in New York move stocks? The umbrella strategy: out of stocks on every rainy day.

    pip install numpy
    python umbrella.py                             # the numbers of the video
    python umbrella.py --from 1980 --to 2000       # your own years
    python umbrella.py --rain 0.5                  # only days with half an inch of rain or more
    python umbrella.py --cost 0.1                  # every switch costs 0.1%
    python umbrella.py --station USW00093134       # rain of another place, here Los Angeles
    python umbrella.py --yesterday                 # no forecast: out of stocks on the day after the rain
    python umbrella.py --luck                      # the weather of other years on the same calendar days (always the whole history)

Rain: NOAA, GHCN-Daily, New York Central Park (US government). Station numbers: https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-stations.txt
Stocks and treasury bills: Kenneth R. French Data Library, built from CRSP: all US stocks, dividends included, every day since July 1926.
The script downloads both into data/. No taxes. This is research, not investment advice.
"""
import argparse
import csv
import datetime
import io
import re
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
FRENCH = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"
NOAA = "https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/"
AGENT = {"User-Agent": "Mozilla/5.0 (research script)"}
CENTRAL_PARK = "USW00094728"
LAST_DAY = 20261030  # the last day in the video; for newer data make it larger and delete the folder data/
ERAS = ((1926, 1965), (1966, 1995), (1996, 2026))
INCH = 254  # the file counts rain in tenths of a millimetre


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


def rain(station):
    """{20261030: rain and melted snow in tenths of a millimetre}"""
    rows = csv.DictReader(io.StringIO(fetch(NOAA + station + ".csv", station + ".csv")))
    return {int(r["DATE"].replace("-", "")): float(r["PRCP"]) for r in rows if (r.get("PRCP") or "").strip()}


def money(wet, stocks, bills, cost=0.0):
    """What $1,000 became: always in stocks, and with the umbrella. Also the number of switches."""
    switches = int((wet[1:] != wet[:-1]).sum())
    return 1000 * np.prod(1 + stocks), 1000 * np.prod(1 + np.where(wet, bills, stocks)) * (1 - cost) ** switches, switches


def gap(wet, stocks):
    """Average rainy day minus average dry day, and how many standard errors it is."""
    a, b = stocks[wet], stocks[~wet]
    d = a.mean() - b.mean()
    return d, d / np.sqrt(a.var() / len(a) + b.var() / len(b))


def other_year(day, shift):
    """The same calendar day so many years later; after 2026 it goes on with 1926."""
    year, rest = 1926 + (day // 10000 - 1926 + shift) % 101, day % 10000
    leap = year % 4 == 0 and (year % 100 or year % 400 == 0)
    return year * 10000 + (228 if rest == 229 and not leap else rest)


def windows(wet, stocks, years, length=30):
    """The gap in every period of 30 calendar years, from 1927 on."""
    total = lambda v: np.concatenate([[0], np.cumsum(v)])
    a, b, n = total(stocks * wet), total(stocks * ~wet), total(wet)
    edge = np.searchsorted(years, np.arange(1927, years[-1] + 2))
    p, q = edge[:-length], edge[length:]
    k = n[q] - n[p]
    return (a[q] - a[p]) / k - (b[q] - b[p]) / (q - p - k)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--from", dest="first", type=int, help="first year")
    p.add_argument("--to", dest="last", type=int, help="last year")
    p.add_argument("--rain", type=float, default=0.01, help="a rainy day has so many inches or more (default 0.01)")
    p.add_argument("--cost", type=float, default=0, help="percent for every switch")
    p.add_argument("--station", default=CENTRAL_PARK, help="NOAA station number (default: New York Central Park)")
    p.add_argument("--yesterday", action="store_true", help="use the rain of the trading day before")
    p.add_argument("--luck", action="store_true", help="other weather, always for the whole history")
    args = p.parse_args()
    if not args.rain >= 0.01:
        p.error("--rain must be 0.01 or more")
    if not 0 <= args.cost < 100:
        p.error("--cost must be a percent from 0 to less than 100")
    if not re.fullmatch(r"[A-Z]{2}[A-Z0-9_-]{9}", args.station):
        p.error("--station must be a NOAA number like USW00094728")
    days, stocks, bills = market()
    years = days // 10000
    first = years[0] if args.first is None else args.first
    last = years[-1] if args.last is None else args.last
    if not years[0] <= first <= last <= years[-1]:
        p.error(f"--from and --to must be years from {years[0]} to {years[-1]}, the first one not after the last one")
    try:
        fell = rain(args.station)
    except urllib.error.HTTPError:
        p.error(f"NOAA has no file for the station {args.station}")
    drops = np.array([fell.get(int(d), np.nan) for d in days])
    if args.yesterday:
        drops = np.concatenate([[np.nan], drops[:-1]])
    known, wet = np.isfinite(drops), drops >= args.rain * INCH - 0.6  # the file is rounded to 0.1 mm
    eras = ((first, last),) if args.first is not None or args.last is not None else ERAS + ((first, last),)
    print(f"{'years':12s}{'trading days':>13s}{'rainy':>7s}{'rainy day':>12s}{'dry day':>10s}{'gap':>9s}{'t':>7s}{'always in':>15s}{'umbrella':>14s}{'switches':>10s}")
    for a, b in eras:
        k = (years >= a) & (years <= b) & known
        w = wet[k]
        if w.sum() < 30 or (~w).sum() < 30:
            print(f"{a}-{b}   not enough rainy or dry days")
            continue
        hold, umbrella, switches = money(w, stocks[k], bills[k], args.cost / 100)
        print(f"{a}-{b:<7d}{k.sum():>13,d}{100 * w.mean():>6.0f}%{100 * stocks[k][w].mean():>+11.3f}%{100 * stocks[k][~w].mean():>+9.3f}%"
              f"{100 * gap(w, stocks[k])[0]:>+8.3f}%{gap(w, stocks[k])[1]:>+7.1f}{'$' + format(hold, ',.0f'):>15s}{'$' + format(umbrella, ',.0f'):>14s}{switches:>10,d}")
    if args.luck:
        if args.yesterday or wet.sum() < 1000:
            p.error("--luck does not go with --yesterday or with very rare rain")
        if not known.all():
            p.error("--luck needs a station that knows the weather of every trading day")
        real = windows(wet, stocks, years)
        i, middle = real.argmin(), 1966 - 1927
        fake = []
        for shift in range(1, 100):
            other = np.array([fell.get(other_year(int(d), shift), 0.0) for d in days])
            fake.append(windows(other >= args.rain * INCH - 0.6, stocks, years))
        fake = np.array(fake)
        print(f"\nRainy day minus dry day in 1966-1995: {100 * real[middle]:+.3f}%")
        print(f"The weather of other years, {len(fake)} tries: as bad or worse in {(fake[:, middle] <= real[middle]).sum()}")
        print(f"The worst 30 years of all: {1927 + i}-{1956 + i}, {100 * real[i]:+.3f}%")
        print(f"The weather of other years: some 30 years as bad or worse in {(fake.min(1) <= real[i]).sum()} of {len(fake)}")


if __name__ == "__main__":
    main()
