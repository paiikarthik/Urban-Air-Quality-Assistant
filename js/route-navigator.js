/**
 * VayuMitra Google Maps Clean Route Navigator
 * URL generation and comparative corridor exposure evaluation.
 */

export function buildGoogleMapsUrl(origin, destination, travelMode = 'transit') {
  const o = encodeURIComponent(origin.trim() || 'Anand Vihar, Delhi');
  const d = encodeURIComponent(destination.trim() || 'Connaught Place, New Delhi');
  const m = ['transit', 'driving', 'bicycling', 'walking'].includes(travelMode) ? travelMode : 'transit';
  return `https://www.google.com/maps/dir/?api=1&origin=${o}&destination=${d}&travelmode=${m}`;
}

export function buildGoogleMapsEmbedUrl(origin, destination, travelMode = 'transit') {
  const o = encodeURIComponent(origin.trim() || 'Anand Vihar, Delhi');
  const d = encodeURIComponent(destination.trim() || 'Connaught Place, New Delhi');
  const dirflgMap = { transit: 'r', driving: 'd', bicycling: 'b', walking: 'w' };
  const dirflg = dirflgMap[travelMode] || 'r';
  return `https://maps.google.com/maps?saddr=${o}&daddr=${d}&dirflg=${dirflg}&output=embed`;
}

export function evaluateRouteExposure(ambientPm25, distanceKm = 16, travelMode = 'transit') {
  // Highway chokepoint: 2.8x exposure, 22 km/h avg speed
  const hrsA = distanceKm / 22.0;
  const doseA = Math.round(ambientPm25 * 2.8 * hrsA * 1.15 * 0.85);

  // Clean corridor / Metro: 0.6x exposure, 28 km/h, filtered coach
  const hrsB = distanceKm / 28.0;
  const protection = travelMode === 'transit' ? 0.40 : 0.70;
  const doseB = Math.round(ambientPm25 * 0.60 * hrsB * 0.85 * protection);

  const saved = Math.max(0, doseA - doseB);
  const reductionPct = Math.round((saved / Math.max(1, doseA)) * 100);

  return {
    doseA,
    doseB,
    saved,
    reductionPct
  };
}
