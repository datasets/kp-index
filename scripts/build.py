"""Build data/*.csv from the GFZ files in archive/tmp/ (run scripts/fetch.py first).
    python3 scripts/build.py        (standard library only)

kp-3-hourly.csv: one row per three-hour interval with Kp, ap and GFZ's definitive flag.
kp-daily.csv: one row per UT day with the day's highest Kp, daily Ap, the NOAA storm level of the
highest Kp, and the definitive flag. Kp keeps GFZ's thirds (4.667 is 5-, 5.0 is 5o, 5.333 is 5+).
The sunspot number and F10.7 columns of the daily file are not used (the sunspot number is
CC BY-NC). Stops if a header line or the column layout changes, or a value is missing.
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "archive" / "tmp"
HOURLY_HEAD = "#YYY MM DD hh.h hh._m        days      days_m     Kp   ap D"
DAILY_HEAD = "#YYY MM DD  days  days_m  Bsr dB    Kp1    Kp2    Kp3    Kp4    Kp5    Kp6    Kp7    Kp8  ap1  ap2  ap3  ap4  ap5  ap6  ap7  ap8    Ap  SN F10.7obs F10.7adj D"


def storm(kp):
    """NOAA geomagnetic storm level of a Kp value: G1 from Kp 5o, G2 6o, G3 7o, G4 8o, G5 9o."""
    for level, low in ((5, 9.0), (4, 8.0), (3, 7.0), (2, 6.0), (1, 5.0)):
        if kp >= low:
            return f"G{level}"
    return ""


def rows(name, head):
    lines = (TMP / name).read_text().splitlines()
    if head not in lines:
        raise SystemExit(f"build: {name}: header line changed")
    return [l.split() for l in lines if l.strip() and not l.startswith("#")]


def write(path, header, out):
    with open(ROOT / "data" / path, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(out)
    print(f"data/{path}: {len(out)} rows")


out = []
for r in rows("Kp_ap_since_1932.txt", HOURLY_HEAD):
    if len(r) != 10 or float(r[7]) < 0:
        raise SystemExit(f"build: bad three-hourly row {r}")
    out.append([f"{r[0]}-{r[1]}-{r[2]}T{int(float(r[3])):02d}:00:00Z", f"{float(r[7]):.3f}", int(r[8]), "true" if r[9] != "0" else "false"])
write("kp-3-hourly.csv", ["time", "kp", "ap", "definitive"], out)

out = []
for r in rows("Kp_ap_Ap_SN_F107_since_1932.txt", DAILY_HEAD):
    if len(r) != 28:
        raise SystemExit(f"build: bad daily row {r}")
    kp = [float(x) for x in r[7:15]]
    if min(kp) < 0:
        raise SystemExit(f"build: missing Kp on {r[:3]}")
    top = max(kp)
    out.append([f"{r[0]}-{r[1]}-{r[2]}", f"{top:.3f}", int(r[23]), storm(top), "true" if r[27] != "0" else "false"])
write("kp-daily.csv", ["date", "kp_max", "ap_daily", "storm_level", "definitive"], out)
