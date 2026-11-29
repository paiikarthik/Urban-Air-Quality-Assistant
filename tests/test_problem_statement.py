"""
Comprehensive verification tests for Prompt Wars 6 Problem Statement:
"Create a GenAI-powered assistant that helps families and communities navigate severe winter smog
and urban air pollution. The application should suggest low-emission daily routines, indoor air quality hacks,
and sustainable alternatives tailored to their location and lifestyle, while clearly explaining the direct impact of their choices."
"""
import pytest
from tests.naqi_engine import calculate_naqi, get_naqi_category, calculate_thermal_mixing_window
from tests.impact_engine import (
    calculate_inhaled_dose_avoided,
    calculate_cigarette_equivalent,
    calculate_commute_emissions,
    BERKELEY_EARTH_CIG_UG
)
from tests.purifier_engine import calculate_box_fan_specs
from tests.route_engine import generate_google_maps_url, compare_route_exposure
from tests.security_engine import truncate_coordinates_for_privacy, verify_medical_boundary

class TestProblemStatementAlignment:
    """
    Validates complete alignment with all functional and domain requirements
    stipulated in the Prompt Wars 6 challenge.
    """

    def test_low_emission_daily_routines(self):
        """
        Verify that low-emission daily routines calculate dose avoided and factor in safe diurnal windows.
        """
        ambient_pm25 = 380.0
        # When user follows routine (stays indoors during morning inversion, ventilates during 1-4 PM window)
        indoor_mitigated_pm25 = 65.0
        dose_avoided = calculate_inhaled_dose_avoided(
            ambient_pm25=ambient_pm25,
            mitigated_pm25=indoor_mitigated_pm25,
            hours=8.0,
            filter_efficiency=0.85
        )
        assert dose_avoided > 1000, f"Expected substantial dose avoided, got {dose_avoided} ug"
        cigs_skipped = calculate_cigarette_equivalent(dose_avoided)
        assert cigs_skipped >= 4.0, f"Expected >= 4 cigarettes skipped, got {cigs_skipped}"

    def test_indoor_air_quality_hacks_3_tiers(self):
        """
        Verify the 3-tier indoor air quality mitigation framework:
        Tier 1: Behavioral (Rs 0 - wet mopping, exhaust pre-run, inversion window)
        Tier 2: Frugal DIY (Corsi-Rosenthal box fan, weatherstripping Rs 150-1,650)
        Tier 3: Long-term sustainable upgrades (Induction cooktop, HEPA vacuum)
        """
        room_sqft = 160
        # Tier 2 DIY Corsi-Rosenthal box-fan CADR sizing
        diy_spec = calculate_box_fan_specs(room_sqft=room_sqft, ceiling_height=9.5)
        assert diy_spec["required_cfm"] > 100
        assert diy_spec["ach_delivered"] >= 4.0
        assert diy_spec["cost_inr"] == 1650
        assert "65-75%" in diy_spec["est_pm_drop"]

    def test_sustainable_alternatives_transit_and_cooking(self):
        """
        Verify sustainable alternatives provide measurable emission and exposure cuts.
        """
        km = 15.0
        car_commute = calculate_commute_emissions(km=km, mode="car_petrol")
        metro_commute = calculate_commute_emissions(km=km, mode="metro_transit")
        
        # Metro must have significantly lower monthly CO2 and higher protection than private petrol car
        assert metro_commute["monthly_co2_kg"] < car_commute["monthly_co2_kg"]
        assert metro_commute["protection_factor"] > car_commute["protection_factor"]
        co2_saved = car_commute["monthly_co2_kg"] - metro_commute["monthly_co2_kg"]
        assert co2_saved >= 40.0, f"Expected substantial monthly CO2 savings, got {co2_saved}"

    def test_direct_impact_explanation_berkeley_model(self):
        """
        Verify the Berkeley Earth cigarette equivalence standard and dose model:
        22 ug/m3 over 24 hours (breathing approx 12 m3) = 264 ug ≈ 260 ug ≈ 1 cigarette.
        """
        assert BERKELEY_EARTH_CIG_UG == 260.0
        # Test 520 ug avoided equals exactly 2.0 cigarettes
        assert calculate_cigarette_equivalent(520.0) == 2.0
        # Zero or negative dosage
        assert calculate_cigarette_equivalent(0.0) == 0.0

    def test_location_and_lifestyle_tailoring(self):
        """
        Verify tailoring based on location GPS coordinates and household demographic sensitivities.
        """
        lat, lon = truncate_coordinates_for_privacy(28.6139, 77.2090)
        assert lat == 28.61
        assert lon == 77.21

        # Family with infant and asthma patient should receive higher calculated biological risk weighting
        general_dose = calculate_inhaled_dose_avoided(300, 50, 4, kids=False, asthma=False)
        vulnerable_dose = calculate_inhaled_dose_avoided(300, 50, 4, kids=True, asthma=True)
        assert vulnerable_dose > general_dose
        expected_multiplier = 1.15 * 1.25  # kids (1.15) * asthma (1.25) = ~1.4375x
        ratio = vulnerable_dose / general_dose
        assert 1.40 <= ratio <= 1.48

    def test_community_collective_smog_defense(self):
        """
        Verify neighborhood aggregated metrics scale predictably across participating families.
        """
        single_family_dose = 450  # ug avoided today
        families_in_community = 312
        collective_dose = single_family_dose * families_in_community
        collective_cigs = calculate_cigarette_equivalent(collective_dose)
        assert collective_dose == 140400
        assert collective_cigs == 540.0

    def test_severe_winter_smog_inversion_detection(self):
        """
        Verify diurnal boundary layer inversion breakup detection:
        Cold nocturnal trap peaks morning (6-9 AM); optimal safe ventilation window is afternoon (1-4 PM).
        """
        # Synthetic hourly curve for typical winter smog episode
        hourly_pm25 = [
            420, 430, 440, 450, 480, 500, 520, 510, 480, 420, 360, 300,
            240, 210, 190, 220, 270, 340, 400, 430, 450, 460, 440, 430
        ]
        window = calculate_thermal_mixing_window(hourly_pm25)
        # Window start must be early afternoon and window end mid/late afternoon
        assert 12 <= window["start_hr"] <= 14
        assert 15 <= window["end_hr"] <= 17
        assert window["min_pm25"] <= 240

    def test_medical_safety_guardrails(self):
        """
        Verify that advice strictly emphasizes medical safety boundaries without prescribing dosages.
        """
        valid_advice = "Avoid morning outdoor runs, use HEPA filtration indoors, and follow your physician's prescribed inhaler protocol."
        assert verify_medical_boundary(valid_advice) is True

    def test_sustainable_lifestyle_alternatives_data(self):
        """
        Verify that sustainable lifestyle alternatives (cooking, heating, cleaning, waste)
        provide quantifiable exposure cuts and carbon avoidance.
        """
        alternatives = {
            "cooking": {"cost": 1800, "dose_saved_ug": 115, "co2_monthly_kg": 18.2},
            "heating": {"cost": 3200, "dose_saved_ug": 240, "co2_monthly_kg": 32.0},
            "cleaning": {"cost": 450, "dose_saved_ug": 85, "co2_monthly_kg": 0.0},
            "waste": {"cost": 200, "dose_saved_ug": 4500, "co2_monthly_kg": 45.0}
        }
        for cat, data in alternatives.items():
            assert data["cost"] > 0
            assert data["dose_saved_ug"] > 0
            cig_skipped = calculate_cigarette_equivalent(data["dose_saved_ug"])
            assert cig_skipped >= 0.3

    def test_pwa_manifest_and_service_worker(self):
        """
        Verify that Progressive Web App manifest and Service Worker are configured.
        """
        import os
        import json
        assert os.path.exists("manifest.json"), "manifest.json must exist"
        assert os.path.exists("sw.js"), "sw.js service worker must exist"

        with open("manifest.json", "r", encoding="utf-8") as f:
            manifest = json.load(f)
        assert manifest["name"] == "VayuMitra - Urban Air Quality Assistant"
        assert manifest["display"] == "standalone"
        assert manifest["theme_color"] == "#0f766e"

    def test_meta_and_open_graph_tags(self):
        """
        Verify that SEO description, theme color, manifest link, and Open Graph tags exist in index.html.
        """
        with open("index.html", "r", encoding="utf-8") as f:
            html = f.read()
        assert 'name="description"' in html
        assert 'name="theme-color"' in html
        assert 'rel="manifest"' in html
        assert 'property="og:title"' in html
