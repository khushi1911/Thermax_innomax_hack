import pandas as pd

df = pd.read_csv("backend/data/processed_data.csv")

FUEL_COST_PER_UNIT = 75
CO2_FACTOR = 2.68

df["fuel_cost"] = df["fuel_flow"] * FUEL_COST_PER_UNIT

df["co2_emissions"] = df["fuel_flow"] * CO2_FACTOR

total_energy = df["energy_consumption"].sum()
total_fuel = df["fuel_flow"].sum()

print("\nTHERMASENSE AI - ENERGY ANALYTICS")
print("--------------------------------")
print("Total energy consumption:", round(total_energy, 2))
print("Total fuel consumption:", round(total_fuel, 2))
print("Estimated fuel cost:", round(df["fuel_cost"].sum(), 2))
print("Estimated CO2 emissions:", round(df["co2_emissions"].sum(), 2))
print("Average energy consumption:", round(df["energy_consumption"].mean(), 2))

df.to_csv("backend/data/analytics_data.csv", index=False)

print("\nAnalytics generated successfully!")