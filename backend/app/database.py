
import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH = Path("backend/data/thermasense.db")

def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)

def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sensor_readings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        temperature REAL,
        pressure REAL,
        steam_flow REAL,
        fuel_flow REAL,
        power_kw REAL,
        steam_demand REAL,
        energy_consumption REAL,
        anomaly INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS industrial_assets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        asset_name TEXT,
        asset_type TEXT,
        latitude REAL,
        longitude REAL,
        elevation_m REAL,
        heat_exposure REAL,
        coastal_vulnerability REAL,
        flood_risk REAL,
        climate_risk_score REAL,
        risk_level TEXT
    )
    """)

    conn.commit()
    conn.close()

def load_data():
    conn = get_connection()

    sensor_data = pd.read_csv(
        "backend/data/processed_data.csv"
    )

    asset_data = pd.read_csv(
        "backend/data/industrial_assets.csv"
    )

    sensor_columns = [
        "timestamp", "temperature", "pressure",
        "steam_flow", "fuel_flow", "power_kw",
        "steam_demand", "energy_consumption", "anomaly"
    ]

    asset_columns = [
        "asset_name", "asset_type", "latitude",
        "longitude", "elevation_m", "heat_exposure",
        "coastal_vulnerability", "flood_risk",
        "climate_risk_score", "risk_level"
    ]

    sensor_data[sensor_columns].to_sql(
        "sensor_readings", conn,
        if_exists="replace", index=False
    )

    asset_data[asset_columns].to_sql(
        "industrial_assets", conn,
        if_exists="replace", index=False
    )

    conn.close()

    print("Database populated successfully!")

if __name__ == "__main__":
    initialize_database()
    load_data()
