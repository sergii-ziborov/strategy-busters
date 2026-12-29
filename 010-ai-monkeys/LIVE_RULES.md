# The live match of 2027: rules

Written before the start. The choice of the AI and the list of all stocks are locked in the file `live_2027.json`. We keep it, and we publish its SHA-256 fingerprint in `live_2027.sha256`. After the end we publish the file: anybody can check that it is the same one. It also holds a random number, so nobody can find the list by trying.

- **Players:** the AI with 20 stocks, 10,000 monkeys with 20 random stocks each from the same list, and one S&P 500 fund (SPY). Everybody has $1,000 on paper. No real money.
- **What the AI knew:** prices until 27 November 2026.
- **Start and end:** the first and the last closing price of 2027 in the SEC files of fails to deliver. These files have a price only for some days. For the start we take the first price within 20 trading days. If there is none, we take the last price before the start. For the end we take the last price of 2027. No changes in between.
- **Vanished companies:** bought - the last price, kept as cash. Bankrupt - zero. Other reasons - the last price.
- **Splits** and large spin-offs are corrected. Dividends are not counted, also not for the fund.
- **Costs:** 0.1% when buying and 0.1% when selling. The fund pays the same.
- **The answer:** "better than a monkey" survives only if the AI is ahead of 95% of the monkeys. It is busted if the AI is ahead of fewer than half. Otherwise it is not proven. "Better than the fund" survives only if the AI ends with more money than the fund. One year cannot prove skill, and we will say so.

## How to check the list

After the end of 2027 the file `live_2027.json` will be in this folder. Download it and count its SHA-256:

- Windows: `certutil -hashfile live_2027.json SHA256`
- Mac: `shasum -a 256 live_2027.json`
- Linux: `sha256sum live_2027.json`

The result must be the same as in `live_2027.sha256`. The fingerprint is also in the description of the video.

If the source stops or changes, we will say it here and use another public source for all players.
