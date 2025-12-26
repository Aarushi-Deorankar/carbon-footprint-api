import pandas as pd

# Load emission factors from CSV
def load_emission_factors():
    return pd.read_csv("app/data/emission_factors.csv")

# Main calculation function
def calculate_carbon(weight_kg, distance_km, transport_mode):
    df = load_emission_factors()

    factor_row = df[df["transport_mode"] == transport_mode]

    if factor_row.empty:
        raise ValueError("Invalid transport mode")

    emission_factor = factor_row["kg_co2_per_ton_km"].values[0]

    # Carbon calculation formula
    carbon_kg = (weight_kg * distance_km * emission_factor) / 1000

    return round(carbon_kg, 4)
