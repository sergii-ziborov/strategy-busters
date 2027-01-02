"""Who will know the price of bitcoin at the end of 2027? The envelope of 1 January 2027.

    python forecasts.py                                # what is inside
    python forecasts.py --price 60000                  # who wins if bitcoin ends 2027 at this price
"""
import argparse, csv, pathlib

START = 49300                               # close of 31 December 2026 (UTC), rounded: Buster's forecast


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--price", type=float, help="price at the end of 2027")
    a = p.parse_args()
    if a.price is not None and not 0 < a.price < 1e9:
        p.error("--price must be between 0 and 1e9")
    rows = list(csv.DictReader(open(pathlib.Path(__file__).with_name("forecasts.csv"), encoding="utf8")))
    span = lambda r: f"${float(r['low']):,.0f}" + ("" if r["low"] == r["high"] else f" to ${float(r['high']):,.0f}")
    main_list = [dict(r, mid=(float(r["low"]) + float(r["high"])) / 2) for r in rows if r["list"] == "year_end"]
    main_list.append(dict(who="Buster", company="nothing will change", mid=START, low=START, high=START, horizon="end of 2027"))
    main_list.sort(key=lambda r: abs(r["mid"] / a.price - 1) if a.price else -r["mid"])
    print("Forecasts for the end of 2027" + (f", if the price is ${a.price:,.0f}. The closest is first" if a.price else ""))
    for r in main_list:
        miss = f"  off by {abs(r['mid'] / a.price - 1) * 100:.0f}%" if a.price else ""
        print(f"  {r['who']:<21}{r['company']:<21}{span(r):<20}{r['horizon']:<13}{miss}")
    for name, key in (("A price to be reached", "reach"), ("A range or a path for the year", "range")):
        print("\n" + name)
        for r in rows:
            if r["list"] == key:
                print(f"  {r['who']:<21}{r['company']:<23}{span(r):<20}{r['horizon']}")


if __name__ == "__main__":
    main()
