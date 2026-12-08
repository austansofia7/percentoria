/**
 * Real percentage arithmetic. Rounding happens only when a result is displayed.
 * A positive base uses (new − old) / old × 100. A negative start uses
 * (new − old) / |old| × 100 so the sign shows direction, and the detail
 * also gives the plain ratio.
 */

export function parseNumber(raw) {
  if (typeof raw !== "string") return null;
  let trimmed = raw.trim().replace(/−/g, "-").replace(/%/g, "").replace(/\s+/g, "");
  if (trimmed === "") return null;
  const comma = trimmed.lastIndexOf(",");
  const dot = trimmed.lastIndexOf(".");
  if (comma !== -1 && dot !== -1) {
    if (comma > dot) trimmed = trimmed.replace(/\./g, "").replace(",", ".");
    else trimmed = trimmed.replace(/,/g, "");
  } else if (comma !== -1) {
    trimmed = trimmed.replace(",", ".");
  }
  if (!/^[+-]?(?:\d+\.?\d*|\.\d+)$/.test(trimmed)) return null;
  const value = Number(trimmed);
  return Number.isFinite(value) ? value : null;
}

export function formatNumber(value) {
  if (!Number.isFinite(value)) return "";
  const negative = value < 0;
  const abs = Math.abs(value);
  if (abs !== 0 && abs >= 1e15) {
    const exp = abs.toExponential(6).replace(/\.?0+e/, "e").replace(/(\.\d*?)0+e/, "$1e");
    return (negative ? "-" : "") + exp;
  }
  const rounded = Math.round((abs + Number.EPSILON) * 1e6) / 1e6;
  const fixed = rounded.toFixed(6);
  const [whole, fraction] = fixed.split(".");
  const trimmedFraction = fraction.replace(/0+$/, "");
  const grouped = whole.replace(/\B(?=(\d{3})+(?!\d))/g, "\u00a0");
  return (negative ? "-" : "") + grouped + (trimmedFraction ? "," + trimmedFraction : "");
}

function finish(value, unit, detail) {
  return { ok: true, value, unit, detail };
}

function fail(error) {
  return { ok: false, error };
}

/**
 * @param {"of"|"ratio"|"change"|"increase"|"decrease"|"marks"|"difference"} kind
 * @param {string} rawA
 * @param {string} rawB
 */
export function compute(kind, rawA, rawB) {
  const aBlank = String(rawA).trim() === "";
  const bBlank = String(rawB).trim() === "";
  if (aBlank || bBlank) return fail("Mindkét számot add meg.");
  const a = parseNumber(String(rawA));
  const b = parseNumber(String(rawB));
  if (a === null || b === null) return fail("Érvényes számot adj meg.");

  if (kind === "of") {
    const value = (b * a) / 100;
    return finish(value, "", formatNumber(b) + " " + formatNumber(a) + "%-a = " + formatNumber(value));
  }

  if (kind === "ratio") {
    if (b === 0) return fail("A nulla egésznek nincs százaléka.");
    const value = (a / b) * 100;
    return finish(value, "%", formatNumber(a) + " a " + formatNumber(b) + " " + formatNumber(value) + "%-a.");
  }

  if (kind === "change") {
    if (a === 0) return fail("Nulláról induló százalékos változás nem számolható.");
    const plain = ((b - a) / a) * 100;
    const directed = ((b - a) / Math.abs(a)) * 100;
    const value = a < 0 ? directed : plain;
    if (value === 0) {
      return finish(value, "%", formatNumber(a) + " és " + formatNumber(b) + " között nincs változás (0%).");
    }
    const word = value > 0 ? "növekedés" : "csökkenés";
    let detail = formatNumber(a) + " értékről " + formatNumber(b) + " értékre " + formatNumber(Math.abs(value)) + "% " + word + ".";
    if (a < 0) {
      detail += " A kiindulás abszolút értékével osztva " + formatNumber(directed) + "% jön ki. A sima (új − régi) / régi arány " + formatNumber(plain) + "%.";
    }
    return finish(value, "%", detail);
  }

  if (kind === "increase") {
    const value = a * (1 + b / 100);
    return finish(value, "", formatNumber(a) + " + " + formatNumber(b) + "% = " + formatNumber(value));
  }

  if (kind === "decrease") {
    const value = a * (1 - b / 100);
    return finish(value, "", formatNumber(a) + " − " + formatNumber(b) + "% = " + formatNumber(value));
  }

  if (kind === "marks") {
    if (b === 0) return fail("Az összpont nem lehet nulla.");
    if (b < 0) return fail("Az összpont legyen nagyobb nullánál.");
    const value = (a / b) * 100;
    return finish(value, "%", formatNumber(a) + " pont a " + formatNumber(b) + "-ből " + formatNumber(value) + "%.");
  }

  if (kind === "difference") {
    const average = (a + b) / 2;
    if (average === 0) return fail("Ha a két szám átlaga nulla, a százalékos különbség nem számolható.");
    const value = (Math.abs(a - b) / Math.abs(average)) * 100;
    return finish(value, "%", formatNumber(a) + " és " + formatNumber(b) + " eltérése az átlaguk " + formatNumber(value) + "%-a.");
  }

  return fail("Válassz számítást.");
}
