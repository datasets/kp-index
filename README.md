The aurora storm of May 2024 was the first geomagnetic storm in more than 20 years to reach the top of the Kp scale (9o, NOAA's extreme G5), and its daily disturbance was the second highest since 1932. The 2010s had just 3 days of severe storms, the fewest of any decade on record. This dataset holds the planetary Kp index, the standard measure of geomagnetic storms used in space-weather and aurora forecasts, every three hours since 1932, with each day's maximum, daily Ap and NOAA storm level, from GFZ Helmholtz Centre for Geosciences.

Updated weekly from GFZ's daily files (see Upkeep).

## What stands out

- **May 2024 ended a 20-year gap.** The last Kp 9o day before 11 May 2024 was 30 October 2003 (storms in 2004 and 2005 peaked at 9-). Its daily Ap of 271 is second only to 13 November 1960 (280).
- **Extreme storms are rare.** 27 days since 1932 reached Kp 9 (NOAA G5); 220 more reached G4 (Kp 8o to 9-).
- **The 2010s were unusually quiet.** Only 3 days had severe or extreme storms, against 23 to 43 in every full decade from the 1940s to the 2000s; the 2020s have had 12 so far.

## Data

### data/kp-daily.csv

One row per UT day from 1 January 1932 (34,686 rows to 18 December 2026): `date`, `kp_max` (the day's highest Kp), `ap_daily` (the daily Ap), `storm_level` (NOAA G1 to G5 for the day's highest Kp, empty below G1) and `definitive`.

### data/kp-3-hourly.csv

One row per three-hour interval (277,488 rows): `time` (start of the interval, UT), `kp`, `ap` and `definitive`.

Kp runs from 0 to 9 in thirds, written as decimals: 4.667 is 5-, 5.000 is 5o and 5.333 is 5+. Storm levels follow NOAA's scale: G1 from Kp 5o, G2 6o, G3 7o, G4 8o and G5 9o (our derivation from `kp_max`). NOAA's scale gives whole Kp values; we start each level at its "o" value, so 5- is not G1 and 8- is not G4, and storm counts here are on the strict side (counting 8- as G4 would give 9 severe days in the 2010s rather than 3, still the fewest of any decade).

## Caveats

- **Recent values are provisional.** Rows with `definitive` false are GFZ nowcasts; GFZ publishes definitive values monthly, usually one to two months behind.
- **Storm days, not storms.** A storm that spans midnight counts on both days.

## Source and licence

Source: Geomagnetic Observatory Niemegk, GFZ Helmholtz Centre for Geosciences, Kp_ap_since_1932.txt and Kp_ap_Ap_SN_F107_since_1932.txt, https://kp.gfz.de/en/data, retrieved 19 December 2026. `archive/sources.json` records the URLs, sizes and sha256 of the files used. The sunspot number and F10.7 radio flux columns in GFZ's daily file are left out (the sunspot number is licensed CC BY-NC).

Licence: CC BY 4.0. Please cite Matzka, J., Stolle, C., Yamazaki, Y., Bronkalla, O. and Morschhauser, A., 2021. The geomagnetic Kp index and derived indices of geomagnetic activity. Space Weather, https://doi.org/10.1029/2020SW002641, and the data publication Matzka, J., Bronkalla, O., Tornow, K., Elger, K. and Stolle, C., 2021. Geomagnetic Kp index. V. 1.0. GFZ Data Services, https://doi.org/10.5880/Kp.0001.

## Upkeep

Living: a GitHub Actions workflow (`.github/workflows/update.yml`) downloads GFZ's files every Monday and rebuilds `data/`. When the data changed and passes the data gate it is committed to main. The figures quoted above change only after a new severe storm; the workflow opens an issue for an agent when a day reaches G4 or higher. The build stops if a header or the column layout changes. To refresh by hand, run `python3 scripts/fetch.py` and `python3 scripts/build.py`.
