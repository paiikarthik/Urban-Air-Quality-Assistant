"""
Route Engine - Google Maps Clean-Air & Alternate Route Navigator
Calculates direct exposure differences between high-chokepoint highway routes
and clean-air transit/corridor alternatives.
"""
import urllib.parse

def generate_google_maps_url(origin: str, destination: str, travel_mode: str = "transit") -> str:
    """
    Generate an official Google Maps universal navigation link.
    Valid travel modes: 'transit', 'driving', 'bicycling', 'walking'
    """
    clean_origin = origin.strip() or "Anand Vihar, Delhi"
    clean_dest = destination.strip() or "Connaught Place, New Delhi"
    valid_mode = travel_mode.lower() if travel_mode.lower() in ["transit", "driving", "bicycling", "walking"] else "transit"
    
    params = {
        "api": "1",
        "origin": clean_origin,
        "destination": clean_dest,
        "travelmode": valid_mode
    }
    return f"https://www.google.com/maps/dir/?{urllib.parse.urlencode(params)}"

def generate_google_maps_embed_url(origin: str, destination: str, travel_mode: str = "transit") -> str:
    """
    Generate an embedded Google Maps iframe URL without requiring an API key.
    dirflg: 'r' for transit, 'd' for driving, 'b' for bicycling, 'w' for walking
    """
    clean_origin = origin.strip() or "Anand Vihar, Delhi"
    clean_dest = destination.strip() or "Connaught Place, New Delhi"
    
    dirflg_map = {
        "transit": "r",
        "driving": "d",
        "bicycling": "b",
        "walking": "w"
    }
    dirflg = dirflg_map.get(travel_mode.lower(), "r")
    
    params = {
        "saddr": clean_origin,
        "daddr": clean_dest,
        "dirflg": dirflg,
        "output": "embed"
    }
    return f"https://maps.google.com/maps?{urllib.parse.urlencode(params)}"

def compare_route_exposure(ambient_pm25: float, distance_km: float = 16.0, travel_mode: str = "transit") -> dict:
    """
    Compare Highway Chokepoint (Route A) vs Recommended Clean Corridor (Route B).
    """
    # Route A: Highway/Ring road chokepoint trapped in diesel queues
    # Multiplier: 2.8x ambient roadside, avg speed 22 km/h
    hrs_a = distance_km / 22.0
    dose_a = round(ambient_pm25 * 2.8 * hrs_a * 1.15 * 0.85)
    
    # Route B: Metro or green corridor
    # Multiplier: 0.6x ambient, avg speed 28 km/h, filtered coach
    hrs_b = distance_km / 28.0
    protection = 0.40 if travel_mode == "transit" else 0.70
    dose_b = round(ambient_pm25 * 0.60 * hrs_b * 0.85 * protection)
    
    dose_saved = max(0, dose_a - dose_b)
    reduction_pct = round((dose_saved / max(1, dose_a)) * 100)
    
    return {
        "ambient_pm25": ambient_pm25,
        "distance_km": distance_km,
        "route_a_dose_ug": dose_a,
        "route_b_dose_ug": dose_b,
        "dose_saved_ug": dose_saved,
        "reduction_pct": reduction_pct
    }
