"""What if you copied the 37 winners one minute later?

    pip install numpy
    python copy_winners.py

data/copied_trades.npz: every first trade of a winner in a market and side from 1 October to 14 November 2026.
They were chosen on trades before 1 October. No addresses and no market names. Everything is held until the end.
"""
from pathlib import Path

import numpy as np

D = np.load(Path(__file__).parent / "data" / "copied_trades.npz")
direct = D["direct"]  # True: the winner took an offer. False: the winner's own limit order was filled, no fee
his, later, won, rate = (D[k].astype(float) for k in ("his_price", "later_price", "won", "fee_rate"))
event = D["event"].astype(int)
seen = ~np.isnan(later)  # there was a real trade on the same side from 1 to 61 minutes later


def fee(price):
    return rate * price * (1 - price)


def show(name, profit, price, group):
    """Average profit in cents per share, its error (trades of one event go together) and the result per $100."""
    x, e = profit[group], event[group]
    error = np.sqrt((np.bincount(e, x - x.mean()) ** 2).sum()) / len(x)
    print(f"{name:52} {group.sum():5} trades  {100 * x.mean():+.1f} cents a share (+-{196 * error:.1f}), {100 * x.sum() / price[group].sum():+.1f} dollars per $100")


winner = won - his - fee(his) * direct
copy = won - later - fee(later)
everything = np.ones(len(his), bool)
show("winners, all trades", winner, his, everything)
print("\nThe same trades, when a real later price exists:")
show("  winners", winner, his, seen)
show("  you, one minute later or more", copy, later, seen)
print(f"  the price you pay is higher by {100 * (later - his)[seen].mean():.1f} cents")
for name, group in (("  you, when the winner took an offer", direct), ("  you, when the winner used a limit order", ~direct)):
    show(name, copy, later, seen & group)
print("\nAll trades, if without a later trade you pay more than the winner by:")
for extra in (0.01, 0.02, 0.03):
    price = np.minimum(np.where(seen, later, his + extra), 0.999)
    show(f"  {100 * extra:.0f} cents", won - price - fee(price), price, everything)
