"""Download the UCI Appliances Energy Prediction dataset to data/raw/.

Usage: python scripts/download_data.py
"""
from pathlib import Path
import pandas as pd
from ucimlrepo import fetch_ucirepo

PROJECT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_DIR / "data" / "raw"
DATA_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT = DATA_DIR / "energydata_complete.csv"

if OUTPUT.exists():
    print(f"Dataset already exists: {OUTPUT}")
else:
    dataset = fetch_ucirepo(id=374)
    frame = pd.concat([dataset.data.features, dataset.data.targets], axis=1)
    if "date" not in frame.columns or "Appliances" not in frame.columns:
        raise ValueError("The downloaded UCI dataset did not contain expected columns.")
    frame.to_csv(OUTPUT, index=False)
    print(f"Saved {len(frame):,} rows to {OUTPUT}")
