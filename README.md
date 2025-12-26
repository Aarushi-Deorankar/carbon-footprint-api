# 🌱 Carbon Footprint API

A REST API that estimates the carbon footprint of shipping a product based on
weight, distance, and transport mode. Designed as a plug-in service for
e-commerce platforms.

---

## 🚀 Features
- Carbon emission estimation for shipments
- Supports road, air, and sea transport
- Distance input or auto-calculation via coordinates
- Clean REST API using FastAPI

---

## 🛠 Tech Stack
- Python
- FastAPI
- Pandas
- REST APIs

---

## 📦 API Usage

### POST /estimate

#### Example Request
```json
{
  "weight_kg": 2,
  "distance_km": 500,
  "transport_mode": "road"
}
