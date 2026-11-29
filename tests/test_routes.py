"""
Unit tests for Google Maps Route Engine and Clean Corridor Navigator
"""
import pytest
from tests.route_engine import (
    generate_google_maps_url,
    generate_google_maps_embed_url,
    compare_route_exposure
)

class TestRouteEngine:
    def test_google_maps_url_generation(self):
        url = generate_google_maps_url("Noida Sector 62", "Connaught Place, New Delhi", "transit")
        assert url.startswith("https://www.google.com/maps/dir/?")
        assert "origin=Noida+Sector+62" in url
        assert "destination=Connaught+Place%2C+New+Delhi" in url
        assert "travelmode=transit" in url

    def test_google_maps_modes(self):
        for mode in ["transit", "driving", "bicycling", "walking"]:
            url = generate_google_maps_url("A", "B", mode)
            assert f"travelmode={mode}" in url

    def test_fallback_invalid_mode(self):
        url = generate_google_maps_url("A", "B", "teleport")
        assert "travelmode=transit" in url

    def test_google_maps_embed_url(self):
        embed_transit = generate_google_maps_embed_url("A", "B", "transit")
        assert "dirflg=r" in embed_transit
        assert "output=embed" in embed_transit

        embed_driving = generate_google_maps_embed_url("A", "B", "driving")
        assert "dirflg=d" in embed_driving

    def test_route_exposure_comparison(self):
        # In a 250 µg/m³ smog day over 16 km
        res = compare_route_exposure(250.0, distance_km=16.0, travel_mode="transit")
        assert res["route_a_dose_ug"] > res["route_b_dose_ug"]
        assert res["dose_saved_ug"] > 0
        assert res["reduction_pct"] >= 50
