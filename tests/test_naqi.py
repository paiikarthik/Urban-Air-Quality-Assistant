"""
Unit tests for NAQI Engine (CPCB India Standard)
"""
import pytest
from tests.naqi_engine import calculate_naqi, get_naqi_category, calculate_thermal_mixing_window

class TestNaqiCalculation:
    def test_zero_or_negative_concentration(self):
        assert calculate_naqi(0) == 0
        assert calculate_naqi(-10) == 0

    def test_good_category_breakpoints(self):
        # 0 - 30 µg/m³ PM2.5 maps to 0 - 50 AQI
        assert calculate_naqi(15) == 25
        assert calculate_naqi(30) == 50
        cat = get_naqi_category(50)
        assert cat["label"] == "Good"

    def test_satisfactory_category_breakpoints(self):
        # 30 - 60 µg/m³ PM2.5 maps to 51 - 100 AQI
        assert calculate_naqi(45) == 76
        assert calculate_naqi(60) == 100
        cat = get_naqi_category(100)
        assert cat["label"] == "Satisfactory"

    def test_moderate_category_breakpoints(self):
        # 60 - 90 µg/m³ PM2.5 maps to 101 - 200 AQI
        # (99/30) * 15 + 101 = 150.5 => 150 or 151
        assert calculate_naqi(75) in [150, 151]
        assert calculate_naqi(90) == 200
        cat = get_naqi_category(200)
        assert cat["label"] == "Moderate"

    def test_poor_category_breakpoints(self):
        # 90 - 120 µg/m³ PM2.5 maps to 201 - 300 AQI
        # (99/30) * 15 + 201 = 250.5 => 250 or 251
        assert calculate_naqi(105) in [250, 251]
        assert calculate_naqi(120) == 300
        cat = get_naqi_category(300)
        assert cat["label"] == "Poor"

    def test_very_poor_category_breakpoints(self):
        # 120 - 250 µg/m³ PM2.5 maps to 301 - 400 AQI
        assert calculate_naqi(185) == 350
        assert calculate_naqi(250) == 400
        cat = get_naqi_category(400)
        assert cat["label"] == "Very Poor"

    def test_severe_category_breakpoints(self):
        # 250 - 380 µg/m³ PM2.5 maps to 401 - 500 AQI
        # (99/130) * 65 + 401 = 450.5 => 450 or 451
        assert calculate_naqi(315) in [450, 451]
        assert calculate_naqi(380) == 500
        assert calculate_naqi(450) == 500  # Capped at 500
        cat = get_naqi_category(450)
        assert cat["label"] == "Severe"

    def test_pm10_calculation(self):
        # PM10 test cases
        assert calculate_naqi(25, pollutant="pm10") == 25
        assert calculate_naqi(75, pollutant="pm10") == 76
        # (99/100) * 50 + 201 = 250.5 => 250 or 251
        assert calculate_naqi(300, pollutant="pm10") in [250, 251]

    def test_thermal_mixing_window_identification(self):
        # Winter 24h curve: highest in morning, lowest 1 PM - 4 PM
        curve = [240, 245, 250, 255, 250, 240, 230, 220, 200, 180, 160, 140, 120, 110, 105, 115, 135, 160, 190, 215, 230, 240, 245, 240]
        window = calculate_thermal_mixing_window(curve)
        assert window["start_hr"] in [11, 12, 13, 14]
        assert window["end_hr"] == window["start_hr"] + 3
        assert window["min_pm25"] <= 120
