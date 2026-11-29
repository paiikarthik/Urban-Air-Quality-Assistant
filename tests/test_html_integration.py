"""
Integration tests for VayuMitra HTML application files.
"""
import os
import re
import pytest

HTML_FILES = ["index.html"]
if os.path.exists("ai_studio_code.html"):
    HTML_FILES.append("ai_studio_code.html")

@pytest.fixture(params=HTML_FILES)
def app_html(request):
    with open(request.param, "r", encoding="utf-8") as f:
        return f.read()

class TestHtmlIntegration:
    def test_doctype_and_language(self, app_html):
        assert "<!DOCTYPE html>" in app_html
        assert '<html lang="en">' in app_html or '<html lang="en"' in app_html

    def test_title_and_brand(self, app_html):
        assert "<title>" in app_html
        assert "VayuMitra" in app_html

    def test_core_functional_functions_present(self, app_html):
        required_functions = [
            "pm25ToNaqi" if "pm25ToNaqi" in app_html else "calcIndiaNaqiFromPm25",
            "renderDiy" if "renderDiy" in app_html else "renderDiyCalculator",
            "updateRoute" if "updateRoute" in app_html else "updateGoogleMapsRoute"
        ]
        for fn in required_functions:
            assert fn in app_html, f"Expected function {fn} to be defined in script"

    def test_google_maps_iframe_and_button(self, app_html):
        assert "maps.google.com" in app_html or "google.com/maps" in app_html
        assert "open" in app_html.lower() and "google" in app_html.lower()

    def test_zero_emojis_in_html(self, app_html):
        emoji_pattern = re.compile(
            r'[\U00010000-\U0010ffff]|[\u2600-\u27bf]|[\u2300-\u23ff]|[\u2b50-\u2b55]|[\u203c-\u2049]'
        )
        matches = emoji_pattern.findall(app_html)
        assert len(matches) == 0, f"Found emojis in HTML: {set(matches)}"
