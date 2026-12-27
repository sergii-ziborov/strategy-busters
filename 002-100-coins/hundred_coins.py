"""Buy 100 coins for $10 each and wait. When did it work?

    pip install numpy
    python hundred_coins.py                      # every month since 2019, about 2 minutes the first time
    python hundred_coins.py --month 2024-12      # one month, with 1,000 random sets of coins
    python hundred_coins.py --weeks 104          # hold two years instead of one

It downloads weekly prices from Binance Vision (public, no key) into prices.pkl next to this file. Coins that were
removed from the exchange are included. Data: Binance Vision, CC BY-NC-SA 4.0, not for commercial use.
This is research, not investment advice.
"""
import argparse
import datetime as dt
import json
import pickle
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

FILE = Path(__file__).parent / "prices.pkl"
API = "https://data-api.binance.vision/api/v3/"
ARCHIVE = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision?delimiter=/&prefix=data/spot/monthly/klines/&marker="
WEEK, FEE = 7 * 86400000, 0.999  # 0.1 % on each side
NOT_COINS = set("USDC BUSD TUSD USDP PAX USDS USDSB DAI FDUSD UST USTC USD1 USDE XUSD BFUSD RLUSD USDX SUSD AEUR EURI EUR GBP AUD TRY BRL RUB UAH NGN ZAR PAXG XAUT WBTC WBETH BNSOL STETH BETH VAI IDRT BIDR U KGST USDSOLD RWUSD".split())
STOCKS_SINCE = 1780272000000  # 1 June 2026: from this day new names ending in B are tokenised stocks (AAPLB, TSLAB)
ONE_TO_TEN = {"BTCSTUSDT": (2021, 3, 15), "VIDTUSDT": (2022, 11, 7), "STRAXUSDT": (2024, 3, 25)}  # 1 old token became 10 new ones
REAL_CRASHES = {"LUNAUSDT", "LUNCUSDT", "FTTUSDT"}


def get(url):
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research script)"}), timeout=30) as answer:
                return answer.read()
        except urllib.error.HTTPError as error:
            if error.code in (400, 404):
                return None
            time.sleep(3 * (attempt + 1))
        except OSError:
            time.sleep(2 * (attempt + 1))
    raise SystemExit("The server did not answer: " + url[:90])


def is_coin(pair):
    name = pair[:-4]
    return pair.endswith("USDT") and name not in NOT_COINS and (not re.search(r"(UP|DOWN|BULL|BEAR)$", name) or name in ("JUP", "SYRUP", "PUMP"))


def coins_only(data):
    return {p: rows for p, rows in data.items() if is_coin(p) and not (p[:-4].endswith("B") and rows[0][0] >= STOCKS_SINCE)}


def download():
    """Weekly closes and turnover of every USDT pair, also of the pairs that are gone."""
    pairs, marker = {s["symbol"] for s in json.loads(get(API + "exchangeInfo"))["symbols"]}, ""
    while True:
        page = get(ARCHIVE + marker).decode()
        pairs |= set(re.findall(r"<Prefix>data/spot/monthly/klines/([^/<]+)/</Prefix>", page))
        following = re.search(r"<NextMarker>([^<]+)", page)
        if "<IsTruncated>true" not in page or not following:
            break
        marker = following.group(1)
    pairs = sorted(filter(is_coin, pairs))
    print(f"downloading weekly prices of {len(pairs)} coins, one or two minutes", flush=True)
    with ThreadPoolExecutor(16) as pool:
        rows = pool.map(lambda p: json.loads(get(API + f"klines?symbol={urllib.parse.quote(p)}&interval=1w&limit=1000") or "[]"), pairs)
        data = {p: [(k[0], float(k[4]), float(k[7])) for k in r] for p, r in zip(pairs, rows) if r}
    FILE.write_bytes(pickle.dumps(data))
    return data


class Market:
    def __init__(self, data):
        data = coins_only(data)
        self.names = sorted(data)
        self.weeks = np.array(sorted(k[0] for k in data["BTCUSDT"]))
        place = {w: i for i, w in enumerate(self.weeks)}
        self.price = np.full((len(data), len(self.weeks)), np.nan)
        self.turnover = self.price.copy()
        for i, name in enumerate(self.names):
            for week, close, money in data[name]:
                if week in place:
                    self.price[i, place[week]], self.turnover[i, place[week]] = close, money
            if name in ONE_TO_TEN:
                self.price[i, self.weeks < dt.datetime(*ONE_TO_TEN[name], tzinfo=dt.timezone.utc).timestamp() * 1000] *= 0.1
            # A jump of more than 30 times in a week is a token swap, not profit: take it out of the earlier prices.
            k = np.flatnonzero(~np.isnan(self.price[i]))
            jumps = [(b, self.price[i, b] / self.price[i, a]) for a, b in zip(k, k[1:])]
            if name not in REAL_CRASHES and any(q > 30 or q < 1 / 30 for _, q in jumps):
                for b, q in jumps:
                    if q > 8 or q < 1 / 12:
                        self.price[i, :b] *= q
        self.last = self.price.copy()  # coins that are gone keep their last price
        for j in range(1, len(self.weeks)):
            self.last[:, j] = np.where(np.isnan(self.last[:, j]), self.last[:, j - 1], self.last[:, j])
        self.end = len(self.weeks) - (2 if self.weeks[-1] + WEEK > time.time() * 1000 else 1)  # the last closed week
        self.btc = self.names.index("BTCUSDT")

    def first_week(self, year, month):
        """The first weekly close of a month."""
        start = dt.datetime(year, month, 1, tzinfo=dt.timezone.utc).timestamp() * 1000 - 6 * 86400000
        return int(np.searchsorted(self.weeks, start))

    def months(self, since=2019, weeks=0):
        """Year, month and week number of every purchase that already has a result."""
        dates = ((y, m, self.first_week(y, m)) for y in range(since, dt.date.today().year + 1) for m in range(1, 13))
        return [(y, m, j) for y, m, j in dates if j + max(weeks, 1) <= self.end]

    def coins(self, j):
        """Everything that trades, the busiest coins of the last 12 weeks first."""
        window = self.turnover[:, max(0, j - 11) : j + 1]
        alive = np.flatnonzero(~np.isnan(self.price[:, j]) & ((~np.isnan(window)).sum(axis=1) >= 5))
        return alive[np.argsort(-np.nanmedian(window[alive], axis=1))]

    def result(self, j, weeks):
        """What one dollar in every coin became."""
        r = self.last[:, j + weeks] / self.price[:, j] * FEE**2
        crash = np.searchsorted(self.weeks, dt.datetime(2022, 5, 2, tzinfo=dt.timezone.utc).timestamp() * 1000)
        if "LUNAUSDT" in self.names and j < crash <= j + weeks:
            r[self.names.index("LUNAUSDT")] = 0
        return r


def load():
    return Market(pickle.loads(FILE.read_bytes()) if FILE.exists() else download())


def one_month(m, year, month, weeks):
    j = m.first_week(year, month)
    if j + weeks > m.end:
        if m.end <= j:
            raise SystemExit("This month is too new.")
        print(f"\n{weeks} weeks have not passed yet: sold at the last weekly close.")
        weeks = m.end - j
    r, all_coins = m.result(j, weeks), m.coins(j)
    top, rng = all_coins[:100], np.random.default_rng()
    print(f"\n{year}-{month:02}: {len(all_coins)} coins traded, hold {weeks} weeks, $10 in each of {len(top)}")
    print(f"the 100 busiest   $1,000 -> ${1000 * r[top].mean():,.0f}, {int((r[top] > 1).sum())} coins went up")
    if len(all_coins) > 100:
        sets = np.array([r[rng.choice(all_coins, 100, replace=False)].mean() for _ in range(1000)])
        print(f"100 random coins  $1,000 -> ${1000 * np.median(sets):,.0f}, usually ${1000 * np.quantile(sets, 0.05):,.0f} to ${1000 * np.quantile(sets, 0.95):,.0f}, in plus {100 * (sets > 1).mean():.0f}% of 1,000 sets")
    print(f"only bitcoin      $1,000 -> ${1000 * r[m.btc]:,.0f}")
    order = top[np.argsort(-r[top])]
    print("best:  " + ", ".join(f"{m.names[i][:-4]} x{r[i]:.1f}" for i in order[:5]) + "\nworst: " + ", ".join(f"{m.names[i][:-4]} {100 * (r[i] - 1):+.0f}%" for i in order[-5:]))


def every_month(m, weeks):
    rows = []
    for year, month, j in m.months(2019, weeks):
        r, btc = m.result(j, weeks), m.last[m.btc]
        rows.append((year, r[m.coins(j)[:100]].mean(), r[m.btc], 1 - btc[j] / np.nanmax(btc[: j + 1])))
    year, basket, btc, down = map(np.array, zip(*rows))
    print(f"\nHold {weeks} weeks, {len(rows)} start months. $1,000 became (the middle month of the year):")
    for y in sorted(set(year)):
        g = year == y
        print(f"  {y}: 100 coins ${1000 * np.median(basket[g]):7,.0f}   bitcoin ${1000 * np.median(btc[g]):7,.0f}   months in plus {(basket[g] > 1).sum()} of {g.sum()}")
    print(f"all months: in plus {100 * (basket > 1).mean():.0f}%, better than bitcoin {100 * (basket > btc).mean():.0f}%")
    print("When bitcoin on the purchase day was")
    for name, g in (("more than 50% under its record", down > 0.5), ("20% to 50% under", (down >= 0.2) & (down <= 0.5)), ("less than 20% under", down < 0.2)):
        if g.any():
            print(f"  {name:31} in plus {(basket[g] > 1).sum()} of {g.sum()}, better than bitcoin {(basket[g] > btc[g]).sum()}")
    print("Neighbouring months overlap, and there were only two full cycles: this is history, not a law.")


if __name__ == "__main__":
    args = argparse.ArgumentParser(description="100 coins for $10 each. Research, not advice.")
    args.add_argument("--month", help="for example 2024-12")
    args.add_argument("--weeks", type=int, default=52)
    args = args.parse_args()
    market = load()
    if args.month:
        one_month(market, *map(int, args.month.split("-")), args.weeks)
    else:
        every_month(market, args.weeks)
