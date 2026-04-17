"""
Kundali Service
================
Orchestrates the astrology engine to generate, store, and retrieve Kundali data.
"""

import uuid
from datetime import datetime, time as dtime
from typing import List, Optional
from uuid import UUID

from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status

from app.models.kundali import Kundali
from app.schemas.kundali import KundaliInput
from app.astrology.engine import compute_all_positions
from app.astrology.charts import build_rashi_chart, build_navamsa_chart
from app.astrology.dasha import calculate_vimshottari_dasha
from app.astrology.yogas import detect_yogas, calculate_shadbala_basic
from app.astrology.constants import NAKSHATRAS, NAKSHATRA_SPAN, ASHTAKOOT_CATEGORIES, NADI_MAP, GANA_MAP, YONI_MAP, VARNA_MAP


def _parse_time(time_str: str) -> dtime:
    """Parse a time string in HH:MM or HH:MM:SS format."""
    parts = time_str.strip().split(":")
    hour = int(parts[0])
    minute = int(parts[1]) if len(parts) > 1 else 0
    second = int(parts[2]) if len(parts) > 2 else 0
    return dtime(hour, minute, second)


async def generate_kundali(data: KundaliInput, user_id: UUID, db: AsyncSession) -> dict:
    """
    Generate a complete Vedic Kundali.

    Steps:
        1. Parse birth time and compute Julian Day
        2. Calculate all planetary positions via Swiss Ephemeris
        3. Build Rashi (D1) and Navamsa (D9) charts
        4. Compute Vimshottari Dasha periods
        5. Detect Yogas and Doshas
        6. Calculate basic Shadbala
        7. Persist to database
        8. Return complete result

    Args:
        data: Validated Kundali input data.
        user_id: ID of the authenticated user.
        db: Async database session.

    Returns:
        Complete Kundali response dict.
    """
    tob = _parse_time(data.time_of_birth)

    # ── Step 1-2: Core astronomical calculations ──────────────
    try:
        all_data = compute_all_positions(
            dob=data.date_of_birth,
            tob=tob,
            timezone_str=data.timezone,
            latitude=data.latitude,
            longitude=data.longitude,
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Astrology calculation error: {str(e)}",
        )

    planets = all_data["planets"]
    ascendant = all_data["ascendant"]
    houses = all_data["houses"]
    ayanamsa = all_data["ayanamsa"]

    # ── Step 3: Build charts ──────────────────────────────────
    rashi_chart = build_rashi_chart(planets, ascendant)
    navamsa_chart = build_navamsa_chart(planets, ascendant)

    # ── Step 4: Vimshottari Dasha ─────────────────────────────
    moon = next(p for p in planets if p["planet"] == "Moon")
    dasha_periods = calculate_vimshottari_dasha(moon["longitude"], data.date_of_birth)

    # ── Step 5: Yogas & Doshas ────────────────────────────────
    yogas = detect_yogas(planets, ascendant)

    # ── Step 6: Shadbala ──────────────────────────────────────
    shadbala = calculate_shadbala_basic(planets)

    # ── Quick info ────────────────────────────────────────────
    sun = next(p for p in planets if p["planet"] == "Sun")

    # ── Step 7: Persist to database ───────────────────────────
    kundali = Kundali(
        user_id=user_id,
        full_name=data.full_name,
        date_of_birth=data.date_of_birth,
        time_of_birth=tob,
        place_of_birth=data.place_of_birth,
        latitude=data.latitude,
        longitude=data.longitude,
        timezone_str=data.timezone,
        ascendant=ascendant,
        planetary_positions=planets,
        house_cusps=houses,
        rashi_chart=rashi_chart,
        navamsa_chart=navamsa_chart,
        dasha_data=dasha_periods,
        yogas=yogas,
        doshas={"manglik": next((y for y in yogas if y["name"] == "Manglik Dosha"), None),
                "kalsarp": next((y for y in yogas if y["name"] == "Kal Sarp Dosha"), None)},
        ayanamsa_value=ayanamsa,
    )
    db.add(kundali)
    await db.flush()
    await db.refresh(kundali)

    # ── Step 8: Build response ────────────────────────────────
    return {
        "id": kundali.id,
        "full_name": data.full_name,
        "date_of_birth": data.date_of_birth,
        "time_of_birth": data.time_of_birth,
        "place_of_birth": data.place_of_birth,
        "latitude": data.latitude,
        "longitude": data.longitude,
        "timezone": data.timezone,
        "ayanamsa_value": ayanamsa,
        "ascendant": ascendant,
        "planetary_positions": planets,
        "house_cusps": houses,
        "rashi_chart": rashi_chart,
        "navamsa_chart": navamsa_chart,
        "dasha_periods": dasha_periods,
        "yogas": yogas,
        "moon_sign": moon["rashi"],
        "sun_sign": sun["rashi"],
        "nakshatra": moon["nakshatra"],
        "shadbala": shadbala,
        "created_at": kundali.created_at,
    }


async def get_kundali_history(user_id: UUID, db: AsyncSession) -> List[dict]:
    """
    Retrieve all saved kundalis for a user, ordered by creation date (newest first).
    """
    stmt = (
        select(Kundali)
        .where(Kundali.user_id == user_id)
        .order_by(desc(Kundali.created_at))
    )
    result = await db.execute(stmt)
    kundalis = result.scalars().all()

    items = []
    for k in kundalis:
        # Extract moon and sun signs from stored data
        moon_sign = ""
        sun_sign = ""
        if k.planetary_positions:
            for p in k.planetary_positions:
                if p.get("planet") == "Moon":
                    moon_sign = p.get("rashi", "")
                if p.get("planet") == "Sun":
                    sun_sign = p.get("rashi", "")

        items.append({
            "id": k.id,
            "full_name": k.full_name,
            "date_of_birth": k.date_of_birth,
            "place_of_birth": k.place_of_birth,
            "moon_sign": moon_sign,
            "sun_sign": sun_sign,
            "created_at": k.created_at,
        })

    return items


async def get_kundali_by_id(kundali_id: UUID, user_id: UUID, db: AsyncSession) -> dict:
    """
    Retrieve a single kundali by ID, ensuring it belongs to the requesting user.

    Raises:
        HTTPException 404: If kundali is not found or doesn't belong to the user.
    """
    stmt = select(Kundali).where(Kundali.id == kundali_id, Kundali.user_id == user_id)
    result = await db.execute(stmt)
    k = result.scalar_one_or_none()

    if not k:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Kundali not found.",
        )

    # Reconstruct response from stored data
    moon_sign = ""
    sun_sign = ""
    moon_nakshatra = ""
    if k.planetary_positions:
        for p in k.planetary_positions:
            if p.get("planet") == "Moon":
                moon_sign = p.get("rashi", "")
                moon_nakshatra = p.get("nakshatra", "")
            if p.get("planet") == "Sun":
                sun_sign = p.get("rashi", "")

    return {
        "id": k.id,
        "full_name": k.full_name,
        "date_of_birth": k.date_of_birth,
        "time_of_birth": k.time_of_birth.strftime("%H:%M:%S") if k.time_of_birth else "",
        "place_of_birth": k.place_of_birth,
        "latitude": k.latitude,
        "longitude": k.longitude,
        "timezone": k.timezone_str,
        "ayanamsa_value": k.ayanamsa_value or 0.0,
        "ascendant": k.ascendant or {},
        "planetary_positions": k.planetary_positions or [],
        "house_cusps": k.house_cusps or [],
        "rashi_chart": k.rashi_chart or [],
        "navamsa_chart": k.navamsa_chart or [],
        "dasha_periods": k.dasha_data or [],
        "yogas": k.yogas or [],
        "moon_sign": moon_sign,
        "sun_sign": sun_sign,
        "nakshatra": moon_nakshatra,
        "shadbala": None,
        "created_at": k.created_at,
    }


async def basic_matchmaking(
    bride_id: UUID,
    groom_id: UUID,
    user_id: UUID,
    db: AsyncSession,
) -> dict:
    """
    Perform basic Ashtakoot Gun Milan (8-factor compatibility scoring).

    Calculates compatibility based on the Moon's nakshatra positions
    of both the bride and groom.

    Args:
        bride_id: UUID of the bride's kundali.
        groom_id: UUID of the groom's kundali.
        user_id: Authenticated user ID.
        db: Async database session.

    Returns:
        Matchmaking result with category-wise scores.
    """
    # Fetch both kundalis
    bride_k = await _fetch_kundali(bride_id, user_id, db)
    groom_k = await _fetch_kundali(groom_id, user_id, db)

    # Get Moon nakshatra indices
    bride_nak = _get_moon_nakshatra_index(bride_k.planetary_positions)
    groom_nak = _get_moon_nakshatra_index(groom_k.planetary_positions)

    # Calculate each Ashtakoot category
    categories = []
    total = 0.0

    # 1. Varna (1 point)
    bride_varna = VARNA_MAP[bride_nak % len(VARNA_MAP)]
    groom_varna = VARNA_MAP[groom_nak % len(VARNA_MAP)]
    varna_score = 1.0 if groom_varna <= bride_varna else 0.0
    categories.append({"name": "Varna", "score": varna_score, "max": 1, "description": "Spiritual compatibility"})
    total += varna_score

    # 2. Vashya (2 points) — simplified
    vashya_score = 2.0 if abs(bride_nak - groom_nak) % 9 < 3 else 1.0
    categories.append({"name": "Vashya", "score": vashya_score, "max": 2, "description": "Mutual attraction"})
    total += vashya_score

    # 3. Tara (3 points)
    tara_diff = (groom_nak - bride_nak) % 9
    tara_score = 3.0 if tara_diff in [0, 2, 4, 6, 8] else 1.5
    categories.append({"name": "Tara", "score": tara_score, "max": 3, "description": "Birth star compatibility"})
    total += tara_score

    # 4. Yoni (4 points)
    bride_yoni = YONI_MAP[bride_nak % len(YONI_MAP)]
    groom_yoni = YONI_MAP[groom_nak % len(YONI_MAP)]
    yoni_score = 4.0 if bride_yoni == groom_yoni else 2.0
    categories.append({"name": "Yoni", "score": yoni_score, "max": 4, "description": "Physical compatibility"})
    total += yoni_score

    # 5. Graha Maitri (5 points)
    bride_rashi = bride_nak // 3  # Approximate rashi from nakshatra
    groom_rashi = groom_nak // 3
    maitri_score = 5.0 if bride_rashi == groom_rashi else 3.0
    categories.append({"name": "Graha Maitri", "score": maitri_score, "max": 5, "description": "Mental compatibility"})
    total += maitri_score

    # 6. Gana (6 points)
    bride_gana = GANA_MAP[bride_nak % len(GANA_MAP)]
    groom_gana = GANA_MAP[groom_nak % len(GANA_MAP)]
    gana_score = 6.0 if bride_gana == groom_gana else (3.0 if abs(bride_gana - groom_gana) == 1 else 0.0)
    categories.append({"name": "Gana", "score": gana_score, "max": 6, "description": "Temperament compatibility"})
    total += gana_score

    # 7. Bhakoot (7 points)
    rashi_diff = abs(bride_rashi - groom_rashi) % 12
    bhakoot_bad = {5, 6, 7, 8}  # 6/8, 2/12 combinations
    bhakoot_score = 0.0 if rashi_diff in bhakoot_bad else 7.0
    categories.append({"name": "Bhakoot", "score": bhakoot_score, "max": 7, "description": "Financial & family harmony"})
    total += bhakoot_score

    # 8. Nadi (8 points)
    bride_nadi = NADI_MAP[bride_nak % len(NADI_MAP)]
    groom_nadi = NADI_MAP[groom_nak % len(NADI_MAP)]
    nadi_score = 0.0 if bride_nadi == groom_nadi else 8.0
    categories.append({"name": "Nadi", "score": nadi_score, "max": 8, "description": "Health & genetic compatibility"})
    total += nadi_score

    # Recommendation
    if total >= 28:
        recommendation = "Excellent match! Highly recommended."
    elif total >= 21:
        recommendation = "Good match. Marriage is recommended."
    elif total >= 15:
        recommendation = "Average match. Proceed with caution and further analysis."
    else:
        recommendation = "Below average compatibility. Detailed consultation advised."

    return {
        "bride_name": bride_k.full_name,
        "groom_name": groom_k.full_name,
        "total_score": round(total, 1),
        "max_score": 36.0,
        "categories": categories,
        "recommendation": recommendation,
    }


async def _fetch_kundali(kundali_id: UUID, user_id: UUID, db: AsyncSession) -> "Kundali":
    """Fetch a kundali and verify ownership."""
    from app.models.kundali import Kundali
    stmt = select(Kundali).where(Kundali.id == kundali_id, Kundali.user_id == user_id)
    result = await db.execute(stmt)
    k = result.scalar_one_or_none()
    if not k:
        raise HTTPException(status_code=404, detail=f"Kundali {kundali_id} not found.")
    return k


def _get_moon_nakshatra_index(planetary_positions: list) -> int:
    """Extract Moon's nakshatra index (0-based) from stored planetary data."""
    for p in planetary_positions:
        if p.get("planet") == "Moon":
            return p.get("nakshatra_num", 1) - 1
    return 0
