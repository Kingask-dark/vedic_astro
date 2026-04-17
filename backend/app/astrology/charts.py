"""
Chart Builder Module
====================
Constructs Rashi (D1) and Navamsa (D9) chart data structures
suitable for front-end rendering.
"""

from typing import Dict, List
from app.astrology.constants import RASHI_NAMES, PLANET_ABBREV


def build_rashi_chart(
    planet_positions: List[Dict],
    ascendant_data: Dict,
) -> List[Dict]:
    """
    Build the Rashi (D1) chart — map each planet to its house.

    Args:
        planet_positions: List of planet position dicts from engine.
        ascendant_data: Ascendant data dict.

    Returns:
        List of 12 house dicts, each with house_num, sign, and planet abbreviations.
    """
    asc_sign_index = ascendant_data["rashi_num"] - 1  # 0-based

    # Initialize 12 houses
    chart: List[Dict] = []
    for i in range(12):
        sign_index = (asc_sign_index + i) % 12
        chart.append({
            "house_num": i + 1,
            "sign": RASHI_NAMES[sign_index],
            "planets": [],
        })

    # Place planets into houses
    for planet in planet_positions:
        house_index = planet["house"] - 1  # 0-based
        abbrev = PLANET_ABBREV.get(planet["planet"], planet["planet"][:2])
        if planet["is_retrograde"] and planet["planet"] not in ("Rahu", "Ketu"):
            abbrev += "(R)"
        chart[house_index]["planets"].append(abbrev)

    return chart


def get_navamsa_sign_index(longitude: float) -> int:
    """
    Calculate the Navamsa (D9) sign for a given sidereal longitude.

    The Navamsa divides each sign (30°) into 9 equal parts of 3°20' each.
    Each part maps to a successive sign starting from the movable sign
    of the same element.

    Formula: navamsa_sign = (int(longitude / 3.3333)) % 12
    """
    navamsa_index = int(longitude / (40.0 / 12.0))  # 3.3333°
    return navamsa_index % 12


def build_navamsa_chart(
    planet_positions: List[Dict],
    ascendant_data: Dict,
) -> List[Dict]:
    """
    Build the Navamsa (D9) chart.

    Each planet's sidereal longitude is converted to its Navamsa sign,
    and houses are computed relative to the Navamsa Ascendant.

    Returns:
        List of 12 house dicts for the D9 chart.
    """
    # Compute Navamsa ascendant sign
    asc_navamsa_sign = get_navamsa_sign_index(ascendant_data["longitude"])

    # Initialize 12 houses
    chart: List[Dict] = []
    for i in range(12):
        sign_index = (asc_navamsa_sign + i) % 12
        chart.append({
            "house_num": i + 1,
            "sign": RASHI_NAMES[sign_index],
            "planets": [],
        })

    # Place planets
    for planet in planet_positions:
        planet_navamsa_sign = get_navamsa_sign_index(planet["longitude"])
        house = ((planet_navamsa_sign - asc_navamsa_sign) % 12)
        abbrev = PLANET_ABBREV.get(planet["planet"], planet["planet"][:2])
        if planet["is_retrograde"] and planet["planet"] not in ("Rahu", "Ketu"):
            abbrev += "(R)"
        chart[house]["planets"].append(abbrev)

    return chart
