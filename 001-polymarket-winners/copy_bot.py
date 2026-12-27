"""A paper copy bot for Polymarket: what would you get if you copied this wallet?

    python copy_bot.py check 0xWALLET             # the past: its last purchases, copied one minute later
    python copy_bot.py watch 0xWALLET             # live: waits for new purchases and copies them on paper
    python copy_bot.py watch 0xAAA 0xBBB --usd 20 # several wallets, 20 paper dollars each time

PAPER ONLY. The bot has no keys and no wallet, and it cannot place a bet. It only reads public data.
No packages needed. Stop it with Ctrl+C; the next start continues from paper_trades.json.

How it copies: only purchases, only the first one in every market and outcome, and it holds until the market ends.
"check" pays the first real price from 1 to 61 minutes after the wallet. "watch" reads the real order book and pays
what the sellers ask, one minute after the wallet or as soon as it can: the public feed of Polymarket is itself late,
sometimes by minutes, and the bot writes the real delay next to every trade. Fees are subtracted, for the wallet too, although limit orders pay none.
"""
import argparse
import gzip
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

DATA, GAMMA, BOOKS = "https://data-api.polymarket.com", "https://gamma-api.polymarket.com", "https://clob.polymarket.com"
DELAY = 60  # seconds after the wallet
FILE = Path(__file__).parent / "paper_trades.json"
last_call = 0.0


def get(url, **query):
    """One polite request, at most 4 a second; None if the page does not exist."""
    global last_call
    url += "?" + urllib.parse.urlencode(query)
    for attempt in range(6):
        time.sleep(max(0.0, last_call + 0.25 - time.time()))
        last_call = time.time()
        try:
            headers = {"User-Agent": "Mozilla/5.0 (research script)", "Accept-Encoding": "gzip"}
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as answer:
                body = answer.read()
                return json.loads(gzip.decompress(body) if answer.headers.get("Content-Encoding") == "gzip" else body)
        except OSError as error:
            if getattr(error, "code", 0) in (400, 404, 422):
                return None
            time.sleep(2**attempt)
    raise ConnectionError("The server did not answer: " + url[:100])


def purchases(wallet, limit):
    """The newest purchases of a wallet, oldest first."""
    rows = (get(DATA + "/v2/trades", user=wallet, taker_only="false", limit=limit) or {}).get("data", [])
    return sorted((r for r in rows if r["side"] == "BUY" and 0 < r["price"] < 1), key=lambda r: r["timestamp"])


def market(condition):
    """Name, tokens, fee and, if the market has ended, what one share of every token pays."""
    found = get(GAMMA + "/markets", condition_ids=condition) or get(GAMMA + "/markets", condition_ids=condition, closed="true")
    if not found:
        return None
    m = found[0]
    prices = [float(x) for x in json.loads(m.get("outcomePrices") or "[]")]
    ended = bool(m.get("closed")) and len(prices) == 2 and (max(prices) > 0.99 or prices == [0.5, 0.5])
    fee = float((m.get("feeSchedule") or {}).get("rate") or 0) if m.get("feesEnabled") else 0.0
    return dict(name=m["question"], tokens=json.loads(m["clobTokenIds"]), fee=fee, pays=prices if ended else None)


def later_price(trade, tokens, pages=15):
    """The first real price for the same side from 1 to 61 minutes later, or None if nobody traded or the market is too busy."""
    start, rows = trade["timestamp"] + DELAY, []
    query = dict(condition=trade["condition_id"], taker_only="true", limit=1000)
    for _ in range(pages):  # the newest trades come first, so walk back to the moment we need
        answer = get(DATA + "/v2/trades", **query) or dict(data=[], pagination={})
        rows += [r for r in answer["data"] if start <= r["timestamp"] < start + 3600]
        cursor = answer["pagination"].get("next_cursor")
        if not answer["data"] or answer["data"][-1]["timestamp"] < start or not cursor:
            break
        query = dict(condition=trade["condition_id"], taker_only="true", limit=1000, cursor=cursor)
    else:
        return None
    for r in sorted(rows, key=lambda r: r["timestamp"]):
        same = r["token_id"] == trade["token_id"]
        if r["token_id"] in tokens and same == (r["side"] == "BUY"):  # buying this token or selling the opposite one
            return r["price"] if same else 1 - r["price"]
    return None


def ask_price(token, usd):
    """What the sellers ask right now for this many dollars, or None if there is not enough for sale."""
    asks = sorted((float(a["price"]), float(a["size"])) for a in (get(BOOKS + "/book", token_id=token) or {}).get("asks", []))
    left, shares = usd, 0.0
    for price, size in asks:
        spend = min(left, price * size)
        shares, left = shares + spend / price, left - spend
        if left < 1e-9:
            return usd / shares
    return None


def profit(price, pays, fee):
    """Profit of 100 dollars spent at this price, after the fee."""
    return 100 / price * (pays - price - fee * price * (1 - price))


def report(rows):
    """The wallet and its copy on the same trades, for every 100 dollars."""
    if not rows:
        return print("Nothing to compare yet: the copied markets have not ended.")
    his, copy = (sum(r[k] for r in rows) / len(rows) for k in ("his_profit", "copy_profit"))
    rise = 100 * sum(r["copy_price"] - r["his_price"] for r in rows) / len(rows)
    print(f"\nfinished trades compared   {len(rows)}")
    print(f"price when you come        {rise:+.1f} cents against the wallet's price")
    print(f"the wallet, per $100       {his:+.2f} dollars")
    print(f"you, per $100              {copy:+.2f} dollars")
    if len(rows) < 100:
        print("Fewer than 100 trades: this can be pure luck.")


def check(wallet, limit):
    seen, rows, no_price, open_ = set(), [], 0, 0
    for t in purchases(wallet, limit):
        if t["token_id"] in seen:
            continue
        seen.add(t["token_id"])
        m = market(t["condition_id"])
        if not m or t["token_id"] not in m["tokens"] or not m["pays"]:
            open_ += 1
            continue
        price = later_price(t, m["tokens"])
        if price is None or not 0 < price < 1:
            no_price += 1
            continue
        pays = m["pays"][m["tokens"].index(t["token_id"])]
        rows.append(dict(his_price=t["price"], copy_price=price, his_profit=profit(t["price"], pays, m["fee"]), copy_profit=profit(price, pays, m["fee"])))
        print(f"{t['price']:.2f} -> {price:.2f}  {'won ' if pays > 0.5 else 'lost'}  {m['name'][:70]}", flush=True)
    print(f"\nnot counted: {open_} not finished yet, {no_price} without any later price")
    report(rows)


def watch(wallets, usd):
    book = json.loads(FILE.read_text(encoding="utf8")) if FILE.exists() else dict(trades=[])
    trades, started, waiting, looked, checked = book["trades"], time.time(), [], 0.0, 0.0
    known = {(t["wallet"], t["token"]) for t in trades}
    print(f"Watching {len(wallets)} wallet(s) on paper, {usd:g} dollars each time. Ctrl+C stops.", flush=True)
    try:
        while True:
            for wallet in wallets if time.time() - looked > 10 else []:
                looked = time.time()
                for t in purchases(wallet, 100):
                    if t["timestamp"] >= started and (wallet, t["token_id"]) not in known:
                        known.add((wallet, t["token_id"]))
                        waiting.append((wallet, t))
            for wallet, t in [w for w in waiting if time.time() >= w[1]["timestamp"] + DELAY]:
                waiting.remove((wallet, t))
                m, price = market(t["condition_id"]), ask_price(t["token_id"], usd)
                if not m or not price or t["token_id"] not in m["tokens"]:
                    print(f"missed: {t['title'][:60]} (nothing for sale)", flush=True)
                    continue
                late = round(time.time() - t["timestamp"])
                trades.append(dict(wallet=wallet, token=t["token_id"], condition=t["condition_id"], name=m["name"], outcome=t["outcome"], time=t["timestamp"], seconds_late=late, usd=usd, his_price=t["price"], copy_price=round(price, 4), fee=m["fee"], pays=None))
                print(f"copied on paper: {t['outcome']} in {m['name'][:60]}, the wallet paid {t['price']:.2f}, you {price:.2f}, {late} s later", flush=True)
            if time.time() - checked > 300:  # every 5 minutes: which markets have ended?
                checked = time.time()
                for t in trades:
                    m = market(t["condition"]) if t["pays"] is None else None
                    if m and m["pays"]:
                        t["pays"] = m["pays"][m["tokens"].index(t["token"])]
                        print(f"finished: {t['name'][:60]}, {'won' if t['pays'] > 0.5 else 'lost'}", flush=True)
            FILE.write_text(json.dumps(dict(trades=trades), indent=1), encoding="utf8")
            time.sleep(1)
    except KeyboardInterrupt:
        done = [t for t in trades if t["pays"] is not None]
        report([dict(t, his_profit=profit(t["his_price"], t["pays"], t["fee"]), copy_profit=profit(t["copy_price"], t["pays"], t["fee"])) for t in done])


if __name__ == "__main__":
    args = argparse.ArgumentParser(description="Paper copy bot for Polymarket. It cannot place bets.")
    args.add_argument("what", choices=["check", "watch"])
    args.add_argument("wallets", nargs="+", help="address from a public profile, 0x...")
    args.add_argument("--trades", type=int, default=500, help="check: how many last trades to read, up to 1000")
    args.add_argument("--usd", type=float, default=10, help="watch: paper dollars for every trade")
    args = args.parse_args()
    for w in args.wallets:
        if not (w.startswith("0x") and len(w) == 42):
            raise SystemExit(f"This is not a wallet address: {w}")
    wallets = [w.lower() for w in args.wallets]
    if args.what == "watch":
        watch(wallets, args.usd)
    for w in wallets if args.what == "check" else []:
        check(w, min(args.trades, 1000))
