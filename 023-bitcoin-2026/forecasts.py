"""Who knew the price of bitcoin at the end of 2026?

    python forecasts.py                 # the table and the verdict
    python forecasts.py --price 60000   # what if bitcoin had ended at another price
    python forecasts.py --near 30       # call it a hit within 30% in place of 20%
"""
import argparse, csv, pathlib

START, HIGH, LOW = 87500, 97900, 40800      # 31 December 2025; highest and lowest price of 2026 (14 January, 5 December), rounded
END = 49300                                 # close of 31 December 2026 (UTC), rounded


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--price", type=float, default=END)
    p.add_argument("--near", type=float, default=20)
    a = p.parse_args()
    if not (0 < a.price < 1e9 and 0 < a.near < 1000):
        p.error("--price must be between 0 and 1e9, --near between 0 and 1000")
    rows = list(csv.DictReader(open(pathlib.Path(__file__).with_name("forecasts.csv"), encoding="utf8")))
    for r in rows:
        r["mid"] = (float(r["low"]) + float(r["high"])) / 2
    miss = lambda x: abs(x / a.price - 1) * 100
    print(f"Bitcoin: ${START:,} on 31 December 2025, ${a.price:,.0f} on 31 December 2026\n\nForecasts for the end of 2026")
    main_list = sorted((r for r in rows if r["list"] == "year_end"), key=lambda r: miss(r["mid"]))
    for r in main_list:
        print(f"  {r['who']:<18}{r['company']:<20}{r['said_on']:<12}${r['mid']:>9,.0f}   {'too high' if r['mid'] > a.price else 'too low'} by {miss(r['mid']):.0f}%{'   HIT' if miss(r['mid']) <= a.near else ''}")
    print(f"  {'Buster':<38}{'':<12}${START:>9,}   off by {miss(START):.0f}%   (he says: nothing changes)")
    n, better = len(main_list), sum(miss(START) < miss(r["mid"]) for r in main_list)
    print(f"\nHits within {a.near:g}%: {sum(miss(r['mid']) <= a.near for r in main_list)} of {n}. Buster was closer than {better} of {n}.")
    print("Verdict:", "BUSTED" if better >= .75 * n else "SURVIVED" if better <= .25 * n else "NOT PROVEN")
    print(f"\nA price some day in 2026. Highest ${HIGH:,}, lowest ${LOW:,}")
    for r in rows:
        if r["list"] in ("up", "down"):
            seen = HIGH >= float(r["low"]) if r["list"] == "up" else LOW <= float(r["high"])
            print(f"  {r['who']:<18}{r['company']:<24}${float(r['low']):>9,.0f}{'' if r['low'] == r['high'] else ' to $' + format(float(r['high']), ',.0f'):<14} {'was reached' if seen else 'never reached'}")
    print(f"\nOne year earlier, for the end of 2025. Real price ${START:,}")
    for r in rows:
        if r["list"] == "year_2025":
            print(f"  {r['who']:<18}{r['company']:<20}{r['said_on']:<12}${r['mid']:>9,.0f}   too high by {100 * (r['mid'] / START - 1):.0f}%")


if __name__ == "__main__":
    main()
