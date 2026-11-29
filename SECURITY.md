# Security Policy

## VayuMitra Urban Air Quality Assistant

This document outlines the security architecture, threat model, and vulnerability reporting procedures for the VayuMitra application.

---

## 1. Security Architecture & Threat Model

VayuMitra handles sensitive urban location data, household vulnerability demographics, and environmental sensor readings. The application is architected around a **Zero-Trust, Local-First, Privacy-Preserving** philosophy.

### A. Cross-Site Scripting (XSS) Prevention (CWE-79)
- **DOM Sanitization**: All dynamic HTML generation passes through `safeHtml()`, a strict client-side sanitizer that purges `<script>`, `<iframe>`, `<object>`, `<embed>`, inline event handlers (`onload`, `onerror`, `onclick`), and `javascript:` URIs.
- **Zero Unsanitized innerHTML**: No application routines assign unescaped strings directly to `innerHTML`. All DOM injections are routed through `setSafeHtml(element, content)` or use native `textContent`.

### B. Content Security Policy (CSP) & Defense-in-Depth
VayuMitra enforces a strict Content Security Policy:
```http
Content-Security-Policy: default-src 'self' 'unsafe-inline' https: data: blob:; script-src 'self' 'unsafe-inline' https://cdn.tailwindcss.com; connect-src 'self' https://air-quality-api.open-meteo.com https://api.open-meteo.com https://generativelanguage.googleapis.com https://api.anthropic.com; frame-src https://maps.google.com https://www.google.com; img-src 'self' data: blob: https:; font-src 'self' https://fonts.gstatic.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; object-src 'none'; base-uri 'self';
```
- Disables Flash, Java, and untrusted plugins via `object-src 'none'`.
- Restricts navigation origins via `base-uri 'self'`.
- Enforces strict network boundaries via whitelist for `connect-src`.

### C. Security Headers
- `X-Content-Type-Options: nosniff`: Prevents MIME-confusion attacks.
- `X-Frame-Options: SAMEORIGIN`: Protects against clickjacking (CWE-1021).
- `Referrer-Policy: strict-origin-when-cross-origin`: Restricts leak of URL parameters.
- `Permissions-Policy: camera=(), microphone=(), geolocation=(self)`: Prohibits unauthorized sensor access.

### D. Reverse Tabnabbing Mitigation (CWE-1022)
- All external links (`target="_blank"`) strictly enforce `rel="noopener noreferrer"`.
- Programmatic window triggers (`window.open`) pass explicit feature string `'noopener,noreferrer'`.

### E. Geolocation Privacy & Precision Truncation
- User GPS coordinates are truncated to 2 decimal places (`~1.1 km` neighborhood accuracy):
  $$\text{lat}_{\text{approx}} = \text{round}(\text{lat} \times 100) / 100$$
  $$\text{lon}_{\text{approx}} = \text{round}(\text{lon} \times 100) / 100$$
- Exact street addresses and latitude/longitude coordinates are never logged or transmitted to telemetry backends.

### F. EXIF Stripping & On-Device Image Processing
- Room photos uploaded for dust/mold inspection are drawn onto an isolated in-memory HTML5 `<canvas>` element.
- All EXIF metadata (including camera GPS geotags, timestamp, and device serial numbers) is destroyed upon canvas rasterization.
- No raw images are sent over the network.

### G. API Key Safeguards
- Gemini API keys are validated using regex pattern `^AIzaSy[A-Za-z0-9_-]{33}$`.
- Keys are stored solely in browser `localStorage` or `sessionStorage` under user control and transmitted strictly to Google AI Studio endpoints over HTTPS.

---

## 2. Reporting a Vulnerability

We welcome responsible security disclosures. If you discover a vulnerability:
1. Do not open a public GitHub issue.
2. Submit your report to the security team via email: `security@vayumitra.internal`.
3. Include detailed steps to reproduce, sample payload, and potential impact.
4. We aim to acknowledge reports within 24 hours and release a patch within 72 hours.
