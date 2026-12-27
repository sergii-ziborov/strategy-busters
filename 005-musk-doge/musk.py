"""What if you believed Elon Musk about Dogecoin? Every tweet day, against bitcoin.

    pip install numpy
    python musk.py                    # the first run downloads hourly prices, about a minute
    python musk.py --tweet 2021-04-28 # one tweet day: four days to buy, four days to sell

$1,000 on every day when he wrote about Dogecoin. We buy at the first full hour after the tweet, or 30, 365, 730 days later,
and sell 30, 365, 730 days after that, or hold until the last day. This is research, not investment advice.
"""
import argparse
import csv
import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
HOUR, DAY = 3600, 86400
COST = 0.001  # of every purchase and every sale
WAIT = {"at once": 0, "a month later": 30, "a year later": 365, "2 years later": 730}
HOLD = {"a month": 30, "a year": 365, "2 years": 730, "until the end": None}
END = "2026-12-27 14:00"  # the last hour of our test; put a later hour here and delete the folder data to continue it


def stamp(text):
    return int(datetime.strptime(text, "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc).timestamp())


def get(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research script)"})
    return urllib.request.urlopen(request, timeout=60).read()


def hours(symbol, first):
    """Opening price of every hour. An hour without trades gets the price of the next one."""
    file = HERE / "data" / f"{symbol}.npy"
    if not file.exists():
        ask = lambda t: json.loads(get(f"https://data-api.binance.vision/api/v3/klines?symbol={symbol}&interval=1h&limit=1000&startTime={t * 1000}&endTime={(t + 999 * HOUR) * 1000}"))
        with ThreadPoolExecutor(6) as pool:
            rows = [(r[0] // 1000, float(r[1])) for part in pool.map(ask, range(stamp(first), stamp(END) + 1, 1000 * HOUR)) for r in part]
        file.parent.mkdir(exist_ok=True)
        np.save(file, np.array(rows))
    rows = np.load(file)
    return rows[:, 0], rows[:, 1]


class Prices:
    def __init__(self):
        self.end = stamp(END)
        self.table = {"DOGE": hours("DOGEUSDT", "2019-07-05 12:00"), "SHIB": hours("SHIBUSDT", "2021-05-10 11:00"), "BTC": hours("BTCUSDT", "2019-01-01 00:00")}
        file = HERE / "data" / "doge.csv"  # Coin Metrics, only for the tweet of April 2019, before Binance had Dogecoin
        if not file.exists():
            file.write_bytes(get("https://raw.githubusercontent.com/coinmetrics/data/master/csv/doge.csv"))
        with open(file) as f:
            self.early = {r["time"][:10]: float(r["PriceUSD"]) for r in csv.DictReader(f) if r["PriceUSD"]}

    def at(self, coin, t):
        times, price = self.table[coin]
        t = min(t, self.end)
        if t < times[0]:
            return self.early[datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%d")] if coin == "DOGE" else None
        return price[min(np.searchsorted(times, t), len(price) - 1)]

    def result(self, coin, tweet, wait, hold):
        """What $1,000 became. None if the time is not over yet."""
        buy = tweet + wait * DAY
        sell = self.end if hold is None else buy + hold * DAY
        if buy >= self.end or sell > self.end or not self.at(coin, buy):
            return None
        return 1000 * (1 - COST) ** 2 * self.at(coin, sell) / self.at(coin, buy)


def tweets(coin):
    """The first tweet of every day."""
    first = {}
    with open(HERE / "tweets.csv", encoding="utf8") as f:
        for r in csv.DictReader(f):
            if r["coin"] == coin:
                first.setdefault(r["time"][:10], stamp(r["time"]))
    return first


def table(prices, coin, days):
    print(f"\n{coin}, {len(days)} tweet days. The middle result of $1,000, in brackets bitcoin at the same hours")
    print(f"{'':16}" + "".join(f"{'sell: ' + h:>22}" for h in HOLD))
    for name, wait in WAIT.items():
        cells = []
        for hold in HOLD.values():
            both = [(prices.result(coin, t, wait, hold), prices.result("BTC", t, wait, hold)) for t in days.values()]
            both = np.array([b for b in both if None not in b])
            cells.append(f"{np.median(both[:, 0]):,.0f} ({np.median(both[:, 1]):,.0f})" if len(both) else "-")
        print(f"{'buy ' + name:16}" + "".join(f"{c:>22}" for c in cells))


def main():
    args = argparse.ArgumentParser(description="Believe the tweets. Research, not advice.")
    args.add_argument("--tweet", help="one tweet day, for example 2020-12-20")
    args = args.parse_args()
    prices = Prices()
    doge, shib = tweets("DOGE"), tweets("SHIB")
    if args.tweet:
        for coin, days in (("DOGE", doge), ("SHIB", shib)):
            if args.tweet in days:
                table(prices, coin, {args.tweet: days[args.tweet]})
        return
    table(prices, "DOGE", doge)
    table(prices, "SHIB", shib)
    print("\nBuy at once and hold until the end, by the year of the tweet")
    for year in sorted({d[:4] for d in doge}):
        both = np.array([(prices.result("DOGE", t, 0, None), prices.result("BTC", t, 0, None)) for d, t in doge.items() if d[:4] == year])
        print(f"{year}: {len(both):2} days, Dogecoin {np.median(both[:, 0]):8,.0f}, bitcoin {np.median(both[:, 1]):6,.0f}, Dogecoin was better {(both[:, 0] > both[:, 1]).sum()} times")


if __name__ == "__main__":
    main()
