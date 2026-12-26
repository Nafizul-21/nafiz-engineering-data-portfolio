"""Download the public UCI Appliances Energy Prediction dataset.

Run from the project directory:
    python scripts/download_data.py

The raw CSV is saved under data/raw/ and is excluded from Git by .gitignore.
"""
from pathlib import Path

import pandas as pd
from ucimlrepo import fetch_ucirepo

PROJECT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_DIR / "data" / "raw"
OUTPUT_FILE = DATA_DIR / "energydata_complete.csv"

def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if OUTPUT_FILE.exists():
        print(f"Dataset already exists: {OUTPUT_FILE}")
        return

    dataset = fetch_ucirepo(id=374)
    features = dataset.data.features
    target = dataset.data.targets

    if features is None or target is None:
        raise RuntimeError("UCI did not return both feature and target tables.")

    frame = pd.concat([features, target], axis=1)
    required_columns = {"date", "Appliances"}
    missing_columns = required_columns.difference(frame.columns)
    if missing_columns:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing_columns)}")

    frame["date"] = pd.to_datetime(frame["date"], errors="raise")
    frame = frame.sort_values("date").reset_index(drop=True)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(OUTPUT_FILE, index=False)

    print(f"Saved {len(frame):,} rows and {frame.shape[1]} columns to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
