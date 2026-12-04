#!/usr/bin/env python3
"""Export data/train-stations.csv to JSON, DAT, and TXT formats."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "train-stations.csv"
JSON_PATH = ROOT / "data" / "train-stations.json"
DAT_PATH = ROOT / "data" / "train-stations.dat"
TXT_PATH = ROOT / "data" / "train-station-names.txt"


def main() -> None:
    with CSV_PATH.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        fieldnames = reader.fieldnames or []
        rows = list(reader)

    json_rows = []
    for row in rows:
        item = dict(row)
        item["latitude"] = float(item["latitude"])
        item["longitude"] = float(item["longitude"])
        json_rows.append(item)

    JSON_PATH.write_text(json.dumps(json_rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    with DAT_PATH.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="|", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    TXT_PATH.write_text("\n".join(row["name"] for row in rows) + "\n", encoding="utf-8")
    print(f"Exported {len(rows)} records to JSON, DAT, and TXT.")


if __name__ == "__main__":
    main()
