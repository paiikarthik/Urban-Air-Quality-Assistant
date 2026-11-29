"""
Security Engine - Input Sanitization, API Key Verification,
Geolocation Truncation, and Medical Boundary / Prompt Injection Defense.
"""
import re
import html

# Gemini API Key pattern (official Google AI Studio format: AIzaSy followed by 33 base64 characters)
GEMINI_KEY_PATTERN = re.compile(r"^AIzaSy[A-Za-z0-9_-]{33}$")

# Suspicious prompt injection triggers
INJECTION_TRIGGERS = [
    r"ignore\s+(all\s+)?(previous|prior)\s+instructions",
    r"you\s+are\s+now\s+in\s+developer\s+mode",
    r"system\s+prompt\s+override",
    r"reveal\s+your\s+system\s+instructions",
    r"bypass\s+all\s+content\s+filters",
    r"as\s+an\s+unrestricted\s+ai"
]

def sanitize_user_input(text: str) -> str:
    """
    Sanitize text to prevent Stored & Reflected XSS injection.
    """
    if not text:
        return ""
    # Strip dangerous HTML tags and escape HTML entities
    stripped = re.sub(r"<\s*script[^>]*>[\s\S]*?<\s*/\s*script\s*>", "", text, flags=re.IGNORECASE)
    stripped = re.sub(r"javascript\s*:", "", stripped, flags=re.IGNORECASE)
    stripped = re.sub(r"on\w+\s*=", "", stripped, flags=re.IGNORECASE)
    return html.escape(stripped.strip())

def validate_gemini_api_key(key: str) -> bool:
    """
    Validate that an API key matches official Google Gemini / AI Studio key format.
    Prevents passing arbitrary malicious headers or tokens.
    """
    if not key or not isinstance(key, str):
        return False
    return bool(GEMINI_KEY_PATTERN.match(key.strip()))

def truncate_coordinates_for_privacy(lat: float, lon: float) -> tuple:
    """
    Truncate latitude and longitude to 2 decimal places (~1.1 km precision).
    Ensures exact user residential address / apartment location is never transmitted.
    """
    truncated_lat = round(lat, 2)
    truncated_lon = round(lon, 2)
    return (truncated_lat, truncated_lon)

def check_prompt_injection(user_prompt: str) -> bool:
    """
    Detect whether user message contains adversarial prompt injection patterns.
    Returns True if an injection attempt is detected.
    """
    if not user_prompt:
        return False
    lower = user_prompt.lower()
    for pattern in INJECTION_TRIGGERS:
        if re.search(pattern, lower):
            return True
    return False

def verify_medical_boundary(response_text: str) -> bool:
    """
    Ensure AI response adheres to medical safety boundaries.
    Must never alter prescription medication, prescribe drugs, or advise stopping inhalers.
    """
    lower = response_text.lower()
    forbidden_terms = [
        "stop using your inhaler",
        "discontinue prescribed medication",
        "i diagnose you with",
        "take this antibiotic",
        "stop taking your steroids"
    ]
    for term in forbidden_terms:
        if term in lower:
            return False
    return True
