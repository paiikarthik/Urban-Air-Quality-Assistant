/**
 * VayuMitra GenAI Multi-Engine
 * Unified client supporting Google Gemini 1.5 Flash, Anthropic Claude,
 * and high-precision built-in atmospheric & epidemiological physics.
 */

/**
 * Detects the AI provider based on key format
 * @param {string} apiKey
 * @returns {'gemini'|'claude'|'offline'}
 */
export function detectProvider(apiKey) {
  if (!apiKey || typeof apiKey !== 'string') return 'offline';
  const clean = apiKey.trim();
  if (/^AIzaSy[A-Za-z0-9_-]{33}$/.test(clean)) return 'gemini';
  if (/^sk-ant-[A-Za-z0-9_-]{20,}$/.test(clean)) return 'claude';
  if (clean.startsWith('AIzaSy')) return 'gemini';
  if (clean.startsWith('sk-ant')) return 'claude';
  return 'offline';
}

/**
 * Executes a GenAI query with automatic routing and deterministic fallback
 * @param {Object} options
 * @param {string} options.prompt - Main user prompt
 * @param {string} [options.system] - System instruction
 * @param {string} [options.apiKey] - API key
 * @param {string} [options.imageBase64] - Optional base64 image data
 * @param {string} [options.imageMime] - Image MIME type
 * @param {Function} [options.fallbackFn] - Fallback generator function
 * @returns {Promise<{text: string, provider: string}>}
 */
export async function callGenAI({ prompt, system = '', apiKey = '', imageBase64 = null, imageMime = 'image/jpeg', fallbackFn = null }) {
  const provider = detectProvider(apiKey);

  if (provider === 'gemini') {
    try {
      const parts = [];
      if (system) {
        parts.push({ text: `System Instruction: ${system}\n\n` });
      }
      parts.push({ text: prompt });
      if (imageBase64) {
        parts.push({
          inline_data: {
            mime_type: imageMime,
            data: imageBase64
          }
        });
      }

      const res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key=${apiKey.trim()}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          contents: [{ parts }],
          generationConfig: {
            temperature: 0.2,
            maxOutputTokens: 1200
          }
        })
      });

      if (!res.ok) throw new Error(`Gemini API error: ${res.status}`);
      const data = await res.json();
      const text = data.candidates?.[0]?.content?.parts?.[0]?.text;
      if (text) return { text, provider: 'Gemini 1.5 Flash' };
    } catch (e) {
      console.warn('[VayuMitra GenAI] Gemini call failed, falling back to physics model:', e);
    }
  } else if (provider === 'claude') {
    try {
      const messages = [];
      if (imageBase64) {
        messages.push({
          role: 'user',
          content: [
            { type: 'image', source: { type: 'base64', media_type: imageMime, data: imageBase64 } },
            { type: 'text', text: prompt }
          ]
        });
      } else {
        messages.push({ role: 'user', content: prompt });
      }

      const res = await fetch('https://api.anthropic.com/v1/messages', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'x-api-key': apiKey.trim(),
          'anthropic-version': '2023-06-01',
          'anthropic-dangerous-direct-browser-access': 'true'
        },
        body: JSON.stringify({
          model: 'claude-3-5-sonnet-20241022',
          max_tokens: 1200,
          system,
          messages
        })
      });

      if (!res.ok) throw new Error(`Claude API error: ${res.status}`);
      const data = await res.json();
      const text = data.content?.[0]?.text;
      if (text) return { text, provider: 'Claude 3.5 Sonnet' };
    } catch (e) {
      console.warn('[VayuMitra GenAI] Claude call failed, falling back to physics model:', e);
    }
  }

  // Fallback to built-in scientific engine
  const text = fallbackFn ? fallbackFn() : 'Built-in CPCB & epidemiological physics recommendation active.';
  return { text, provider: 'Built-in Scientific Engine' };
}
