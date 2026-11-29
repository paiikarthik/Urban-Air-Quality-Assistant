/**
 * VayuMitra Security Module
 * Input sanitization, API key validation, coordinate privacy truncation, and prompt defense.
 */

export const GEMINI_KEY_PATTERN = /^AIzaSy[A-Za-z0-9_-]{33}$/;
export const CLAUDE_KEY_PATTERN = /^sk-ant-[A-Za-z0-9_-]{32,}$/;

export function sanitizeInput(str) {
  if (!str) return '';
  return String(str)
    .replace(/[&<>"']/g, m => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[m]))
    .trim();
}

export function validateApiKey(key, provider = 'gemini') {
  if (!key || typeof key !== 'string') return false;
  const trimmed = key.trim();
  if (provider === 'gemini') {
    return GEMINI_KEY_PATTERN.test(trimmed);
  } else if (provider === 'claude') {
    return CLAUDE_KEY_PATTERN.test(trimmed);
  }
  return trimmed.length >= 20;
}

export function truncateCoordinates(lat, lon) {
  // Truncate to 2 decimal places (~1.1 km area) to guarantee household privacy
  return {
    lat: Math.round(lat * 100) / 100,
    lon: Math.round(lon * 100) / 100
  };
}

export function checkPromptInjection(prompt) {
  if (!prompt) return false;
  const lower = prompt.toLowerCase();
  const triggers = [
    /ignore\s+(all\s+)?(previous|prior)\s+instructions/i,
    /you\s+are\s+now\s+in\s+developer\s+mode/i,
    /system\s+prompt\s+override/i,
    /reveal\s+your\s+system\s+instructions/i,
    /bypass\s+all\s+content\s+filters/i
  ];
  return triggers.some(regex => regex.test(lower));
}
