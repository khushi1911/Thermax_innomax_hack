import pandas as pd
from pathlib import Path

INPUT = Path("backend/data/industrial_data.csv")
OUTPUT = Path("backend/data/processed_data.csv")

df = pd.read_csv(INPUT)

# Convert timestamp
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Handle missing values
df = df.drop_duplicates()
df = df.dropna()

# Extract time features
df["hour"] = df["timestamp"].dt.hour
df["day"] = df["timestamp"].dt.day
df["month"] = df["timestamp"].dt.month
df["day_of_week"] = df["timestamp"].dt.dayofweek

# Calculate operational indicators
df["fuel_per_steam"] = (
    df["fuel_flow"] / df["steam_flow"].clip(lower=1)
)

df["power_per_steam"] = (
    df["power_kw"] / df["steam_flow"].clip(lower=1)
)

# Simulated environmental risk indicator
df["climate_risk_score"] = (
    0.5 * (df["rainfall"] / 20).clip(0, 1)
    + 0.3 * (df["humidity"] / 100)
    + 0.2 * (df["ambient_temp"] / 50).clip(0, 1)
)

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(OUTPUT, index=False)

print("Preprocessing completed!")
print("Processed shape:", df.shape)
print("Saved to:", OUTPUT)
print(df.head())