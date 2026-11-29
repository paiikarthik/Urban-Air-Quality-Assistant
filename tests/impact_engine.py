"""
Impact Engine - Quantification of inhaled PM2.5 dosage avoided,
Berkeley Earth cigarette equivalent conversion, and community CO2 emissions reduction.
"""

# Berkeley Earth epidemiological conversion standard:
# Inhaling 22 µg/m³ of PM2.5 over 24 hours (breathing approx 12 m³) = 264 µg inhaled ≈ 1 cigarette equivalent
BERKELEY_EARTH_CIG_UG = 260.0

def calculate_inhaled_dose_avoided(
    ambient_pm25: float,
    mitigated_pm25: float,
    hours: float,
    breathing_rate_m3h: float = 0.55,
    filter_efficiency: float = 0.85,
    kids: bool = False,
    elderly: bool = False,
    asthma: bool = False
) -> int:
    """
    Calculate PM2.5 dose avoided in micrograms (µg):
    Dose = delta_C * V_E * t * eta * sensitivity_multiplier
    """
    delta_c = max(0.0, ambient_pm25 - mitigated_pm25)
    
    # Vulnerability multiplier
    sens = 1.0
    if kids:
        sens *= 1.15
    if elderly:
        sens *= 1.15
    if asthma:
        sens *= 1.25
        
    dose = delta_c * breathing_rate_m3h * hours * filter_efficiency * sens
    return round(dose)

def calculate_cigarette_equivalent(dose_ug: float) -> float:
    """
    Translate inhaled PM2.5 micrograms to equivalent toxic cigarette smoke skipped.
    """
    if dose_ug <= 0:
        return 0.0
    return round(dose_ug / BERKELEY_EARTH_CIG_UG, 1)

def calculate_commute_emissions(km: float, mode: str) -> dict:
    """
    Compare monthly personal inhaled dose (µg) and neighborhood CO2 emissions (kg).
    Mode emissions factors in kg CO2 per passenger-km.
    """
    modes = {
        "two_wheeler": {"label": "Open Two-Wheeler", "road_mult": 1.60, "speed": 25, "co2_km": 0.045, "protection": 0.15},
        "car_petrol":  {"label": "Solo Petrol Car",   "road_mult": 0.55, "speed": 22, "co2_km": 0.170, "protection": 0.65},
        "carpool_3":   {"label": "3-Person Carpool",  "road_mult": 0.45, "speed": 22, "co2_km": 0.056, "protection": 0.65},
        "metro_transit":{"label": "Metro & Transit",  "road_mult": 0.20, "speed": 28, "co2_km": 0.020, "protection": 0.85}
    }
    
    cfg = modes.get(mode, modes["two_wheeler"])
    hrs = km / cfg["speed"]
    monthly_co2 = round(cfg["co2_km"] * km * 22, 1)
    
    return {
        "mode": mode,
        "label": cfg["label"],
        "trip_hours": round(hrs, 2),
        "monthly_co2_kg": monthly_co2,
        "protection_factor": cfg["protection"]
    }
