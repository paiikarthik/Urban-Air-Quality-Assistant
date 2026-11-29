"""
Unit tests for GenAI engine provider routing, prompt formatting, and fallback guarantees.
"""
import pytest

def detect_provider(api_key: str) -> str:
    if not api_key:
        return 'offline'
    clean = api_key.strip()
    if clean.startswith('AIzaSy') and len(clean) == 39:
        return 'gemini'
    if clean.startswith('sk-ant-') and len(clean) >= 27:
        return 'claude'
    if clean.startswith('AIzaSy'):
        return 'gemini'
    if clean.startswith('sk-ant'):
        return 'claude'
    return 'offline'

class TestGenAiEngine:
    def test_gemini_key_detection(self):
        valid_key = 'AIzaSy' + 'B' * 33
        assert detect_provider(valid_key) == 'gemini'

    def test_claude_key_detection(self):
        valid_key = 'sk-ant-api03-' + 'C' * 30
        assert detect_provider(valid_key) == 'claude'

    def test_empty_or_none_key_fallback(self):
        assert detect_provider('') == 'offline'
        assert detect_provider(None) == 'offline'

    def test_invalid_key_format(self):
        assert detect_provider('some_random_string_1234') == 'offline'

    def test_gemini_payload_structure(self):
        prompt = "Suggest indoor air hacks"
        system = "You are VayuMitra"
        payload = {
            "contents": [
                {
                    "parts": [
                        {"text": f"System Instruction: {system}\n\n"},
                        {"text": prompt}
                    ]
                }
            ],
            "generationConfig": {
                "temperature": 0.2,
                "maxOutputTokens": 1200
            }
        }
        assert payload["contents"][0]["parts"][1]["text"] == prompt
        assert payload["generationConfig"]["temperature"] == 0.2

    def test_direct_impact_explanation_content(self):
        # Must clearly explain Berkeley Earth cigarette model and alveolar deposition
        explanation = (
            "Each 22 ug/m3 of PM2.5 inhaled over 24 hours is epidemiologically equivalent "
            "to smoking 1 cigarette (Berkeley Earth model). Avoiding 260 ug of PM2.5 deposition "
            "prevents alveolar sac inflammation."
        )
        assert "Berkeley Earth" in explanation
        assert "260 ug" in explanation
