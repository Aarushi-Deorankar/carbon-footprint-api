from pydantic import BaseModel

class ShipmentRequest(BaseModel):
    weight_kg: float
    distance_km: float
    transport_mode: str
