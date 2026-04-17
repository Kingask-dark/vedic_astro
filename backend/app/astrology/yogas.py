"""
Yoga & Dosha Detection Module
==============================
Detects classical Vedic yogas and doshas from planetary positions.
"""

from typing import Dict, List
from app.astrology.constants import (
    KENDRA_HOUSES,
    TRIKONA_HOUSES,
    EXALTATION,
    DEBILITATION,
    OWN_SIGNS,
    DIRECTIONAL_STRENGTH,
)


# ══════════════════════════════════════════════════════════════
#  MAIN YOGA DETECTOR
# ══════════════════════════════════════════════════════════════

def detect_yogas(planet_positions: List[Dict], ascendant: Dict) -> List[Dict]:
    """
    Detect multiple classical Vedic yogas from the birth chart.

    Args:
        planet_positions: List of planet position dicts from engine.
        ascendant: Ascendant data dict.

    Returns:
        List of yoga result dicts.
    """
    yogas: List[Dict] = []
    planets = {p["planet"]: p for p in planet_positions}

    # Build a lookup: house_number → list of planet names
    house_planets: Dict[int, List[str]] = {}
    for p in planet_positions:
        h = p["house"]
        house_planets.setdefault(h, []).append(p["planet"])

    # ── Gajakesari Yoga ────────────────────────────────────────
    # Jupiter in a kendra (1,4,7,10) from Moon
    moon_house = planets["Moon"]["house"]
    jupiter_house = planets["Jupiter"]["house"]
    diff = ((jupiter_house - moon_house) % 12)
    is_gajakesari = diff in [0, 3, 6, 9]
    yogas.append({
        "name": "Gajakesari Yoga",
        "category": "Wealth & Wisdom",
        "is_present": is_gajakesari,
        "description": "Jupiter in a kendra from Moon. Grants wisdom, wealth, and reputation." if is_gajakesari
            else "Jupiter is not in a kendra from Moon. Gajakesari Yoga is absent.",
        "strength": "Strong" if is_gajakesari else None,
    })

    # ── Budhaditya Yoga ────────────────────────────────────────
    # Sun and Mercury in the same house
    sun_house = planets["Sun"]["house"]
    mercury_house = planets["Mercury"]["house"]
    is_budhaditya = sun_house == mercury_house
    yogas.append({
        "name": "Budhaditya Yoga",
        "category": "Intelligence",
        "is_present": is_budhaditya,
        "description": "Sun and Mercury conjunct. Grants sharp intellect and communication skills." if is_budhaditya
            else "Sun and Mercury are not conjunct. Budhaditya Yoga is absent.",
        "strength": "Strong" if is_budhaditya else None,
    })

    # ── Pancha Mahapurusha Yogas ───────────────────────────────
    # Mars/Mercury/Jupiter/Venus/Saturn in own or exalted sign in a kendra from Lagna
    mahapurusha_planets = {
        "Mars": "Ruchaka Yoga",
        "Mercury": "Bhadra Yoga",
        "Jupiter": "Hamsa Yoga",
        "Venus": "Malavya Yoga",
        "Saturn": "Shasha Yoga",
    }

    for pname, yoga_name in mahapurusha_planets.items():
        p = planets[pname]
        rashi_idx = p["rashi_num"] - 1  # 0-based
        house = p["house"]
        in_kendra = (house - 1) in KENDRA_HOUSES  # Convert to 0-based
        in_own = rashi_idx in OWN_SIGNS.get(pname, [])
        in_exalted = rashi_idx == EXALTATION.get(pname, -1)
        is_present = in_kendra and (in_own or in_exalted)

        yogas.append({
            "name": yoga_name,
            "category": "Pancha Mahapurusha",
            "is_present": is_present,
            "description": f"{pname} in own/exalted sign in a kendra house. Grants exceptional qualities."
                if is_present else f"{pname} does not form {yoga_name}.",
            "strength": "Strong" if is_present else None,
        })

    # ── Dhana Yoga (simplified) ────────────────────────────────
    # Lords of houses 2 and 11 in mutual kendras or trikonas
    # Simplified: check if planets in 2nd and 11th house are benefics
    benefics = {"Jupiter", "Venus", "Mercury", "Moon"}
    h2_planets = set(house_planets.get(2, []))
    h11_planets = set(house_planets.get(11, []))
    has_dhana = bool(h2_planets & benefics) and bool(h11_planets & benefics)
    yogas.append({
        "name": "Dhana Yoga",
        "category": "Wealth",
        "is_present": has_dhana,
        "description": "Benefic planets in 2nd and 11th houses indicate wealth accumulation."
            if has_dhana else "Dhana Yoga conditions not met in this chart.",
        "strength": "Moderate" if has_dhana else None,
    })

    # ── Raj Yoga (simplified) ─────────────────────────────────
    # Lord of a kendra in a trikona, or lord of a trikona in a kendra
    kendra_planet_set = set()
    trikona_planet_set = set()
    for p in planet_positions:
        h0 = p["house"] - 1
        if h0 in KENDRA_HOUSES:
            kendra_planet_set.add(p["planet"])
        if h0 in TRIKONA_HOUSES:
            trikona_planet_set.add(p["planet"])
    has_raj = bool(kendra_planet_set & benefics) and bool(trikona_planet_set & benefics)
    yogas.append({
        "name": "Raj Yoga",
        "category": "Power & Authority",
        "is_present": has_raj,
        "description": "Benefic planets in kendras and trikonas create Raj Yoga for authority and success."
            if has_raj else "Raj Yoga conditions not strongly formed.",
        "strength": "Strong" if has_raj else None,
    })

    # ── Manglik Dosha ─────────────────────────────────────────
    manglik_result = detect_manglik(planets["Mars"]["house"])
    yogas.append(manglik_result)

    # ── Kal Sarp Dosha ────────────────────────────────────────
    kalsarp_result = detect_kalsarp(planets, planet_positions)
    yogas.append(kalsarp_result)

    return yogas


# ══════════════════════════════════════════════════════════════
#  MANGLIK DETECTION
# ══════════════════════════════════════════════════════════════

def detect_manglik(mars_house: int) -> Dict:
    """
    Detect Manglik (Mangal) Dosha.

    Mars in houses 1, 2, 4, 7, 8, or 12 from the Ascendant causes Manglik Dosha.

    Args:
        mars_house: House number of Mars (1–12).

    Returns:
        Yoga result dict.
    """
    manglik_houses = {1, 2, 4, 7, 8, 12}
    is_manglik = mars_house in manglik_houses

    return {
        "name": "Manglik Dosha",
        "category": "Dosha",
        "is_present": is_manglik,
        "description": f"Mars is in house {mars_house}. {'Manglik Dosha is present — may affect marriage compatibility.' if is_manglik else 'Mars placement does not cause Manglik Dosha.'}",
        "strength": "Active" if is_manglik else None,
    }


# ══════════════════════════════════════════════════════════════
#  KAL SARP DOSHA DETECTION
# ══════════════════════════════════════════════════════════════

def detect_kalsarp(planets: Dict, planet_positions: List[Dict]) -> Dict:
    """
    Detect Kal Sarp Dosha.

    All 7 planets (Sun through Saturn) must be hemmed between
    the Rahu-Ketu axis (i.e., all on one side).

    Args:
        planets: Dict of planet_name → position data.
        planet_positions: Full list for iteration.

    Returns:
        Yoga result dict.
    """
    rahu_house = planets["Rahu"]["house"]
    ketu_house = planets["Ketu"]["house"]

    # Determine the arc from Rahu to Ketu (clockwise)
    if rahu_house <= ketu_house:
        rahu_to_ketu = set(range(rahu_house, ketu_house + 1))
    else:
        rahu_to_ketu = set(range(rahu_house, 13)) | set(range(1, ketu_house + 1))

    # Check if ALL other planets are within this arc
    other_planets = [p for p in planet_positions if p["planet"] not in ("Rahu", "Ketu")]
    all_in_arc = all(p["house"] in rahu_to_ketu for p in other_planets)

    # Also check the reverse arc
    ketu_to_rahu = set(range(1, 13)) - rahu_to_ketu | {rahu_house, ketu_house}
    all_in_reverse = all(p["house"] in ketu_to_rahu for p in other_planets)

    is_kalsarp = all_in_arc or all_in_reverse

    return {
        "name": "Kal Sarp Dosha",
        "category": "Dosha",
        "is_present": is_kalsarp,
        "description": "All planets are hemmed between the Rahu-Ketu axis. Kal Sarp Dosha is present."
            if is_kalsarp else "Planets are not confined between Rahu-Ketu. Kal Sarp Dosha is absent.",
        "strength": "Strong" if is_kalsarp else None,
    }


# ══════════════════════════════════════════════════════════════
#  SHADBALA (SIMPLIFIED)
# ══════════════════════════════════════════════════════════════

def calculate_shadbala_basic(planet_positions: List[Dict]) -> List[Dict]:
    """
    Simplified Shadbala (six-fold strength) scoring.

    This is a basic implementation covering:
    - Positional Strength (Sthana Bala): exalted=60, own=45, friend=30, neutral=15, enemy=5, debilitated=0
    - Directional Strength (Dig Bala): max 60 if planet is in its directional strength house

    Full Shadbala requires 6 categories and complex calculations.
    This is a simplified scoring for informational purposes.

    Returns:
        List of Shadbala score dicts.
    """
    results: List[Dict] = []

    for planet in planet_positions:
        pname = planet["planet"]
        rashi_idx = planet["rashi_num"] - 1
        house_0 = planet["house"] - 1

        # ── Positional Strength ────────────────────────────────
        if rashi_idx == EXALTATION.get(pname, -1):
            positional = 60.0
        elif rashi_idx == DEBILITATION.get(pname, -1):
            positional = 5.0
        elif rashi_idx in OWN_SIGNS.get(pname, []):
            positional = 45.0
        else:
            positional = 20.0  # Neutral

        # ── Directional Strength ───────────────────────────────
        dig_house = DIRECTIONAL_STRENGTH.get(pname, -1)
        if dig_house >= 0:
            distance = abs(house_0 - dig_house)
            if distance > 6:
                distance = 12 - distance
            directional = max(0.0, 60.0 - (distance * 10.0))
        else:
            directional = 15.0

        total = round(positional + directional, 1)
        is_strong = total >= 60.0

        results.append({
            "planet": pname,
            "total_score": total,
            "positional": positional,
            "directional": round(directional, 1),
            "is_strong": is_strong,
        })

    return results
