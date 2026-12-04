# Dataset Schema

The main dataset is `data/train-stations.csv`.

| Field | Type | Description |
|---|---:|---|
| `code` | string | Station identifier (`iata`, `uic`, or `national` operator/CRS code). |
| `code_type` | string | Code classification: `iata`, `uic`, or `national`. |
| `name` | string | Official or standardized station name with normalized whitespace. |
| `city` | string | Primary city or municipality served by the station. |
| `country_code` | string | Two-letter ISO 3166-1 alpha-2 country code. |
| `latitude` | number | Decimal latitude. Must be between -90 and 90. |
| `longitude` | number | Decimal longitude. Must be between -180 and 180. |

## Notes

Station identifiers follow the primary ticketing or infrastructure registry for each jurisdiction: 3-letter `iata` codes where air-rail codes exist, 7-digit `uic` codes across continental European networks, and `national` codes (such as Amtrak, VIA Rail, UK National Rail CRS, JR, or Indian Railways codes) elsewhere.
