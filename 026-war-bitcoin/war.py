"""Test 026: buy bitcoin on the day a war starts? Needs only Python. Daily prices are downloaded from Coinbase the first time and kept in btc.csv."""
import csv, datetime as dt, json, os, random, statistics as st, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); D = dt.date; DAY = dt.timedelta(1)
FIRST, LAST, GAP, HOLD = D(2015, 7, 20), D(2027, 1, 1), 14, (1, 7, 30, 50, 60, 90)   # 50 days is the main one

def prices():
    f = os.path.join(HERE, "btc.csv")
    if not os.path.exists(f):
        rows, a = {}, FIRST
        while a <= LAST:
            b = min(a + 298 * DAY, LAST)
            url = f"https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=86400&start={a}T00:00:00Z&end={b}T00:00:00Z"
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
                for t, low, high, op, close, _ in json.load(r): rows[dt.datetime.fromtimestamp(t, dt.timezone.utc).date()] = (low, close)
            a = b + DAY; time.sleep(.3)
        with open(f, "w", newline="") as h: w = csv.writer(h); w.writerow(["date", "low", "close"]); w.writerows([d, *rows[d]] for d in sorted(rows))
    return {D.fromisoformat(r["date"]): (float(r["low"]), float(r["close"])) for r in csv.DictReader(open(f))}

P = prices(); close = lambda d: P[d][1]
def ret(d, h): return (close(d + h * DAY) / close(d) - 1) * 100 if d + h * DAY <= LAST else None
def thin(days):
    out = []
    for d in sorted(days):
        if not out or (d - out[-1]).days >= GAP: out.append(d)
    return out

def chance(days, h, runs=20_000, seed=26):
    """share of random sets of days (same number, at least 14 days apart) with a median at least as good"""
    days = [d for d in days if ret(d, h) is not None]; m = st.median(ret(d, h) for d in days); n = len(days); rng = random.Random(seed)
    last = (LAST - h * DAY - FIRST).days; R = [ret(FIRST + i * DAY, h) for i in range(last + 1)]; free = last + 1 - (n - 1) * (GAP - 1); hit = 0
    for _ in range(runs):
        k = sorted(rng.sample(range(free), n)); hit += st.median(R[x + i * (GAP - 1)] for i, x in enumerate(k)) >= m
    return hit / runs

OTHER = {"without 30 August 2026": ("2026-08-30", ""), "with Kabul, 26 February 2026": ("", "2026-02-26"), "Kabul in place of 30 August": ("2026-08-30", "2026-02-26"),
         "without the small US strikes of 2026": ("2026-05-07 2026-06-26 2026-08-30", ""), "without India and Israel's first strike on Iran": ("2019-02-25 2025-05-06 2024-10-25", ""),
         "with all replies, Karabakh, Doha, Iran-Pakistan": ("", "2019-02-27 2025-05-09 2020-09-27 2025-09-09 2024-01-16"), "only from 2022": ("before 2022", "")}

def extras(days):
    """three more looks at 50 days that were not chosen before the count"""
    main = [d for d in days if ret(d, 50) is not None]; n = len(main); up = sum(ret(d, 50) > 0 for d in main); rng = random.Random(26); last = (LAST - 50 * DAY - FIRST).days
    R = [ret(FIRST + i * DAY, 50) for i in range(last + 1)]; free = last + 1 - (n - 1) * (GAP - 1); hit = 0
    for _ in range(20_000): hit += sum(R[x + i * (GAP - 1)] > 0 for i, x in enumerate(sorted(rng.sample(range(free), n)))) >= up
    year = {}
    for i, r in enumerate(R): year.setdefault((FIRST + i * DAY).year, []).append(r)
    better = sum(ret(d, 50) > st.median(year[d.year]) for d in main); m = st.median(ret(d, 50) for d in main); same = [[rng.choice(year[d.year]) for d in main] for _ in range(20_000)]
    print(f"\nrandom sets with {up} or more of {n} higher: {100 * hit / 20_000:.1f}%\nbetter than the typical day of the same year: {better} of {n}")
    print(f"days drawn from the same years: median {st.median(x for s in same for x in s):.1f}%, sets at least as good {100 * sum(st.median(s) >= m for s in same) / 20_000:.0f}%")
    print("\nother lists, 50 days")
    E = [D.fromisoformat(r["date"]) for r in csv.DictReader(open(os.path.join(HERE, "events.csv"), encoding="utf8"))]
    for name, (out, add) in OTHER.items():
        v = [d for d in E if d.year >= 2022] if out.startswith("before") else [d for d in E if str(d) not in out.split()] + [D.fromisoformat(a) for a in add.split()]
        v = [d for d in thin(v) if d < LAST and ret(d, 50) is not None]; r = [ret(d, 50) for d in v]; print(f"  {name:50}{sum(x > 0 for x in r):3} of {len(r)}  median {st.median(r):5.1f}%  random sets at least as good {100 * chance(v, 50, 5_000):.0f}%")

if __name__ == "__main__":
    E = [(D.fromisoformat(r["date"]), r["event"]) for r in csv.DictReader(open(os.path.join(HERE, "events.csv"), encoding="utf8"))]
    E = [e for e in E if e[0] >= FIRST]; main = [d for d in thin(d for d, _ in E) if d < LAST]
    print(f"{'day':11}{'event':52}{'dip 7d':>8}" + "".join(f"{h:>6}d" for h in HOLD))
    for d, n in E:
        lo = min(P[d + i * DAY][0] for i in range(7) if d + i * DAY <= LAST)
        print(f"{d} {n[:50]:52}{(lo / close(d - DAY) - 1) * 100:8.1f}" + "".join(f"{r:7.1f}" if (r := ret(d, h)) is not None else "      -" for h in HOLD) + ("" if d in main else "  *"))
    print("* not in the main count: under 14 days after the one before, or still open\n")
    print("days held   events  median   mean  worst   up | any day: median  mean   up | random sets at least as good")
    for h in HOLD:
        r = [x for d in main if (x := ret(d, h)) is not None]; a = [x for d in P if (x := ret(d, h)) is not None]
        print(f"{h:9}{len(r):9}{st.median(r):8.1f}{st.mean(r):7.1f}{min(r):7.1f}{sum(x > 0 for x in r):3}/{len(r)} |{st.median(a):16.1f}{st.mean(a):6.1f}{100 * sum(x > 0 for x in a) / len(a):4.0f}% |{100 * chance(main, h):10.1f}%")
    extras(main)
