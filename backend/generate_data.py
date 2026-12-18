
import numpy as np
import pandas as pd
from pathlib import Path

np.random.seed(42)

N = 8760

timestamps = pd.date_range(
    start="2026-01-01",
    periods=N,
    freq="h"
)

hour = timestamps.hour.to_numpy()
day = timestamps.day_of_week.to_numpy()

ambient_temp = (
    28 + 7 * np.sin(2 * np.pi * hour / 24)
    + np.random.normal(0, 2, N)
)

steam_demand = (
    500 + 100 * np.sin(2 * np.pi * hour / 24)
    + 50 * (day < 5)
    + np.random.normal(0, 25, N)
)

steam_demand = np.clip(steam_demand, 250, 850)

temperature = 170 + 0.025 * steam_demand + np.random.normal(0, 3, N)
pressure = 8 + 0.002 * steam_demand + np.random.normal(0, 0.15, N)
steam_flow = steam_demand + np.random.normal(0, 10, N)
fuel_flow = steam_demand * 0.075 + np.random.normal(0, 2, N)
power_kw = 80 + steam_demand * 0.12 + np.random.normal(0, 5, N)

rainfall = np.maximum(0, np.random.exponential(1.5, N))
humidity = np.clip(65 + np.random.normal(0, 12, N), 20, 100)

anomaly = np.zeros(N, dtype=int)
anomaly_indices = np.random.choice(N, size=150, replace=False)

anomaly[anomaly_indices] = 1

fuel_flow[anomaly_indices] *= 1.35
temperature[anomaly_indices] += 15
pressure[anomaly_indices] += 1.5

energy_consumption = (
    fuel_flow * 10
    + power_kw * 0.05
    + np.random.normal(0, 3, N)
)

df = pd.DataFrame({
    "timestamp": timestamps,
    "ambient_temp": ambient_temp,
    "temperature": temperature,
    "pressure": pressure,
    "steam_flow": steam_flow,
    "fuel_flow": fuel_flow,
    "power_kw": power_kw,
    "steam_demand": steam_demand,
    "rainfall": rainfall,
    "humidity": humidity,
    "energy_consumption": energy_consumption,
    "anomaly": anomaly
})

output = Path("backend/data")
output.mkdir(parents=True, exist_ok=True)

df.to_csv(output / "industrial_data.csv", index=False)

print("Dataset generated successfully!")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("Anomalies:", int(df["anomaly"].sum()))
print(df.head())
