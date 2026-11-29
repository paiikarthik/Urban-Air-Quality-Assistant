"""
Unit tests for Corsi-Rosenthal Box-Fan Purifier Sizer
"""
import pytest
from tests.purifier_engine import calculate_box_fan_specs, TARGET_ACH, STANDARD_CEILING_HEIGHT_FT

class TestPurifierSizer:
    def test_standard_bedroom_160_sqft(self):
        # 160 sq ft bedroom with 9.5 ft ceiling = 1520 ft³
        # CFM = (1520 * 4.5) / 60 = 114 CFM
        specs = calculate_box_fan_specs(160)
        assert specs["room_sqft"] == 160
        assert specs["volume_ft3"] == 1520.0
        assert specs["required_cfm"] == 114
        assert specs["ach_delivered"] == TARGET_ACH
        assert specs["cost_inr"] == 1650

    def test_large_living_room_320_sqft(self):
        specs = calculate_box_fan_specs(320)
        assert specs["room_sqft"] == 320
        assert specs["volume_ft3"] == 320 * STANDARD_CEILING_HEIGHT_FT
        assert specs["required_cfm"] == round((320 * STANDARD_CEILING_HEIGHT_FT * 4.5) / 60)
        assert specs["cost_inr"] > 1650
        assert specs["recommended_fan_inches"] >= 12

    def test_clamping_extremes(self):
        # Below minimum clamp
        specs_small = calculate_box_fan_specs(20)
        assert specs_small["room_sqft"] == 50
        
        # Above maximum clamp
        specs_large = calculate_box_fan_specs(1200)
        assert specs_large["room_sqft"] == 800
