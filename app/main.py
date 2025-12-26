from fastapi import FastAPI
from pydantic import BaseModel
import math

app = FastAPI(title="Carbon Footprint API")


# -----------------------------
# Utility: Haversine Distance
# -----------------------------
def haversine_distance(lat1, lon1, lat2, lon2):
    """
    Calculate distance between two lat/lon points in KM
    """
    R = 6371  # Earth radius in KM

    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    c = 2 * math.asin(math.sqrt(a))

    return R * c


# -----------------------------
# Request Model
# -----------------------------
class EstimateRequest(BaseModel):
    weight_kg: float
    transport_mode: str
    origin_lat: float
    origin_lon: float
    destination_lat: float
    destination_lon: float


# -----------------------------
# Emission Factors (kg CO2 per ton-km)
# -----------------------------
EMISSION_FACTORS = {
    "road": 0.1,
    "rail": 0.03,
    "sea": 0.015,
    "air": 0.5
}


# -----------------------------
# API Endpoint
# -----------------------------
@app.post("/estimate")
def estimate_carbon(data: EstimateRequest):
    # Calculate distance
    distance_km = haversine_distance(
        data.origin_lat,
        data.origin_lon,
        data.destination_lat,
        data.destination_lon
    )

    transport = data.transport_mode.lower()

    if transport not in EMISSION_FACTORS:
        return {"error": "Invalid transport mode"}

    emission_factor = EMISSION_FACTORS[transport]

    # Convert kg → tons
    weight_tons = data.weight_kg / 1000

    # Carbon calculation
    carbon_kg = weight_tons * distance_km * emission_factor

    return {
        "distance_km": round(distance_km, 2),
        "estimated_carbon_kg": round(carbon_kg, 4)
    }


# -----------------------------
# Health Check
# -----------------------------
@app.get("/")
def root():
    return {"status": "Carbon Footprint API is running 🚀"}
