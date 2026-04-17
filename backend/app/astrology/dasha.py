"""
Vimshottari Dasha Calculator
=============================
Computes Mahadasha and Antardasha periods based on the Moon's
sidereal longitude at birth.
"""

from datetime import datetime, timedelta, date, timezone
from typing import Dict, List

from app.astrology.constants import (
    DASHA_SEQUENCE,
    DASHA_YEARS,
    NAKSHATRA_SPAN,
    NAKSHATRAS,
    TOTAL_DASHA_YEARS,
)


def calculate_vimshottari_dasha(
    moon_longitude: float,
    birth_date: date,
) -> List[Dict]:
    """
    Calculate the complete Vimshottari Dasha timeline for a birth chart.

    Algorithm:
        1. Find the Janma Nakshatra (birth star) from the Moon's longitude.
        2. Determine the Nakshatra lord → starting Mahadasha planet.
        3. Calculate how much of the first Mahadasha has already elapsed.
        4. Build the full sequence of 9 Mahadashas with start/end dates.
        5. For each Mahadasha, compute Antardasha sub-periods.

    Args:
        moon_longitude: Sidereal longitude of the Moon (0–360°).
        birth_date: Date of birth.

    Returns:
        List of Mahadasha dicts with nested Antardasha sub-periods.
    """
    moon_longitude = moon_longitude % 360.0

    # Step 1: Determine Janma Nakshatra
    nak_index = int(moon_longitude / NAKSHATRA_SPAN)
    if nak_index >= 27:
        nak_index = 26

    # Step 2: Nakshatra lord determines the starting Mahadasha
    nak_lord = NAKSHATRAS[nak_index]["lord"]

    # Find the lord's position in the Dasha sequence
    start_dasha_index = DASHA_SEQUENCE.index(nak_lord)

    # Step 3: Calculate balance of the first Mahadasha
    traversed_in_nak = moon_longitude - (nak_index * NAKSHATRA_SPAN)
    remaining_ratio = (NAKSHATRA_SPAN - traversed_in_nak) / NAKSHATRA_SPAN
    first_dasha_total_years = DASHA_YEARS[nak_lord]
    first_dasha_balance_years = remaining_ratio * first_dasha_total_years

    # Step 4: Build the 9 Mahadasha periods
    now = datetime.now(timezone.utc).date()
    birth_dt = datetime.combine(birth_date, datetime.min.time())
    mahadashas: List[Dict] = []
    current_start = birth_dt

    for i in range(9):
        dasha_index = (start_dasha_index + i) % 9
        planet = DASHA_SEQUENCE[dasha_index]

        if i == 0:
            duration_years = first_dasha_balance_years
        else:
            duration_years = DASHA_YEARS[planet]

        duration_days = duration_years * 365.25
        end_dt = current_start + timedelta(days=duration_days)

        # Check if this is the currently running Mahadasha
        is_current = (current_start.date() if isinstance(current_start, datetime) else current_start) <= now <= (end_dt.date() if isinstance(end_dt, datetime) else end_dt)

        # Step 5: Calculate Antardashas within this Mahadasha
        sub_periods = _calculate_antardashas(
            planet, dasha_index, current_start, duration_days, now
        )

        mahadashas.append({
            "planet": planet,
            "start_date": (current_start.date() if isinstance(current_start, datetime) else current_start).isoformat(),
            "end_date": (end_dt.date() if isinstance(end_dt, datetime) else end_dt).isoformat(),
            "duration_years": round(duration_years, 2),
            "is_current": is_current,
            "sub_periods": sub_periods,
        })

        current_start = end_dt

    return mahadashas


def _calculate_antardashas(
    mahadasha_planet: str,
    mahadasha_index: int,
    mahadasha_start: datetime,
    mahadasha_duration_days: float,
    now: date,
) -> List[Dict]:
    """
    Calculate Antardasha (sub-periods) within a Mahadasha.

    The Antardasha sequence starts from the Mahadasha lord and follows
    the standard Vimshottari order. Each Antardasha's duration is
    proportional to: (Mahadasha years × Antardasha years) / 120.

    Args:
        mahadasha_planet: The Mahadasha lord planet name.
        mahadasha_index: Index of the Mahadasha lord in DASHA_SEQUENCE.
        mahadasha_start: Start datetime of the Mahadasha.
        mahadasha_duration_days: Total duration of the Mahadasha in days.
        now: Current date for marking the active Antardasha.

    Returns:
        List of Antardasha dicts.
    """
    mahadasha_years = DASHA_YEARS[mahadasha_planet]
    sub_periods: List[Dict] = []
    sub_start = mahadasha_start

    for i in range(9):
        sub_index = (mahadasha_index + i) % 9
        sub_planet = DASHA_SEQUENCE[sub_index]
        sub_years = DASHA_YEARS[sub_planet]

        # Antardasha duration = (Mahadasha years × Antardasha years) / 120
        # But scaled to the actual mahadasha duration (which may be partial for the first one)
        proportion = (mahadasha_years * sub_years) / TOTAL_DASHA_YEARS
        actual_proportion = proportion / mahadasha_years  # Fraction of this mahadasha
        sub_duration_days = actual_proportion * mahadasha_duration_days

        sub_end = sub_start + timedelta(days=sub_duration_days)

        sub_start_date = sub_start.date() if isinstance(sub_start, datetime) else sub_start
        sub_end_date = sub_end.date() if isinstance(sub_end, datetime) else sub_end
        is_current = sub_start_date <= now <= sub_end_date

        sub_periods.append({
            "planet": sub_planet,
            "start_date": sub_start_date.isoformat(),
            "end_date": sub_end_date.isoformat(),
            "duration_days": round(sub_duration_days, 1),
            "is_current": is_current,
        })

        sub_start = sub_end

    return sub_periods
