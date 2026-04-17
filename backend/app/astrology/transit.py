"""
Gochar (Transit) Calculator
============================
Computes current planetary transits and their effects
relative to the birth Moon sign.
"""

import swisseph as swe
from datetime import datetime, timezone
from typing import Dict, List

from app.astrology.constants import PLANET_IDS, RASHI_NAMES, NAKSHATRAS, NAKSHATRA_SPAN
from app.astrology.engine import longitude_to_rashi, longitude_to_nakshatra


def calculate_current_transits() -> List[Dict]:
    """
    Calculate current (now) sidereal positions for all planets.

    Returns:
        List of planet transit dicts with sign, degree, nakshatra, and retrograde status.
    """
    now = datetime.now(timezone.utc)
    decimal_hour = now.hour + now.minute / 60.0 + now.second / 3600.0
    jd = swe.julday(now.year, now.month, now.day, decimal_hour)

    flags = swe.FLG_SIDEREAL | swe.FLG_SPEED
    transits = []

    for planet_name, planet_id in PLANET_IDS.items():
        result, _ = swe.calc_ut(jd, planet_id, flags)
        longitude = result[0] % 360.0
        speed = result[3]
        is_retrograde = speed < 0

        rashi_idx, rashi_name, degree = longitude_to_rashi(longitude)
        nak_idx, nak_name, pada = longitude_to_nakshatra(longitude)

        transits.append({
            "planet": planet_name,
            "longitude": round(longitude, 4),
            "rashi": rashi_name,
            "rashi_num": rashi_idx + 1,
            "degree_in_rashi": round(degree, 4),
            "nakshatra": nak_name,
            "pada": pada,
            "is_retrograde": is_retrograde,
        })

    # Add Ketu
    rahu = next(t for t in transits if t["planet"] == "Rahu")
    ketu_long = (rahu["longitude"] + 180.0) % 360.0
    ketu_rashi_idx, ketu_rashi, ketu_deg = longitude_to_rashi(ketu_long)
    ketu_nak_idx, ketu_nak, ketu_pada = longitude_to_nakshatra(ketu_long)
    transits.append({
        "planet": "Ketu",
        "longitude": round(ketu_long, 4),
        "rashi": ketu_rashi,
        "rashi_num": ketu_rashi_idx + 1,
        "degree_in_rashi": round(ketu_deg, 4),
        "nakshatra": ketu_nak,
        "pada": ketu_pada,
        "is_retrograde": True,
    })

    return transits


def calculate_gochar(birth_moon_sign_num: int) -> List[Dict]:
    """
    Calculate Gochar (transit) effects relative to the birth Moon sign.

    For each transiting planet, determines the house number it occupies 
    from the birth Moon sign and provides a basic effect interpretation.

    Args:
        birth_moon_sign_num: Moon's rashi number (1-12) at birth.

    Returns:
        List of transit effect dicts.
    """
    current_transits = calculate_current_transits()
    gochar_results = []

    # Basic transit interpretations per house from Moon
    transit_effects = {
        1: "Challenging period — may cause health or mental stress.",
        2: "Financial gains possible — good for family matters.",
        3: "Victory and courage — favorable for initiatives.",
        4: "Domestic challenges — may cause unease.",
        5: "Obstacles — challenges with children or investments.",
        6: "Very favorable — victory over enemies and good health.",
        7: "Mixed results — travel or partnership changes.",
        8: "Difficult period — health concerns possible.",
        9: "Favorable — spiritual growth and luck.",
        10: "Professional challenges — but can bring recognition.",
        11: "Highly favorable — gains, success, and fulfillment.",
        12: "Expenses — losses possible, but spiritual growth.",
    }

    birth_sign_0 = birth_moon_sign_num - 1  # 0-based

    for transit in current_transits:
        transit_sign_0 = transit["rashi_num"] - 1
        house_from_moon = ((transit_sign_0 - birth_sign_0) % 12) + 1

        gochar_results.append({
            "planet": transit["planet"],
            "transit_sign": transit["rashi"],
            "house_from_moon": house_from_moon,
            "is_retrograde": transit["is_retrograde"],
            "effect": transit_effects.get(house_from_moon, ""),
        })

    return gochar_results
