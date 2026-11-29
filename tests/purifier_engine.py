"""
Purifier Engine - Corsi-Rosenthal Box-Fan Purifier Sizer
Calculates Air Changes per Hour (ACH), Clean Air Delivery Rate (CADR), and CFM requirements.
"""

# Standard Indian residential ceiling height (feet)
STANDARD_CEILING_HEIGHT_FT = 9.5

# Target Air Changes per Hour for high-smog protection
TARGET_ACH = 4.5

def calculate_box_fan_specs(room_sqft: int, ceiling_height: float = STANDARD_CEILING_HEIGHT_FT) -> dict:
    """
    Calculate CFM and CADR specifications:
    Volume (ft³) = sqft * ceiling_height
    Required CFM = (Volume * Target ACH) / 60
    """
    clamped_sqft = max(50, min(800, room_sqft))
    volume_ft3 = clamped_sqft * ceiling_height
    required_cfm = round((volume_ft3 * TARGET_ACH) / 60)
    
    # Cost & PM drop tiers based on room volume
    if clamped_sqft <= 180:
        cost_inr = 1650
        est_pm_drop_pct = "65-75%"
        fan_size_inches = 10
    elif clamped_sqft <= 280:
        cost_inr = 2100
        est_pm_drop_pct = "55-65%"
        fan_size_inches = 12
    else:
        cost_inr = 2600
        est_pm_drop_pct = "45-55%"
        fan_size_inches = 14
        
    return {
        "room_sqft": clamped_sqft,
        "volume_ft3": round(volume_ft3, 1),
        "required_cfm": required_cfm,
        "ach_delivered": TARGET_ACH,
        "cost_inr": cost_inr,
        "est_pm_drop": est_pm_drop_pct,
        "recommended_fan_inches": fan_size_inches
    }
