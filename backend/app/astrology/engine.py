"""
Core Vedic Astrology Engine
============================
Wrapper around pyswisseph (Swiss Ephemeris) for computing:
- Julian Day from birth datetime
- Sidereal planetary positions (Lahiri Ayanamsa)
- House cusps and Ascendant
- Nakshatra and Pada for any longitude
"""

import swisseph as swe
from datetime import datetime, date, time
from typing import Dict, List, Optional, Tuple
import pytz

from app.astrology.constants import (
    PLANET_IDS, PLANET_NAMES, RASHI_NAMES, NAKSHATRAS,
    NAKSHATRA_SPAN, PADA_SPAN, RASHIS,
)
from app.config import settings


# ── Initialize Swiss Ephemeris ─────────────────────────────────
# Set the path to ephemeris data files. Falls back to Moshier (built-in)
# if the files are not present.
try:
    swe.set_ephe_path(settings.EPHE_PATH)
except Exception:
    pass  # Use built-in Moshier ephemeris

# Set Lahiri Ayanamsa for all sidereal calculations
swe.set_sid_mode(swe.SIDM_LAHIRI)


# ══════════════════════════════════════════════════════════════
#  JULIAN DAY CALCULATION
# ══════════════════════════════════════════════════════════════

def calculate_julian_day(
    dob: date,
    tob: time,
    timezone_str: str,
) -> float:
    """
    Convert a local birth date/time + timezone into a Julian Day Number (UT).

    Args:
        dob: Date of birth.
        tob: Time of birth.
        timezone_str: IANA timezone string (e.g. "Asia/Kolkata").

    Returns:
        Julian Day number in Universal Time.
    """
    tz = pytz.timezone(timezone_str)
    local_dt = datetime.combine(dob, tob)
    local_dt = tz.localize(local_dt)
    utc_dt = local_dt.astimezone(pytz.utc)

    # Swiss Ephemeris expects decimal hours
    decimal_hour = (
        utc_dt.hour
        + utc_dt.minute / 60.0
        + utc_dt.second / 3600.0
    )

    jd = swe.julday(utc_dt.year, utc_dt.month, utc_dt.day, decimal_hour)
    return jd


# ══════════════════════════════════════════════════════════════
#  AYANAMSA
# ══════════════════════════════════════════════════════════════

def get_ayanamsa(jd: float) -> float:
    """Get the Lahiri Ayanamsa value for a given Julian Day."""
    return swe.get_ayanamsa_ut(jd)


# ══════════════════════════════════════════════════════════════
#  LONGITUDE → RASHI / NAKSHATRA HELPERS
# ══════════════════════════════════════════════════════════════

def longitude_to_rashi(longitude: float) -> Tuple[int, str, float]:
    """
    Convert a sidereal longitude (0–360°) to rashi index, name, and degree within sign.

    Returns:
        (rashi_index 0-11, rashi_name, degree_within_sign)
    """
    longitude = longitude % 360.0
    rashi_index = int(longitude / 30.0)
    degree_in_rashi = round(longitude % 30.0, 4)
    rashi_name = RASHI_NAMES[rashi_index]
    return rashi_index, rashi_name, degree_in_rashi


def longitude_to_nakshatra(longitude: float) -> Tuple[int, str, int]:
    """
    Convert a sidereal longitude to nakshatra index, name, and pada (1-4).

    Returns:
        (nakshatra_index 0-26, nakshatra_name, pada 1-4)
    """
    longitude = longitude % 360.0
    nak_index = int(longitude / NAKSHATRA_SPAN)
    if nak_index >= 27:
        nak_index = 26
    nak_name = NAKSHATRAS[nak_index]["name"]

    # Calculate pada (1-4) within the nakshatra
    offset_in_nak = longitude - (nak_index * NAKSHATRA_SPAN)
    pada = int(offset_in_nak / PADA_SPAN) + 1
    if pada > 4:
        pada = 4

    return nak_index, nak_name, pada


# ══════════════════════════════════════════════════════════════
#  PLANETARY POSITIONS
# ══════════════════════════════════════════════════════════════

def calculate_planet_positions(
    jd: float,
    house_cusps_list: Optional[List[float]] = None,
    ascendant_longitude: Optional[float] = None,
) -> List[Dict]:
    """
    Calculate sidereal positions for all 9 Vedic planets.

    Args:
        jd: Julian Day number.
        house_cusps_list: Precomputed house cusps for house placement.
        ascendant_longitude: Ascendant longitude for whole-sign house calculation.

    Returns:
        List of dicts, one per planet, with full position data.
    """
    flags = swe.FLG_SIDEREAL | swe.FLG_SPEED

    positions = []

    for planet_name, planet_id in PLANET_IDS.items():
        result, ret_flags = swe.calc_ut(jd, planet_id, flags)

        longitude = result[0] % 360.0
        latitude = result[1]
        speed = result[3]
        is_retrograde = speed < 0

        rashi_index, rashi_name, degree_in_rashi = longitude_to_rashi(longitude)
        nak_index, nak_name, pada = longitude_to_nakshatra(longitude)

        # Determine house using whole-sign system
        house = _get_house_whole_sign(longitude, ascendant_longitude) if ascendant_longitude is not None else 1

        positions.append({
            "planet": planet_name,
            "longitude": round(longitude, 4),
            "latitude": round(latitude, 4),
            "rashi": rashi_name,
            "rashi_num": rashi_index + 1,
            "degree_in_rashi": round(degree_in_rashi, 4),
            "nakshatra": nak_name,
            "nakshatra_num": nak_index + 1,
            "pada": pada,
            "house": house,
            "is_retrograde": is_retrograde,
            "speed": round(speed, 6),
        })

    # ── Ketu = 180° from Rahu ──────────────────────────────────
    rahu = next(p for p in positions if p["planet"] == "Rahu")
    ketu_longitude = (rahu["longitude"] + 180.0) % 360.0
    ketu_rashi_idx, ketu_rashi, ketu_deg = longitude_to_rashi(ketu_longitude)
    ketu_nak_idx, ketu_nak, ketu_pada = longitude_to_nakshatra(ketu_longitude)
    ketu_house = _get_house_whole_sign(ketu_longitude, ascendant_longitude) if ascendant_longitude is not None else 1

    positions.append({
        "planet": "Ketu",
        "longitude": round(ketu_longitude, 4),
        "latitude": 0.0,
        "rashi": ketu_rashi,
        "rashi_num": ketu_rashi_idx + 1,
        "degree_in_rashi": round(ketu_deg, 4),
        "nakshatra": ketu_nak,
        "nakshatra_num": ketu_nak_idx + 1,
        "pada": ketu_pada,
        "house": ketu_house,
        "is_retrograde": True,  # Ketu is always retrograde
        "speed": -rahu["speed"],
    })

    return positions


def _get_house_whole_sign(planet_longitude: float, ascendant_longitude: float) -> int:
    """
    Determine the house number (1-12) using the Whole Sign house system.
    House 1 is the sign containing the Ascendant.
    """
    asc_sign = int(ascendant_longitude / 30.0)
    planet_sign = int(planet_longitude / 30.0)
    house = ((planet_sign - asc_sign) % 12) + 1
    return house


# ══════════════════════════════════════════════════════════════
#  HOUSE CUSPS & ASCENDANT
# ══════════════════════════════════════════════════════════════

def calculate_houses_and_ascendant(
    jd: float,
    latitude: float,
    longitude: float,
) -> Tuple[List[Dict], Dict]:
    """
    Calculate house cusps and Ascendant using whole-sign houses.

    Args:
        jd: Julian Day number.
        latitude: Geographic latitude of birth place.
        longitude: Geographic longitude of birth place.

    Returns:
        Tuple of (house_cusp_list, ascendant_data)
    """
    # swe.houses_ex returns (cusps_tuple, ascmc_tuple)
    # cusps_tuple has 13 elements (index 0 unused in some modes, or 1-12)
    # ascmc_tuple: [0]=ASC, [1]=MC, [2]=ARMC, [3]=Vertex, ...
    cusps, ascmc = swe.houses_ex(
        jd, latitude, longitude,
        b'W',  # Whole Sign house system
        swe.FLG_SIDEREAL,
    )

    asc_longitude = ascmc[0] % 360.0
    asc_rashi_idx, asc_rashi, asc_degree = longitude_to_rashi(asc_longitude)
    asc_nak_idx, asc_nak, asc_pada = longitude_to_nakshatra(asc_longitude)

    ascendant_data = {
        "longitude": round(asc_longitude, 4),
        "rashi": asc_rashi,
        "rashi_num": asc_rashi_idx + 1,
        "degree_in_rashi": round(asc_degree, 4),
        "nakshatra": asc_nak,
        "pada": asc_pada,
    }

    # Build house cusps — in whole-sign, each house starts at 0° of its sign
    house_cusps = []
    for i in range(12):
        sign_index = (asc_rashi_idx + i) % 12
        cusp_degree = sign_index * 30.0
        house_cusps.append({
            "house": i + 1,
            "sign": RASHI_NAMES[sign_index],
            "sign_num": sign_index + 1,
            "degree": round(cusp_degree, 4),
        })

    return house_cusps, ascendant_data


# ══════════════════════════════════════════════════════════════
#  FULL CALCULATION ENTRY POINT
# ══════════════════════════════════════════════════════════════

def compute_all_positions(
    dob: date,
    tob: time,
    timezone_str: str,
    latitude: float,
    longitude: float,
) -> Dict:
    """
    Master function: compute all planetary positions, houses, and ascendant.

    Returns a dict with keys:
        - jd: Julian Day
        - ayanamsa: Lahiri ayanamsa value
        - ascendant: Ascendant data
        - houses: List of house cusps
        - planets: List of planet position dicts
    """
    jd = calculate_julian_day(dob, tob, timezone_str)
    ayanamsa = get_ayanamsa(jd)

    house_cusps, ascendant = calculate_houses_and_ascendant(jd, latitude, longitude)
    asc_longitude = ascendant["longitude"]

    planets = calculate_planet_positions(jd, ascendant_longitude=asc_longitude)

    return {
        "jd": jd,
        "ayanamsa": round(ayanamsa, 6),
        "ascendant": ascendant,
        "houses": house_cusps,
        "planets": planets,
    }
