"""Checks every number of the video about Paul, who sold in the crash of 1929.

    python paul.py              # recount everything that is said and shown in the video
    python paul.py --table      # Paul against Wendy in all ten crashes

The prices and the rules are those of test 021: keep the folder 021-five-people next to this one.
"""
import argparse, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "021-five-people"))
try:
    import five
except ModuleNotFoundError as e:
    sys.exit("Install numpy: pip install numpy" if e.name == "numpy" else "The folder 021-five-people must be next to this one.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--table", action="store_true")
    a = p.parse_args()
    m = five.Market()
    crashes = m.crashes()

    def back(who, top, low, **k):
        """Years until all the money is back for the first time."""
        return m.years(top, m.back(top, low, m.paths(top, **k)[who], who)[0])

    wendy = [back("waits", *c) for c in crashes]
    paul = [back("panics", *c) for c in crashes]
    one = [back("panics", *c, wait=1) for c in crashes]
    two = [back("panics", *c, wait=2) for c in crashes]
    if a.table:
        print("Years until the money is back for the first time\n   bought  Wendy waits   Paul, back at the old top   back after 1 year   after 2 years")
        for (top, _), w, x, y, z in zip(crashes, wendy, paul, one, two):
            print(f"{m.days[top]:>9d}{w:>13.1f}{x:>28.1f}{y:>20.1f}{z:>16.1f}")
        return

    top, low = crashes[0]
    money, sold, home = m.panic(top)
    waits = m.paths(top)["waits"][0]
    s = m.stocks
    slower = sum(y > w for y, w in zip(one, wendy))
    ahead = sum(money[i] > waits[i] for i in range(sold - top + 1, home - top)) / (home - sold - 1)
    close = [round((w - y) * 365.25) for (t, _), w, y in zip(crashes, wendy, one) if m.days[t] // 10000 in (2000, 2007)]
    checks = [
        ("He put in $1,000 right at the top", f"{m.days[top]}", m.days[top] == 19290903),
        ("Stocks fall by a quarter, so he sells", f"{m.days[sold]}, {100 * (s[sold] / s[top] - 1):.1f}%", m.days[sold] == 19291028 and s[sold] / s[top] <= .75),
        ("$729 are left", f"${money[sold - top]:.0f}", round(money[sold - top]) == 729),
        ("Then stocks lose another three quarters (78%)", f"{100 * (s[low] / s[sold] - 1):.1f}%", round(100 * (1 - s[low] / s[sold])) == 78),
        ("Wendy's $1,000 are now $162, Paul has $767", f"${waits[low - top]:.0f} and ${money[low - top]:.0f} on {m.days[low]}", (round(waits[low - top]), round(money[low - top])) == (162, 767)),
        ("For years, he looked like a genius", f"richer than Wendy on {100 * ahead:.0f}% of days until he came back", ahead > .5),
        ("He goes back when stocks are at the old top again", f"{m.days[home]}", m.days[home] == 19450103 and s[home] >= s[top]),
        ("Sold at 73% of the old top, bought at 100%", f"{100 * s[sold] / s[top]:.0f}% and {100 * s[home] / s[top]:.0f}%", (round(100 * s[sold] / s[top]), round(100 * s[home] / s[top])) == (73, 100)),
        ("Paul has his money back after 16 years, Wendy after 15", f"{paul[0]:.1f} and {wendy[0]:.1f}", (int(paul[0]), int(wendy[0])) == (16, 15)),
        ("Ten big crashes since 1926", f"{len(crashes)}", len(crashes) == 10),
        ("Paul was later than Wendy 10 times out of 10", f"{sum(x > w for x, w in zip(paul, wendy))}", all(x > w for x, w in zip(paul, wendy))),
        ("Back after one year: he beats Wendy 4 times of 10", f"{sum(y < w for y, w in zip(one, wendy))}", sum(y < w for y, w in zip(one, wendy)) == 4),
        ("... in 2000 and 2007 by only 6 days", f"{close[0]} and {close[1]} days", close == [6, 6]),
        ("Back after one year: slower 6 times out of 10", f"{slower}", slower == 6),
        ("One kept buying: all back in under 4 years", f"{back('keeps on', top, low):.1f}", back("keeps on", top, low) < 4),
        ("One waited almost 26 years (3x, a calculation)", f"{back('borrows', top, low):.1f}", 25.5 < back("borrows", top, low) < 26),
    ]
    for said, counted, good in checks:
        print(f"{'ok   ' if good else 'WRONG'}  {said:<57}{counted}")
    bad = sum(not c[2] for c in checks)
    print(f"\n{len(checks) - bad} of {len(checks)} statements of the video are confirmed.")
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
