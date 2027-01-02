"""Counts the table of test 027. Needs only Python: python check.py [name]  (a name shows all predictions of that person)"""
import csv, math, os, statistics as st, sys
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "calls.csv"), encoding="utf8"))); PRICE = ("up", "down", "fall", "level")
f = lambda r, k: float(r[k])
for r in R:                                                 # count again from the prices, do not trust the columns
    if r["kind"] in PRICE:
        goal = f(r, "target_adjusted"); close = f(r, "close_at_deadline"); e, b = abs(math.log(goal / close)), abs(math.log(f(r, "price_before") / close)); r["e"], r["b"] = e, b
        assert ("expert" if e < b else "buster") == r["closer"], r
        if r["kind"] == "up": assert (f(r, "best_price") >= goal) == (r["in_time"] == "yes"), r
print(f"{'':18}{'all':>5}{'on time':>9}{'late':>6}{'no':>5}   prices: expert closer / Buster closer   typical miss: expert / Buster")
for w in [*dict.fromkeys(r["who"] for r in R), "All"]:
    q = [r for r in R if w in (r["who"], "All")]; p = [r for r in q if r["kind"] in PRICE]; n = [sum(r["in_time"] == k for r in q) for k in ("yes", "late", "no")]; x = sum(r["closer"] == "expert" for r in p)
    print(f"{w:18}{len(q):5}{n[0]:9}{n[1]:6}{n[2]:5}{x:24} / {len(p) - x}{(math.exp(st.median(r['e'] for r in p)) - 1) * 100:31.0f}% / {(math.exp(st.median(r['b'] for r in p)) - 1) * 100:.0f}%")
if len(sys.argv) > 1:
    for r in R:
        if sys.argv[1].lower() in r["who"].lower(): print(f"{r['said_on']}  {r['call'][:62]:64}{r['deadline']}  {r['in_time']:5}{r['reached_on']:12}closer: {r['closer']}")
