# 017. Does rain in New York move stocks?

<a href="https://www.youtube.com/shorts/swPeOG7D3js"><img src="cover.png" width="270" alt="$1,000 became: 1966 to 1995 umbrella $39,000, stocks $22,000; 1996 to 2026 umbrella $12,000, stocks $22,000"></a>

**Video:** [Does Rain in New York Move Stocks? We Checked 100 Years](https://www.youtube.com/shorts/swPeOG7D3js) (71 seconds). [All tests](../README.md)

## Answer

For thirty years, from 1966 to 1995, US stocks made almost nothing on rainy days in New York. An "umbrella strategy" that left stocks on every rainy day would have turned $1,000 into $39,316, against $21,569 for always in stocks.

**Before 1966 it did not work. Since 1996 it has not worked.** And even the good years are counted with a perfect forecast and no costs. If every switch costs 0.1%, only $2,167 are left.

**"Sell when it rains in New York": busted.**

> This is history, not a forecast and not advice.

## Rain and stocks, 1926 to 2026

One trading day in three is rainy: Central Park had 0.01 inch or more, melted snow included.

| Years | Average rainy day | Average dry day | Always in stocks | Umbrella |
|---|---|---|---|---|
| July 1926 to 1965 | +0.044% | +0.038% | $41,467 | $12,607 |
| **1966 to 1995** | **+0.005%** | **+0.063%** | $21,569 | **$39,316** |
| 1996 to October 2026 | +0.038% | +0.052% | $21,702 | $12,117 |
| All | +0.031% | +0.049% | $19,410,774 | $6,005,848 |

$1,000 at the start of each part. On rainy days the umbrella holds treasury bills. No costs.

## Why it was hard to earn

- **You have to know the rain one day ahead,** before the close of the day before. We gave the umbrella a perfect forecast. If it leaves stocks one trading day after the rain instead, $1,000 from 1966 to 1995 becomes $12,915, less than stocks.
- **It trades all the time:** 2,897 switches from 1966 to 1995, about 97 a year. If every switch costs 0.1%, the $39,316 becomes **$2,167**. If it costs 0.01%, $29,427, still more than stocks.

## Was it luck?

- We put the weather of other years on the same calendar days, 99 times. From 1966 to 1995 none of them looked as bad for stocks as the real rain.
- But we chose these thirty years after we had seen the numbers. If the other weather may choose its own worst thirty years too, 5 of 99 were as bad as the real worst (1968 to 1997). We also looked at other kinds of weather. So luck is possible.
- Rain in Los Angeles and San Francisco showed no clear difference in the same years, as it should be.
- A known paper found a similar thing with clouds: E. M. Saunders, "Stock Prices and Wall Street Weather", American Economic Review, December 1993, for 1927 to 1989 as a whole.
- Most of the gap comes before 1986. From 1986 to 1995 alone it is small (-0.024%) and could be chance.

## Does it depend on details?

Average rainy day minus average dry day.

| Version | 1926 to 1965 | 1966 to 1995 | 1996 to 2026 |
|---|---|---|---|
| **Rain of 0.01 inch or more** | +0.006% | **-0.059%** | -0.014% |
| 0.1 inch or more | -0.011% | -0.065% | +0.026% |
| 0.5 inch or more | +0.005% | -0.097% | +0.045% |
| Snow of 0.1 inch or more | -0.019% | -0.060% | +0.009% |
| Days of 90 F and more | +0.025% | -0.008% | -0.094% |
| Rain in Los Angeles | +0.012% | +0.017% | +0.068% |
| Rain in San Francisco | -0.015% | +0.011% | +0.022% |
| Cloudy days at LaGuardia, 80% or more | | -0.054% | |

Of all these only the numbers for rain and clouds in New York from 1966 to 1995 are more than two standard errors from zero. Snow, heat and clouds are not made by the script here.

We also tried rain during trading hours only, with hourly reports from LaGuardia. Some of its codes for drizzle look wrong. With them the gap from 1966 to 1995 is -0.042%, without them -0.084%. We do not trust either number, so it is not in the table.

**The verdict** was fixed before the money was counted: "survived" if the umbrella has more money than always in stocks in all three parts. "Busted" if it has less over the whole century and also in the last part. Otherwise "not proven".

## What we do not know

- **Why it was there, and why it stopped.** Bad mood on a dark trading floor is a popular idea. Later trading moved to computers all over the world. We did not test this.
- The three parts come from a rough count we made before. So "1966 to 1995" is a find, not a prediction.
- Rain is measured for the whole day, from midnight to midnight. Some of it fell at night. For the years 1944 to 1959 the file says that the day ended at 7 in the morning, but compared with LaGuardia the dates fit as they are.
- No taxes and, in the main numbers, no costs.
- The daily stock file is rounded to 0.01%, so the script makes every month end as in the monthly file. The raw daily file alone gives slightly other dollars.

## Run it

```
pip install numpy
python umbrella.py
python umbrella.py --from 1980 --to 2000
python umbrella.py --rain 0.5
python umbrella.py --cost 0.1
python umbrella.py --station USW00093134
python umbrella.py --yesterday
python umbrella.py --luck
```

`--station` takes the rain of your own city, for example Los Angeles as here. The stocks stay American. Find the number in the [NOAA list of stations](https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-stations.txt). The first run downloads about 20 MB. The script stops at 30 October 2026, as the video does; for newer data change `LAST_DAY` and delete the `data` folder.

## Data

- Rain: [NOAA, Global Historical Climatology Network daily](https://www.ncei.noaa.gov/products/land-based-station/global-historical-climatology-network-daily), station USW00094728, New York Central Park. A public source of the US government. The check of rain in trading hours used the hourly reports of LaGuardia from the [Iowa Environmental Mesonet](https://mesonet.agron.iastate.edu/request/download.phtml).
- [Kenneth R. French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), copyright Eugene F. Fama and Kenneth R. French, made from CRSP. The authors let others use it for statistics, charts and figures, but not redistribute it. So the script downloads the files from their site, and there are no data files here. Please keep it so in your copy.

This is research, not investment advice.
