
import pandas as pd
from pathlib import Path

assets = [
    ["Factory A", "Manufacturing Plant", 13.0827, 80.2707, 12, 35, 0.75],
    ["Factory B", "Textile Plant", 13.1150, 80.2900, 8, 42, 0.65],
    ["Factory C", "Food Processing", 13.0500, 80.1800, 18, 20, 0.35],
    ["Factory D", "Chemical Plant", 13.1500, 80.3000, 6, 55, 0.85],
    ["Factory E", "Power Facility", 13.0200, 80.2500, 10, 48, 0.70],
    ["Factory F", "Manufacturing Plant", 13.2000, 80.1500, 25, 15, 0.25],
    ["Substation A", "Substation", 13.0900, 80.2600, 7, 50, 0.80],
    ["Substation B", "Substation", 13.1800, 80.2200, 20, 25, 0.40],
    ["Boiler Unit A", "Boiler", 13.0820, 80.2710, 11, 38, 0.72],
    ["Boiler Unit B", "Boiler", 13.1150, 80.2910, 9, 45, 0.68],
]

df = pd.DataFrame(assets, columns=[
    "asset_name", "asset_type", "latitude", "longitude",
    "elevation_m", "heat_exposure", "coastal_vulnerability"
])

df["flood_risk"] = (1 - df["elevation_m"] / 40).clip(0, 1)
df["climate_risk_score"] = (
    0.4 * df["flood_risk"]
    + 0.3 * df["heat_exposure"] / 100
    + 0.3 * df["coastal_vulnerability"]
)

df["risk_level"] = pd.cut(
    df["climate_risk_score"],
    bins=[-1, 0.35, 0.60, 1],
    labels=["Low", "Medium", "High"]
)

output = Path("backend/data")
output.mkdir(parents=True, exist_ok=True)

df.to_csv(output / "industrial_assets.csv", index=False)

print("Infrastructure dataset created!")
print(df[["asset_name", "asset_type", "climate_risk_score", "risk_level"]])
