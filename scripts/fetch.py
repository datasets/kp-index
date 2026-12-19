"""Download GFZ Potsdam's Kp index files into archive/tmp/ (git-ignored) and record them in archive/sources.json.
    python3 scripts/fetch.py        (standard library only)

GFZ Helmholtz Centre for Geosciences publishes the planetary Kp index since 1932 as two fixed-width
text files, updated daily: three-hourly Kp and ap (Kp_ap_since_1932.txt) and daily rows with Ap
(Kp_ap_Ap_SN_F107_since_1932.txt). Requests carry an identified User-Agent; no personal details.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
TMP = ARCHIVE / "tmp"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
BASE = "https://kp.gfz.de/app/files/"
NAMES = ("Kp_ap_since_1932.txt", "Kp_ap_Ap_SN_F107_since_1932.txt")

TMP.mkdir(parents=True, exist_ok=True)
files = []
for name in NAMES:
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(BASE + name, headers={"User-Agent": UA}), timeout=120) as r:
                body = r.read()
            break
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {BASE + name}: {e}")
            time.sleep(10 * attempt)
    if b"LICENSE: CC BY 4.0" not in body[:2000]:
        raise SystemExit(f"fetch: {name}: licence line missing or changed")
    (TMP / name).write_bytes(body)
    files.append({"name": name, "url": BASE + name, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()})
    print(f"{name}: {len(body)} bytes")
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "files": files}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
