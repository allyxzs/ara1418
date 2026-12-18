"""ARA 1418 Comet Watch — core planning math (stdlib only)."""
import math

DEMO_ITEMS = [
    {"name": "C/2026 A1 (Fictional)", "abs_mag": 6.0, "slope_n": 4.0, "r_au": 1.0,
     "delta_au": 0.7, "elongation_deg": 110, "moon_illum": 0.15},
    {"name": "C/2025 K2 (Fictional)", "abs_mag": 8.5, "slope_n": 3.5, "r_au": 1.3,
     "delta_au": 1.0, "elongation_deg": 85, "moon_illum": 0.4},
    {"name": "12P/Fictional", "abs_mag": 10.0, "slope_n": 4.0, "r_au": 0.95,
     "delta_au": 1.3, "elongation_deg": 50, "moon_illum": 0.85},
]

def _num(item, key):
    v = item.get(key)
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise ValueError("field %s must be a number" % key)
    return float(v)

def apparent_magnitude(abs_mag, slope_n, r_au, delta_au):
    """Classic comet law: m = H + 5*log10(delta) + 2.5*n*log10(r)."""
    if r_au <= 0 or delta_au <= 0:
        raise ValueError("distances r and delta must be positive (AU)")
    return abs_mag + 5.0 * math.log10(delta_au) + 2.5 * slope_n * math.log10(r_au)

def tail_degrees(magnitude, r_au, delta_au):
    """Rough planning heuristic: brighter and closer comets grow longer tails."""
    activity = max(0.0, 12.0 - magnitude)
    tail = 0.55 * activity / max(delta_au, 0.2) * (1.0 / max(r_au, 0.3)) ** 0.5
    return round(min(tail, 30.0), 2)

def visibility_score(magnitude, elongation_deg, moon_illum):
    """0-100: brightness base, penalised by solar proximity and moonlight."""
    if not 0.0 <= moon_illum <= 1.0:
        raise ValueError("moon_illum must be between 0 and 1")
    if not 0.0 <= elongation_deg <= 180.0:
        raise ValueError("elongation_deg must be between 0 and 180")
    score = 100.0 - 9.0 * max(0.0, magnitude - 2.0)
    if elongation_deg < 60.0:
        score -= (60.0 - elongation_deg) * 1.1
    score -= moon_illum * 22.0
    return round(max(0.0, min(100.0, score)), 1)

def verdict(magnitude, elongation_deg, score):
    if elongation_deg < 25.0 or score < 15.0:
        return "too_faint"
    if magnitude <= 5.5 and score >= 55.0:
        return "naked_eye"
    if magnitude <= 9.0 and score >= 35.0:
        return "binoculars"
    if magnitude <= 13.0:
        return "telescope"
    return "too_faint"

def plan_one(item):
    if not isinstance(item, dict):
        raise ValueError("each comet must be an object")
    name = str(item.get("name") or "Unnamed comet")
    h = _num(item, "abs_mag"); n = _num(item, "slope_n")
    r = _num(item, "r_au"); delta = _num(item, "delta_au")
    elong = _num(item, "elongation_deg"); moon = _num(item, "moon_illum")
    mag = apparent_magnitude(h, n, r, delta)
    tail = tail_degrees(mag, r, delta)
    score = visibility_score(mag, elong, moon)
    return {"name": name, "magnitude": round(mag, 2), "tail_deg": tail,
            "score": score, "verdict": verdict(mag, elong, score), "hero": tail}

def plan(items):
    if not isinstance(items, list) or not items:
        raise ValueError("items must be a non-empty list")
    rows = [plan_one(i) for i in items]
    rows.sort(key=lambda r: -r["score"])
    return {"rows": rows, "summary": {
        "count": len(rows),
        "brightest_mag": min(r["magnitude"] for r in rows),
        "best_score": max(r["score"] for r in rows)}}

def demo():
    return plan([dict(i) for i in DEMO_ITEMS])

def grafico_svg():
    data = demo()["rows"]
    mx = max(r["tail_deg"] for r in data) or 1.0
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 360">',
             '<rect width="760" height="360" fill="#0a1626"/>',
             '<text x="30" y="40" font-family="sans-serif" font-size="20" fill="#eef6ff">'
             'ARA 1418 Comet Watch — estimated tail (degrees)</text>']
    for i, r in enumerate(data):
        y = 80 + i * 86; w = 480.0 * r["tail_deg"] / mx
        parts.append('<text x="30" y="%d" font-family="sans-serif" font-size="15" fill="#b9d2e8">%s</text>' % (y + 22, r["name"]))
        parts.append('<rect x="230" y="%d" width="%.1f" height="30" rx="8" fill="#67e8f9"/>' % (y, w))
        parts.append('<text x="%.1f" y="%d" font-family="sans-serif" font-size="15" fill="#eef6ff">%.2f° · mag %.2f</text>'
                     % (242 + w, y + 22, r["tail_deg"], r["magnitude"]))
    parts.append('</svg>')
    return "\n".join(parts) + "\n"
