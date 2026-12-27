"""How many Polymarket wallets make money, and do the winners win again?

    python who_wins.py                 # everything, about 25 minutes
    python who_wins.py --pages 50      # a quick try: only the 50,000 busiest wallets, NOT the real answer

No packages needed. It reads the public Polymarket data API slowly (4 requests a second), needs no key,
places no orders and saves no addresses.
"""
import argparse
import datetime as dt
import gzip
import json
import random
import statistics
import time
import urllib.parse
import urllib.request

API = "https://data-api.polymarket.com"
PAUSE = 0.25  # seconds between requests
last_call = 0.0


def get(path, **query):
    """One polite request; waits and tries again when the server is busy."""
    global last_call
    url = f"{API}{path}?{urllib.parse.urlencode(query)}"
    for attempt in range(7):
        time.sleep(max(0.0, last_call + PAUSE - time.time()))
        last_call = time.time()
        try:
            headers = {"User-Agent": "Mozilla/5.0 (research script)", "Accept-Encoding": "gzip"}
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as answer:
                body = answer.read()
                return json.loads(gzip.decompress(body) if answer.headers.get("Content-Encoding") == "gzip" else body)
        except OSError as error:
            if getattr(error, "code", 0) in (400, 404, 422):
                raise
            time.sleep(2 * 2**attempt)
    raise SystemExit(f"The server did not answer: {url[:120]}")


def all_wallets(pages, sample_size, rng):
    """Walks the whole all-time leaderboard, winners and losers. Returns every profit and a random sample of wallets."""
    profits, sample, query, page = [], [], dict(time_period="all", category="overall", sort_by="VOLUME", limit=1000), 0
    while query and page < pages:
        answer = get("/v2/leaderboard", **query)
        for row in answer["data"]:
            profits.append(row["pnl"])
            if len(sample) < sample_size:
                sample.append(row["user_id"])
            elif (place := rng.randrange(len(profits))) < sample_size:
                sample[place] = row["user_id"]
        cursor, page = answer["pagination"]["next_cursor"], page + 1
        query = dict(cursor=cursor) if cursor else None
        if page % 100 == 0:
            print(f"  {len(profits):,} wallets read", flush=True)
    return profits, sample


def two_halves(wallet):
    """Profit in the first and in the second half of the wallet's active months, or None if there are fewer than 4."""
    points = (get("/v2/user-pnl", user=wallet, interval="max", fidelity="1d")["data"] or {}).get("points", [])
    month_end = {}
    for p in points:
        month = dt.datetime.fromtimestamp(p["timestamp"], dt.timezone.utc).strftime("%Y-%m")
        month_end[month] = (p.get("economic_pnl") or 0.0, p.get("trade_count") or 0)
    months, before = [], (0.0, 0)
    for month in sorted(month_end):
        now = month_end[month]
        if now[1] > before[1]:  # it traded in this month
            months.append(now[0] - before[0])
        before = now
    half = len(months) // 2
    return (sum(months[:half]), sum(months[half:])) if len(months) >= 4 else None


if __name__ == "__main__":
    args = argparse.ArgumentParser()
    args.add_argument("--pages", type=int, default=10**9)
    args.add_argument("--sample", type=int, default=1500)
    args = args.parse_args()

    print("Step 1. Reading every wallet")
    profits, sample = all_wallets(args.pages, args.sample, random.Random(1))
    n = len(profits)
    share = lambda test: 100 * sum(map(test, profits)) / n
    print(f"wallets              {n:,}" + ("   (only the busiest ones, NOT the real answer)" if args.pages < 10**9 else ""))
    print(f"made money           {share(lambda x: x > 0):.1f}%")
    print(f"lost money           {share(lambda x: x < 0):.1f}%")
    print(f"made more than $100  {share(lambda x: x > 100):.1f}%")
    print(f"typical result       {statistics.median(profits):+.2f} dollars")

    print(f"Step 2. History of {len(sample):,} random wallets")
    halves = [h for h in map(two_halves, sample) if h]
    print(f"active in 4 or more months: {len(halves)}")
    for name, group in (("won the first half", [b for a, b in halves if a > 0]), ("lost the first half", [b for a, b in halves if a <= 0])):
        if group:
            won = sum(b > 0 for b in group) / len(group)
            print(f"{name:20} {len(group):4} wallets, {100 * won:.0f}% won the second (plus or minus {196 * (won * (1 - won) / len(group)) ** 0.5:.0f})")
