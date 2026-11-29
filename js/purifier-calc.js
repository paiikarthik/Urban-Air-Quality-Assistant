/**
 * VayuMitra DIY Purifier Sizer
 * Corsi-Rosenthal Box-Fan Purifier CADR and CFM engineering calculator.
 */

export const STANDARD_CEILING_FT = 9.5;
export const TARGET_ACH = 4.5;

export function calculateBoxFanPurifier(roomSqFt) {
  const sqft = Math.max(50, Math.min(800, roomSqFt));
  const volumeFt3 = sqft * STANDARD_CEILING_FT;
  const requiredCfm = Math.round((volumeFt3 * TARGET_ACH) / 60);

  let costInr = 1650;
  let pmDrop = '65-75%';
  if (sqft > 180 && sqft <= 280) {
    costInr = 2100;
    pmDrop = '55-65%';
  } else if (sqft > 280) {
    costInr = 2600;
    pmDrop = '45-55%';
  }

  return {
    roomSqFt: sqft,
    volumeFt3: Math.round(volumeFt3),
    requiredCfm,
    achDelivered: TARGET_ACH,
    costInr,
    estPmDrop: pmDrop
  };
}
