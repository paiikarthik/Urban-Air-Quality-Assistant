/**
 * VayuMitra Air Quality & Inversion Engine
 * Official CPCB India breakpoints and diurnal thermal mixing window calculation.
 */

export const PM25_BREAKPOINTS = [
  [0, 30, 0, 50],
  [30, 60, 51, 100],
  [60, 90, 101, 200],
  [90, 120, 201, 300],
  [120, 250, 301, 400],
  [250, 380, 401, 500]
];

export function calculateNaqi(pm25) {
  if (pm25 <= 0) return 0;
  for (const [cLo, cHi, iLo, iHi] of PM25_BREAKPOINTS) {
    if (pm25 <= cHi) {
      return Math.round(((iHi - iLo) / (cHi - cLo)) * (pm25 - cLo) + iLo);
    }
  }
  return 500;
}

export function getNaqiCategory(aqi) {
  if (aqi <= 50)  return { label: 'Good',         color: 'emerald', grap: 'Normal Air' };
  if (aqi <= 100) return { label: 'Satisfactory', color: 'lime',    grap: 'Normal Air' };
  if (aqi <= 200) return { label: 'Moderate',     color: 'amber',   grap: 'Dust Watch' };
  if (aqi <= 300) return { label: 'Poor',         color: 'orange',  grap: 'GRAP Stage I-II' };
  if (aqi <= 400) return { label: 'Very Poor',    color: 'rose',    grap: 'GRAP Stage III' };
  return           { label: 'Severe',       color: 'red',     grap: 'GRAP Stage IV (Emergency)' };
}

export function findThermalMixingWindow(hourlyPm25) {
  if (!hourlyPm25 || hourlyPm25.length < 24) {
    return { startHr: 13, endHr: 16, minPm25: 140 };
  }
  let bestStart = 13;
  let minAvg = Infinity;
  for (let h = 11; h <= 15; h++) {
    const avg = (hourlyPm25[h] + hourlyPm25[h + 1] + hourlyPm25[h + 2]) / 3;
    if (avg < minAvg) {
      minAvg = avg;
      bestStart = h;
    }
  }
  return {
    startHr: bestStart,
    endHr: bestStart + 3,
    minPm25: Math.round(minAvg)
  };
}
