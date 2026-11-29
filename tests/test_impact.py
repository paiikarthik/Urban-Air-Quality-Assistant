"""
Unit tests for Impact Engine (Dose calculation, Cigarette Equivalence, Commute Emissions)
"""
import pytest
from tests.impact_engine import (
    calculate_inhaled_dose_avoided,
    calculate_cigarette_equivalent,
    calculate_commute_emissions
)

class TestImpactCalculation:
    def test_dose_avoided_basic(self):
        # 250 µg/m³ ambient reduced to 50 µg/m³ indoors for 8 hours
        # delta = 200, V_E = 0.55 m³/h, t = 8h, eta = 0.85
        # 200 * 0.55 * 8 * 0.85 = 748 µg
        dose = calculate_inhaled_dose_avoided(250, 50, 8, breathing_rate_m3h=0.55, filter_efficiency=0.85)
        assert dose == 748

    def test_dose_avoided_with_vulnerabilities(self):
        # Base dose without vulnerabilities
        base_dose = calculate_inhaled_dose_avoided(200, 50, 4)
        
        # With children multiplier (1.15x)
        kids_dose = calculate_inhaled_dose_avoided(200, 50, 4, kids=True)
        assert kids_dose > base_dose
        assert round(kids_dose / base_dose, 2) == 1.15
        
        # With asthma multiplier (1.25x)
        asthma_dose = calculate_inhaled_dose_avoided(200, 50, 4, asthma=True)
        assert round(asthma_dose / base_dose, 2) == 1.25

    def test_cigarette_equivalent_conversion(self):
        # 260 µg = 1.0 cigarette
        assert calculate_cigarette_equivalent(260) == 1.0
        assert calculate_cigarette_equivalent(520) == 2.0
        assert calculate_cigarette_equivalent(130) == 0.5
        assert calculate_cigarette_equivalent(0) == 0.0
        assert calculate_cigarette_equivalent(-50) == 0.0

    def test_commute_emissions_comparison(self):
        two_wheeler = calculate_commute_emissions(20.0, "two_wheeler")
        car = calculate_commute_emissions(20.0, "car_petrol")
        metro = calculate_commute_emissions(20.0, "metro_transit")
        
        # Solo car has significantly higher emissions than metro
        assert car["monthly_co2_kg"] > metro["monthly_co2_kg"]
        # Metro has highest personal exposure protection
        assert metro["protection_factor"] > two_wheeler["protection_factor"]
