"""Which coins did known crypto accounts call before every month? Makes data/tweeted_coins.csv.

    pip install numpy pyarrow
    python tweets_to_coins.py

You do not need to run it: the result is already in data/. It downloads two open archives of tweets (28 MB) into raw/:
  A. K. Jahanbin, F. Rahmanian, M. A. Zare Chahooki, "Database of influencers' tweets in cryptocurrency (2021-2023)",
     Mendeley Data, doi 10.17632/8fbdhh72gs, CC BY 4.0
  B. Stephan Akkerman, "Financial Tweets - Cryptocurrency", Hugging Face, MIT

A tweet counts when it names a coin and has a word of growth and no word of falling. The file keeps only the coin and the
number of accounts: no names and no texts, because we test the idea, not people.
"""
import collections
import csv
import datetime as dt
import re
import urllib.request
from pathlib import Path

from hundred_coins import WEEK, load

HERE = Path(__file__).parent
FILES = {
    "A.csv": "https://data.mendeley.com/public-files/datasets/8fbdhh72gs/files/159e4f05-0903-45c1-b12e-e4038805bd97/file_downloaded",
    "B.parquet": "https://huggingface.co/datasets/StephanAkkerman/financial-tweets-crypto/resolve/main/data/train.parquet",
}
DAY = 86400000
UP = (
    r"bull(?:ish)?|longs?|longed|longing|buy(?:ing)?|bought|bid(?:ding|s)?|accumulat\w+|moon(?:ing)?|pump(?:ing|s)?|break(?:ing)? ?out|breakouts?|"
    r"undervalued|gems?|\d{1,4}x|x\d{1,4}|ath|all[- ]time high|new highs?|higher|going up|rall(?:y|ies|ying)|parabolic|upside|targets?|"
    r"outperform\w*|explod\w+|load(?:ed|ing) up|hodl\w*|conviction|next leg|send it|altseason"
)
DOWN = (
    r"bear(?:ish)?|shorts?|shorted|shorting|sell(?:ing)?|sold|dump(?:ing|s|ed)?|scams?|rug(?:ged|s)?|crash\w*|ponzi|hack(?:ed)?|exploit\w*|lower|"
    r"downside|bankrupt\w*"
)
GROWTH = re.compile(rf"(?<![\w$#])(?:{UP})(?!\w)|[\U0001F680\U0001F4C8]", re.I)  # also the rocket and the rising chart
FALLING = re.compile(rf"(?<![\w$#])(?:{DOWN})(?!\w)|\U0001F4C9", re.I)
NAMES = dict(
    ethereum="ETH", solana="SOL", cardano="ADA", polkadot="DOT", dogecoin="DOGE", ripple="XRP", litecoin="LTC", chainlink="LINK",
    avalanche="AVAX", polygon="MATIC", cosmos="ATOM", uniswap="UNI", stellar="XLM", tron="TRX", monero="XMR", vechain="VET", filecoin="FIL",
    algorand="ALGO", fantom="FTM", hedera="HBAR", tezos="XTZ", aave="AAVE", decentraland="MANA", sandbox="SAND", injective="INJ",
    arbitrum="ARB", optimism="OP", aptos="APT", kusama="KSM", zilliqa="ZIL", harmony="ONE", elrond="EGLD", multiversx="EGLD", thorchain="RUNE",
    pancakeswap="CAKE", sushiswap="SUSHI", binancecoin="BNB", shibainu="SHIB", celestia="TIA", bittensor="TAO", toncoin="TON",
    ethereumclassic="ETC", bitcoincash="BCH", theta="THETA", iota="IOTA", kava="KAVA", helium="HNT", arweave="AR", terra="LUNA", axie="AXS",
    gala="GALA", enjin="ENJ", chiliz="CHZ", loopring="LRC", dydx="DYDX", curve="CRV", maker="MKR", compound="COMP", synthetix="SNX",
    yearn="YFI", stacks="STX", oasis="ROSE", flow="FLOW", immutable="IMX", lido="LDO", kaspa="KAS", worldcoin="WLD", ondo="ONDO",
    jupiter="JUP", pepe="PEPE", bonk="BONK", dogwifhat="WIF", floki="FLOKI", starknet="STRK", ethena="ENA", pendle="PENDLE",
)
SAFE = set(  # names that are not ordinary words and count without a # or $
    "aave algorand aptos arbitrum arweave bittensor cardano chainlink chiliz decentraland dogecoin dogwifhat elrond ethereum filecoin hedera "
    "injective kaspa kusama litecoin loopring monero multiversx pancakeswap pendle polkadot ripple solana sushiswap synthetix tezos thorchain "
    "toncoin uniswap vechain worldcoin zilliqa".split()
)
WORDS = set(  # a bare hashtag with such a word is not taken for a coin, $ONE is
    "ONE WIN GAS ME AI FOR ACE HIGH FUN SUN KEY LIT MASK NFT DATA REAL PEOPLE VIDEO PROM BOND SUPER COS CITY TRUMP PUMP MOVE HOT TIME ID NOT ACT "
    "NEO GALA IO SAGA DEGO STEEM BLUR PORTAL MAGIC EDU GAME COOKIE BANANA ALT ARK FIO FLOW POND FARM FIRO RARE POLY DOCK MOB QUICK FORTH RAD CLV "
    "BIO USUAL LAYER SIGN HOME SPELL BEL".split()
)


def found(text, known):
    """Coins of a tweet: $SOL, #SOL, #solana or Solana."""
    coins = {x.upper() for x in re.findall(r"(?<![\w$])\$([A-Za-z][A-Za-z0-9]{1,9})\b", text)}
    for tag in re.findall(r"#(\w{2,20})", text):
        if tag.lower() in NAMES:
            coins.add(NAMES[tag.lower()])
        elif tag.upper() not in WORDS:
            coins.add(tag.upper())
    plain = re.sub(r"https?://\S+|@\w+", " ", text.lower())
    coins |= {NAMES[w] for w in re.findall(r"[a-z]{4,}", plain) if w in SAFE}
    return coins & known


def read(name):
    """Time, account and text of every tweet. The archive A has no accounts in its readable file."""
    if name == "A":
        for r in csv.DictReader(open(HERE / "raw/A.csv", encoding="utf8", errors="replace")):
            day = dt.datetime.strptime(r["created_at"].split(" ")[0], "%m/%d/%Y").replace(tzinfo=dt.timezone.utc)
            yield int(day.timestamp() * 1000) + DAY - 1, None, r["full_text"]
        return
    import pyarrow as pa
    import pyarrow.compute as pc
    import pyarrow.parquet as pq

    t = pq.read_table(HERE / "raw/B.parquet", columns=["created_at", "first_posted_at", "user_name", "text"])
    ms = lambda c: pc.cast(pc.cast(t[c], pa.timestamp("ms")), pa.int64()).to_pylist()
    for sent, seen, who, text in zip(ms("created_at"), ms("first_posted_at"), t["user_name"].to_pylist(), t["text"].to_pylist()):
        if text:  # an old call can be repeated after it worked, so the time is when the tweet really appeared in the feed
            yield max(sent, seen or sent), who, text


def main():
    (HERE / "raw").mkdir(exist_ok=True)
    for name, url in FILES.items():
        if not (HERE / "raw" / name).exists():
            print("downloading", name, flush=True)
            request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research script)"})
            (HERE / "raw" / name).write_bytes(urllib.request.urlopen(request, timeout=120).read())
    market = load()
    known, rows = {n[:-4] for n in market.names} - {"BTC"}, []
    for archive in "AB":
        seen, calls = set(), []
        for time, who, text in read(archive):
            if (who, text[:200]) not in seen:
                seen.add((who, text[:200]))
                coins = found(text, known)
                if coins and GROWTH.search(text) and not FALLING.search(text):
                    calls.append((time, who if who is not None else time // DAY, coins))
        for year, month, j in market.months(2021):
            close, voices, tweets = int(market.weeks[j]) + WEEK, collections.defaultdict(set), collections.Counter()
            for time, who, coins in calls:
                if close - 30 * DAY <= time < close:
                    for c in coins:
                        voices[c].add(who)
                        tweets[c] += 1
            trading = {market.names[i][:-4] for i in market.coins(j)}
            for c in sorted(tweets, key=lambda c: (-len(voices[c]), -tweets[c], c)):
                if c in trading:
                    rows.append((f"{year}-{month:02}", archive, c, len(voices[c]), tweets[c]))
        print(archive, len(calls), "tweets call a coin")
    with open(HERE / "data/tweeted_coins.csv", "w", newline="") as f:
        csv.writer(f).writerows([("month", "archive", "coin", "accounts", "tweets"), *rows])
    print("saved", len(rows), "rows")


if __name__ == "__main__":
    main()
