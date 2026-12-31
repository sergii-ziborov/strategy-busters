"""$100 in a box on 31 December 2025: what is inside a year later? And did last year's "best stocks" lists beat the market?
python year.py | python year.py --lists | python year.py --champions      No installation is needed."""
import csv, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; read = lambda n: list(csv.DictReader(open(HERE / n, encoding="utf8")))
MARKET = 0.0834    # S&P 500 in 2026 with dividends, 31 December 2025 to 30 December 2026
def boxes():
    print("$100 on 31 December 2025, opened on 30 December 2026\n")
    for r in sorted(read("boxes.csv"), key=lambda r: -float(r["price_2026_12_30"]) / float(r["price_2025_12_31"])):
        v = 100 * float(r["price_2026_12_30"]) / float(r["price_2025_12_31"]); print(f"{r['name']:26}{r['kind']:7}${v:5.0f}   {v - 100:+7.1f}%   {'in the video' if r['in_video'] == 'yes' else ''}")
def lists():
    d = {}
    for r in read("lists_2026.csv"): d.setdefault(r["list"], []).append((r["ticker"], float(r["return_2026"])))
    print(f"\n'Best stocks for 2026': the average pick against the S&P 500 ({MARKET:+.1%}, dividends included)\n"); win = 0; tot = []
    for n, p in sorted(d.items(), key=lambda x: -sum(v for _, v in x[1]) / len(x[1])):
        m = sum(v for _, v in p) / len(p); win += m > MARKET; tot.append(m); print(f"{n:22}{m:+7.1%}  {'beat' if m > MARKET else 'lost'}   best {max(p, key=lambda x: x[1])[0]}, worst {min(p, key=lambda x: x[1])[0]}")
    print(f"\nbeat the market: {win} of {len(d)}. $100 split between all lists: ${100 + 100 * sum(tot) / len(tot):.0f}, in the market: ${100 + 100 * MARKET:.0f}"); print("lists with Moderna:", sum(any(t == "MRNA" for t, _ in p) for p in d.values()))
def champions():
    print("\nThe best stock of the S&P 500 in one year, and what it did in the next one\n"); C = read("champions.csv")
    for r in C: a, b = float(r["next_year"]), float(r["market_next_year"]); print(f"{r['year']} {r['champion']:20}{float(r['gain']):+6.0%}   next year {a:+6.0%}   market {b:+5.0%}   {'beat' if a > b else ''}")
    print(f"\nrose again: {sum(float(r['next_year']) > 0 for r in C)} of {len(C)}, beat the market: {sum(float(r['next_year']) > float(r['market_next_year']) for r in C)} of {len(C)}")
if __name__ == "__main__":
    a = sys.argv[1:]; [f() for f, k in ((boxes, ""), (lists, "--lists"), (champions, "--champions")) if not a or k in a]
