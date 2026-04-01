from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, validator
import math

app = FastAPI()

class Location(BaseModel):
    # Validating that coordinates actually exist on Earth
    lat: float = Field(..., ge=-90, le=90, description="Latitude between -90 and 90")
    lon: float = Field(..., ge=-180, le=180, description="Longitude between -180 and 180")

class PriorityRequest(BaseModel):
    site_a: Location
    hub_b: Location

def calculate_haversine_miles(lat1, lon1, lat2, lon2):
    """
    Calculates the great-circle distance between two points 
    on the Earth in MILES.
    """
    # Radius of Earth in miles
    R = 3958.8
    
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    
    a = math.sin(dphi / 2)**2 + \
        math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2)**2
    
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def determine_priority(distance: float) -> tuple[float, str]:
    """
    Logic: Prioritize locations in the 'Expansion Zone'.
    """
    if distance < 2.0:
        return 10.0, "Low Priority (Already Covered)"
    elif 2.0 <= distance <= 25.0:
        # High priority for the 'sweet spot' of infrastructure reach
        return 95.5, "Critical Priority (Expansion Zone)"
    elif 25.0 < distance <= 60.0:
        return 60.0, "Medium Priority (Requires Relay)"
    else:
        # Too far for a standard deployment priority without major backbone work
        return 20.0, "Low Priority (Out of Range)"

@app.post("/calculate-priority")
async def get_priority(data: PriorityRequest):
    try:
        # 1. Calculate distance in Miles
        dist_miles = calculate_haversine_miles(
            data.site_a.lat, data.site_a.lon, 
            data.hub_b.lat, data.hub_b.lon
        )
        
        # 2. Apply improved priority logic
        score, status_text = determine_priority(dist_miles)
        
        # 3. Return with 4-decimal precision
        return {
            "distance_miles": round(dist_miles, 4),
            "priority_score": round(score, 4),
            "status": status_text,
            "unit": "miles"
        }
    except Exception as e:
        # 4. Error Handling
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Calculation Error: {str(e)}"
        )