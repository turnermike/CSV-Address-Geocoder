# CSV Geocoding Script

`geocode.py` fills latitude and longitude columns in a CSV using street addresses.

## Requirements

- Python 3.7+
- `pandas`
- `requests`

Install the dependencies with:

```bash
python3 -m pip install pandas requests
```

## Configuration

Edit the variables at the top of `geocode.py`:

1. Set `INPUT_CSV` to the name of your input file, for example `"my-addresses.csv"`.
2. Set `OUTPUT_CSV` to the name you want for the geocoded file, for example `"my-addresses-geocoded.csv"`.
3. Set `USER_AGENT` to an app name and a real contact email, for example `"my-app/1.0 (you@example.com)"`. Nominatim uses this to identify your requests.

Keep each value wrapped in double quotes.

## Usage

1. Put the script in the same folder as your input CSV.
2. Complete the [Configuration](#configuration) steps above.
3. Run the script:

   ```bash
   python3 geocode.py
   ```

Run it with `python3 geocode.py`, not `./geocode.py`, unless you have made it executable with `chmod +x`. Otherwise, Bash may try to interpret the Python code as shell commands.

## Input

Keep your CSV files out of version control. The included `.gitignore` excludes `*.csv` so addresses are not committed by accident.

The CSV must have an `address` column. The script creates `lat` and `lng` columns if they do not exist, or overwrites them if they do.

## Output

The script writes `OUTPUT_CSV` (default: `thunder-bay-geocoded.csv`) to the same folder. It does not modify the input file.

## Notes

- The script uses Nominatim (OpenStreetMap), which does not require an API key.
- Nominatim's usage policy limits requests to approximately one per second. The script waits 1.1 seconds between calls; do not remove this delay when using the public server. For 7 rows, processing takes approximately 8 seconds.
- Set a valid contact email in the User-Agent in `geocode.py`. Nominatim may block requests with fake or generic agents.
- Suite numbers (such as `#302`, `unit 402`, or `Suite 400`) may geocode to the street centroid rather than the exact unit. Spot-check those pins against Google Maps.
- Failed lookups leave `lat` and `lng` blank and are counted at the end.
