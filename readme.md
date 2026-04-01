# Scottish Connectivity & Deployment Priority Engine 🏴󠁧󠁢󠁳󠁣󠁴󠁿

## 🎯 Project Overview
This project is a **FastAPI-powered backend** designed to assist in infrastructure planning for underserved communities in Scotland. It calculates the geospatial distance (Haversine) between potential deployment sites and existing network hubs to determine a **Deployment Priority Score**.

The goal is to identify the "Serviceable Gap"—areas that are far enough from a hub to need a new connection, but close enough to be technically viable.

## 🚀 Key Features
* **Geospatial Analysis:** Implements the Haversine formula to calculate "as-the-crow-flies" distance in miles.
* **Intelligent Priority Logic:** Instead of a simple linear scale, the engine uses business-defined "Expansion Zones" to flag critical areas.
* **Data Simulation:** Includes a custom Python engine to generate 500+ mock Scottish coordinates (Postcodes/Lat/Lon) for testing.
* **Robust Validation:** Uses Pydantic for strict coordinate validation (Latitude/Longitude bounds).

## 🛠️ Tech Stack
* **Backend:** Python 3.12+, FastAPI
* **Data Handling:** Pandas, NumPy
* **Validation:** Pydantic v2
* **Deployment:** Uvicorn (ASGI Server)

## 📂 Project Structure
```text
scotland-project/
├── app/
│   ├── main.py          # FastAPI endpoints & logic
│   └── __init__.py
├── data/
│   └── scottish_postcodes.csv
├── scripts/
│   └── generate_scotland.py
├── requirements.txt
└── .gitignore