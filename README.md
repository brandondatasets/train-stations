# Train Stations Dataset

[![Support Open Work](https://img.shields.io/badge/Support-Open%20Work-0A0A0A?style=flat&logo=github)](https://github.com/brandonhimpfen/support) 
[![GitHub Sponsor](https://srv-cdn.himpfen.io/badges/github/github-flat.svg)](https://github.com/sponsors/brandonhimpfen) 
[![Buy Me a Coffee](https://srv-cdn.himpfen.io/badges/buymeacoffee/buymeacoffee-flat.svg)](https://buymeacoffee.com/brandonhimpfen) 
[![Ko-Fi](https://srv-cdn.himpfen.io/badges/kofi/kofi-flat.svg)](https://ko-fi.com/brandonhimpfen) 
[![PayPal](https://srv-cdn.himpfen.io/badges/paypal/paypal-flat.svg)](https://paypal.me/brandonhimpfen)

A cleaned, structured, open dataset of major passenger train stations worldwide with station codes, names, municipalities, country codes, and geographic coordinates.

## Dataset Files

| File | Description |
|---|---|
| `data/train-stations.csv` | Main dataset in CSV format. |
| `data/train-stations.json` | JSON export for applications and APIs. |
| `data/train-station-names.txt` | Plain-text list of train station names. |
| `data/train-stations.dat` | Pipe-delimited data export. |
| `data/stats.json` | Basic dataset summary statistics. |

## Fields

| Field | Description |
|---|---|
| `code` | Station identifier (`iata`, `uic`, or `national` operator/CRS code). |
| `code_type` | Code category: `iata`, `uic`, or `national`. |
| `name` | Train station name. |
| `city` | Primary city or municipality served. |
| `country_code` | Two-letter ISO 3166-1 alpha-2 country code. |
| `latitude` | Decimal latitude. |
| `longitude` | Decimal longitude. |

## Current Size

This release contains **475 train station records** across **57 countries**.

## Example

```csv
code,code_type,name,city,country_code,latitude,longitude
TRTO,national,Toronto Union Station,Toronto,CA,43.6453,-79.3806
XPG,iata,Paris Gare du Nord,Paris,FR,48.8809,2.3553
NYP,national,New York Penn Station,New York,US,40.7506,-73.9935
TYO,national,Tokyo Station,Tokyo,JP,35.6812,139.7671
```

## Validation

Run the validation script before publishing changes:

```bash
python scripts/validate.py
```

The script checks required headers, coordinates, blank values, code formatting, country codes, and leading or trailing whitespace in names and cities.

## Recommended Future Improvements

Future releases could add rail operator names, high-speed rail line flags, platform counts, elevation, timezone identifiers, and full regional coverage for commuter and suburban rail stops.

## Citation

Citation metadata is available in `CITATION.cff`.

## License

This project is licensed under the MIT License.
