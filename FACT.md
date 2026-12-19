# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, collections
d=list(csv.DictReader(open('data/kp-daily.csv')))
print(collections.Counter(x['storm_level'] for x in d))
g5=[x['date'] for x in d if x['storm_level']=='G5']; print(g5[-3:])
print(sorted(d,key=lambda x:-int(x['ap_daily']))[:2])
dec=collections.Counter(int(x['date'][:4])//10*10 for x in d if x['storm_level'] in ('G4','G5')); print(sorted(dec.items()))
PY
```

Expected: G5 27 days, G4 220; last three G5 days 2003-10-29, 2003-10-30, 2024-05-11. Highest daily Ap 1960-11-13 (280), then 2024-05-11 (271). Severe (G4+) days by decade: 1930s 15 (1932-39), 1940s 40, 1950s 43, 1960s 35, 1970s 23, 1980s 25, 1990s 25, 2000s 26, 2010s 3, 2020s 12 (to 18 Dec 2026). 34,686 daily rows, 277,488 three-hourly rows.
