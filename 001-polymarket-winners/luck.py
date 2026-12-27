"""Skill or luck? The strict test and its coin-flip twin.

    pip install numpy
    python luck.py            # a few seconds
    python luck.py 1000       # more replays

data/active_wallets.npz: 1,832 active wallets, one row per wallet and event, only the profit in dollars.
No addresses and no prices. Active = at least 30 markets, 20 events and 12 days from 15 August to 30 September 2026.
"""
import sys
from pathlib import Path

import numpy as np

D = np.load(Path(__file__).parent / "data" / "active_wallets.npz")
wallet, event = D["wallet"].astype(int), D["event"]
first, second, error = D["first"].astype(float), D["second"].astype(float), D["error"]
n_wallets, n_events = len(error), event.max() + 1


def passed(sign):
    """The strict test. A wallet passes when all four are true:
    1. its profit is at least two standard errors above zero (after prices and fees);
    2. it is still in profit without its single best event;
    3. it made money in the first half of the period;
    4. it made money in the second half too."""
    a, b = first * sign[event], second * sign[event]
    h1, h2 = np.bincount(wallet, a, n_wallets), np.bincount(wallet, b, n_wallets)
    best = np.zeros(n_wallets)
    np.maximum.at(best, wallet, a + b)
    total = h1 + h2
    return (total / error >= 2) & (total - best > 0) & (h1 > 0) & (h2 > 0)


if __name__ == "__main__":
    replays = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    real = passed(np.ones(n_events))
    # Luck: every event keeps its size, but a coin decides whether it was a win or a loss.
    rng = np.random.default_rng(1)
    luck = np.array([passed(rng.choice([-1.0, 1.0], n_events)).sum() for _ in range(replays)])
    print(f"active wallets                {n_wallets:,}")
    print(f"passed the strict test        {real.sum()}")
    print(f"passed by luck, {replays} replays   {luck.mean():.1f} on average, most often {np.percentile(luck, 5):.0f} to {np.percentile(luck, 95):.0f}, at most {luck.max()}")
    print(f"probably real skill           {real.sum() - luck.mean():.0f}, or 1 wallet in {n_wallets / (real.sum() - luck.mean()):.0f}")
    # Four more rounds: 1 October to 14 November in four equal pieces. Empty = no trades in that round.
    rounds = D["later"].astype(float)
    traded = ~np.isnan(rounds)
    total = np.nansum(rounds, axis=1)
    for name, group in (("the ones who passed", real), ("all the others", ~real)):
        seen, every = group & traded.any(axis=1), group & traded.all(axis=1)
        print(f"four rounds later, {name}: {(total[seen] > 0).sum()} of {seen.sum()} in profit ({100 * (total[seen] > 0).mean():.0f}%)")
        print(f"   in profit in every round: {(rounds[every] > 0).all(axis=1).sum()} of the {every.sum()} who traded in all four ({100 * (rounds[every] > 0).all(axis=1).mean():.0f}%)")
