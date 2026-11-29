/**
 * VayuMitra Impact Model
 * Inhaled dosage math, Berkeley Earth cigarette translation, and commute emissions.
 */

export const BERKELEY_EARTH_CIG_UG = 260.0;

export function calculateInhaledDose(ambientPm25, indoorPm25, hours, breathingRate = 0.55, filterEff = 0.85, profile = {}) {
  const deltaC = Math.max(0, ambientPm25 - indoorPm25);
  let sens = 1.0;
  if (profile.kids) sens *= 1.15;
  if (profile.elderly) sens *= 1.15;
  if (profile.asthma) sens *= 1.25;

  return Math.round(deltaC * breathingRate * hours * filterEff * sens);
}

export function calculateCigarettes(doseUg) {
  if (doseUg <= 0) return 0.0;
  return Number((doseUg / BERKELEY_EARTH_CIG_UG).toFixed(1));
}

export function calculateCommuteImpact(km, mode, ambientPm25) {
  const modes = {
    two_wheeler: { label: 'Two-Wheeler', roadMult: 1.60, speed: 25, co2Km: 0.045, protection: 0.15 },
    car_petrol:  { label: 'Solo Car',    roadMult: 0.55, speed: 22, co2Km: 0.170, protection: 0.65 },
    carpool_3:   { label: 'Carpool',     roadMult: 0.45, speed: 22, co2Km: 0.056, protection: 0.65 },
    metro:       { label: 'Metro',       roadMult: 0.20, speed: 28, co2Km: 0.020, protection: 0.85 }
  };
  const cfg = modes[mode] || modes.two_wheeler;
  const tripHours = km / cfg.speed;
  const tripDose = Math.round(ambientPm25 * cfg.roadMult * 1.1 * tripHours * (1 - cfg.protection));
  const monthlyCo2 = Number((cfg.co2Km * km * 22).toFixed(1));

  return {
    label: cfg.label,
    tripHours: Number(tripHours.toFixed(2)),
    tripDoseUg: tripDose,
    monthlyCo2Kg: monthlyCo2
  };
}
