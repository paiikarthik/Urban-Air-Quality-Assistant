"""
NAQI Engine - CPCB India National Air Quality Index calculation
Based on official Central Pollution Control Board (CPCB) India breakpoints.
"""

# PM2.5 breakpoints: (C_low, C_high, I_low, I_high)
PM25_BREAKPOINTS = [
    (0, 30, 0, 50),
    (30, 60, 51, 100),
    (60, 90, 101, 200),
    (90, 120, 201, 300),
    (120, 250, 301, 400),
    (250, 380, 401, 500)
]

# PM10 breakpoints: (C_low, C_high, I_low, I_high)
PM10_BREAKPOINTS = [
    (0, 50, 0, 50),
    (50, 100, 51, 100),
    (100, 250, 101, 200),
    (250, 350, 201, 300),
    (350, 430, 301, 400),
    (430, 500, 401, 500)
]

def calculate_naqi(concentration: float, pollutant: str = "pm25") -> int:
    """
    Calculate linear sub-index for PM2.5 or PM10 according to CPCB formula:
    I = ((I_high - I_low) / (C_high - C_low)) * (C - C_low) + I_low
    """
    if concentration <= 0:
        return 0
        
    breakpoints = PM25_BREAKPOINTS if pollutant.lower() == "pm25" else PM10_BREAKPOINTS
    
    for c_lo, c_hi, i_lo, i_hi in breakpoints:
        if concentration <= c_hi:
            return round(((i_hi - i_lo) / (c_hi - c_lo)) * (concentration - c_lo) + i_lo)
            
    return 500

def get_naqi_category(aqi: int) -> dict:
    """
    Return CPCB health advisory category and metadata.
    """
    if aqi <= 50:
        return {"label": "Good", "color": "emerald", "grap": "Normal Air", "action": "Enjoy outdoor activities"}
    elif aqi <= 100:
        return {"label": "Satisfactory", "color": "lime", "grap": "Normal Air", "action": "Minor breathing discomfort for sensitive people"}
    elif aqi <= 200:
        return {"label": "Moderate", "color": "amber", "grap": "Dust & DG Watch", "action": "Breathing discomfort to people with lung disease"}
    elif aqi <= 300:
        return {"label": "Poor", "color": "orange", "grap": "GRAP Stage I-II", "action": "Wear N95 on busy roads, avoid early morning walks"}
    elif aqi <= 400:
        return {"label": "Very Poor", "color": "rose", "grap": "GRAP Stage III", "action": "Respiratory illness on prolonged exposure; sealed N95 mandatory"}
    else:
        return {"label": "Severe", "color": "red", "grap": "GRAP Stage IV (Emergency)", "action": "Emergency alert; avoid outdoor exertion; air purification indoors"}

def calculate_thermal_mixing_window(hourly_pm25: list) -> dict:
    """
    Identifies the safest contiguous 3-hour solar ventilation window between 10 AM and 5 PM.
    """
    if not hourly_pm25 or len(hourly_pm25) < 24:
        return {"start_hr": 13, "end_hr": 16, "min_pm25": 140}
        
    best_start = 13
    min_avg = float('inf')
    
    for h in range(11, 16):
        avg = (hourly_pm25[h] + hourly_pm25[h+1] + hourly_pm25[h+2]) / 3
        if avg < min_avg:
            min_avg = avg
            best_start = h
            
    return {
        "start_hr": best_start,
        "end_hr": best_start + 3,
        "min_pm25": round(min_avg)
    }
