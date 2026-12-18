
import pandas as pd
from pathlib import Path

DATA = Path("backend/data")

files = {
    "industrial_data.csv": [
        "timestamp", "temperature", "pressure",
        "steam_flow", "fuel_flow", "power_kw"
    ],
    "processed_data.csv": [
        "temperature", "pressure", "steam_flow",
        "fuel_flow", "energy_consumption",
        "fuel_per_steam", "climate_risk_score"
    ],
    "industrial_assets.csv": [
        "asset_name", "asset_type", "latitude",
        "longitude", "climate_risk_score", "risk_level"
    ]
}

for filename, columns in files.items():
    path = DATA / filename

    if not path.exists():
        raise FileNotFoundError(f"Missing file: {filename}")

    df = pd.read_csv(path)

    missing_columns = set(columns) - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"{filename} missing columns: {missing_columns}"
        )

    print(f"\n{filename}")
    print("Rows:", len(df))
    print("Missing values:", int(df.isnull().sum().sum()))
    print("Duplicate rows:", int(df.duplicated().sum()))

    assert len(df) > 0
    assert df.isnull().sum().sum() == 0

print("\nAll datasets passed validation!")
