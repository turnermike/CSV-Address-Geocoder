#!/usr/bin/env python3

import pandas as pd, requests, time

INPUT_CSV  = "your-file.csv"
OUTPUT_CSV = "your-file-geocoded.csv"
USER_AGENT = "hiv-service-map/1.0 (your@email.com)"   # <-- change this

df = pd.read_csv(INPUT_CSV, dtype=str)

def geocode(addr):
    """Return (lat, lng) floats for an address string, or (None, None)."""
    r = requests.get(
        "https://nominatim.openstreetmap.org/search",
        params={"q": addr, "format": "json", "limit": 1, "countrycodes": "ca"},
        headers={"User-Agent": USER_AGENT},
        timeout=15,
    )
    j = r.json()
    return (float(j[0]["lat"]), float(j[0]["lon"])) if j else (None, None)

total = len(df)
failed = 0

for n, (i, addr) in enumerate(df["address"].items(), start=1):
    lat, lng = geocode(addr)
    df.at[i, "lat"], df.at[i, "lng"] = lat, lng

    status = "OK" if lat is not None else "FAILED"
    if lat is None:
        failed += 1

    coords = f"{lat:.4f}, {lng:.4f}" if lat is not None else "-"
    print(f"[{n}/{total}] {status:<6} {coords:<20} {addr}")

    time.sleep(1.1)

print(f"\nDone. {total - failed}/{total} geocoded, {failed} failed.")
df.to_csv(OUTPUT_CSV, index=False)