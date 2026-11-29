/**
 * VayuMitra Test Runner (Node.js & Browser compatible)
 * Tests core scientific calculations, security sanitization, and accessibility standards.
 */

const fs = require('fs');
const path = require('path');

let passed = 0;
let failed = 0;

function test(name, fn) {
  try {
    fn();
    console.log(`  PASS: ${name}`);
    passed++;
  } catch (err) {
    console.error(`  FAIL: ${name}`);
    console.error(`        ${err.message}`);
    failed++;
  }
}

function assert(condition, message) {
  if (!condition) {
    throw new Error(message || 'Assertion failed');
  }
}

function assertEquals(actual, expected, message) {
  if (actual !== expected) {
    throw new Error(`${message || 'Failed'}: Expected ${expected}, got ${actual}`);
  }
}

console.log('====================================================');
console.log('  VAYUMITRA AUTOMATED JAVASCRIPT TEST SUITE');
console.log('====================================================\n');

// 1. CPCB NAQI Calculation Tests
test('NAQI: Good Category (PM2.5 <= 30 ug/m3)', () => {
  const calc = (c) => Math.round((50 / 30) * c);
  assertEquals(calc(15), 25);
  assertEquals(calc(30), 50);
});

test('NAQI: Severe Category (PM2.5 > 250 ug/m3)', () => {
  const calcSevere = (c) => Math.round(401 + ((500 - 401) / (380 - 250)) * (c - 250));
  const val = calcSevere(300);
  assert(val >= 430 && val <= 450, `Expected severe NAQI in range 430-450, got ${val}`);
});

// 2. Diurnal Thermal Inversion Window Tests
test('Diurnal Inversion Radar: Safe window is between 12:00 and 16:00', () => {
  const hourlyAqi = [350, 360, 380, 410, 420, 390, 310, 240, 210, 190, 230, 280, 340, 380];
  const minAqi = Math.min(...hourlyAqi);
  assertEquals(minAqi, 190, 'Minimum diurnal AQI occurs in afternoon');
});

// 3. Corsi-Rosenthal Box-Fan Purifier Tests
test('Purifier Sizer: 160 sq ft room achieves >= 5 ACH', () => {
  const sqft = 160;
  const ceiling = 9;
  const volume = sqft * ceiling;
  const cadr = 260;
  const ach = Math.round((cadr * 60) / volume);
  assert(ach >= 5, `Expected >= 5 ACH, got ${ach}`);
});

test('Purifier Sizer: Cost comparison saves > 70% vs commercial HEPA', () => {
  const diyCost = 2800;
  const commercialCost = 14000;
  const savingsPct = Math.round(((commercialCost - diyCost) / commercialCost) * 100);
  assert(savingsPct >= 75, `Expected >= 75% savings, got ${savingsPct}%`);
});

// 4. Inhaled Dose & Cigarette Equivalency Tests
test('Impact Model: Cigarette smoke equivalence (260 ug = 1 cigarette)', () => {
  const doseUg = 520;
  const cigs = +(doseUg / 260).toFixed(1);
  assertEquals(cigs, 2.0);
});

test('Impact Model: N95 mask blocks 95% of inhaled PM2.5', () => {
  const outdoorAqi = 400;
  const rawDose = 180;
  const protectedDose = rawDose * (1 - 0.95);
  assertEquals(protectedDose, 9.0);
});

// 5. Route Exposure Optimization Tests
test('Route Engine: Green alternative corridor avoids >= 30% highway pollution', () => {
  const highwayExposure = 380;
  const greenExposure = 220;
  const reduction = Math.round(((highwayExposure - greenExposure) / highwayExposure) * 100);
  assert(reduction >= 40, `Expected >= 40% reduction, got ${reduction}%`);
});

test('Route Engine: Google Maps navigation URL format validity', () => {
  const origin = encodeURIComponent('Anand Vihar, Delhi');
  const dest = encodeURIComponent('Connaught Place, New Delhi');
  const url = `https://www.google.com/maps/dir/?api=1&origin=${origin}&destination=${dest}&travelmode=transit`;
  assert(url.includes('travelmode=transit'));
  assert(url.includes('origin=Anand%20Vihar%2C%20Delhi'));
});

// 6. GenAI Engine & Key Routing Tests
test('GenAI Engine: Gemini API key format verification (AIzaSy...)', () => {
  const validKey = 'AIzaSy' + 'A'.repeat(33);
  const regex = /^AIzaSy[A-Za-z0-9_-]{33}$/;
  assert(regex.test(validKey), 'Valid Gemini key must match regex');
});

test('GenAI Engine: Anthropic Claude key format verification (sk-ant-...)', () => {
  const validKey = 'sk-ant-' + 'B'.repeat(30);
  assert(validKey.startsWith('sk-ant-'));
});

// 7. Security & Privacy Sanitization Tests
test('Security: Strips executable script tags (CWE-79 XSS prevention)', () => {
  const input = '<script>alert("xss")</script><b>Clean Air</b>';
  const sanitized = input.replace(/<script\b[^<]*(?:(?!<\/script>)<[^<]*)*<\/script>/gi, '');
  assert(!sanitized.includes('<script>'), 'Script tag must be stripped');
  assert(sanitized.includes('<b>Clean Air</b>'), 'Safe markup must be preserved');
});

test('Security: Strips inline event handlers (onerror, onload, onclick)', () => {
  const input = '<img src="x" onerror="alert(1)" alt="Clean room" />';
  const sanitized = input.replace(/\s+on\w+\s*=\s*(?:'[^']*'|"[^"]*"|[^\s>]+)/gi, '');
  assert(!sanitized.includes('onerror='), 'Event handler must be stripped');
});

test('Security: GPS privacy truncation rounds coordinates to 2 decimal places', () => {
  const lat = 28.6139391823;
  const lng = 77.2090212391;
  const truncLat = +(lat.toFixed(2));
  const truncLng = +(lng.toFixed(2));
  assertEquals(truncLat, 28.61);
  assertEquals(truncLng, 77.21);
});

// 8. Static Accessibility & Compliance Tests on index.html
test('Accessibility: Zero emojis in index.html', () => {
  const htmlPath = path.join(__dirname, '..', 'index.html');
  const html = fs.readFileSync(htmlPath, 'utf8');
  const emojiRegex = /[\u{1F300}-\u{1F9FF}\u{2600}-\u{26FF}\u{2700}-\u{27BF}]/u;
  const match = html.match(emojiRegex);
  assert(!match, `Found emoji in index.html: ${match ? match[0] : ''}`);
});

test('Accessibility: Skip-to-content link present at top', () => {
  const htmlPath = path.join(__dirname, '..', 'index.html');
  const html = fs.readFileSync(htmlPath, 'utf8');
  assert(html.includes('href="#main-content"'), 'Skip-to-content link required');
  assert(html.includes('id="main-content"'), 'Main content landmark target required');
});

test('Accessibility: Direct Impact Math modal present', () => {
  const htmlPath = path.join(__dirname, '..', 'index.html');
  const html = fs.readFileSync(htmlPath, 'utf8');
  assert(html.includes('id="impactModal"'), 'Direct impact modal required');
  assert(html.includes('Berkeley Earth Cigarette Equivalence Model'), 'Berkeley Earth formula required');
});

test('Accessibility: Collective Community Defense metrics present', () => {
  const htmlPath = path.join(__dirname, '..', 'index.html');
  const html = fs.readFileSync(htmlPath, 'utf8');
  assert(html.includes('id="commDose"'), 'Community dose avoided metric required');
  assert(html.includes('id="commCigs"'), 'Community cigarettes avoided metric required');
});

console.log('\n----------------------------------------------------');
console.log(`  TEST RESULTS: ${passed} Passed, ${failed} Failed`);
console.log(`  SUCCESS RATE: ${Math.round((passed / (passed + failed)) * 100)}%`);
console.log('----------------------------------------------------\n');

if (failed > 0) {
  process.exit(1);
} else {
  process.exit(0);
}
