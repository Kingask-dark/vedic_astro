"""
Pydantic schemas for Kundali generation requests and responses.
"""

from datetime import date, time, datetime
from typing import List, Optional
from uuid import UUID
from pydantic import BaseModel, Field


# ── Request Schemas ───────────────────────────────────────────

class KundaliInput(BaseModel):
    """Input data required to generate a Vedic Kundali."""
    full_name: str = Field(..., min_length=2, max_length=200, description="Full name of the person")
    date_of_birth: date = Field(..., description="Date of birth (YYYY-MM-DD)")
    time_of_birth: str = Field(..., description="Exact time of birth (HH:MM:SS or HH:MM)")
    place_of_birth: str = Field(..., min_length=2, max_length=300, description="Birth city/place name")
    latitude: float = Field(..., ge=-90, le=90, description="Latitude of birth place")
    longitude: float = Field(..., ge=-180, le=180, description="Longitude of birth place")
    timezone: str = Field(..., description="IANA timezone string, e.g. Asia/Kolkata")


class MatchmakingInput(BaseModel):
    """Input for Ashtakoot gun milan matchmaking."""
    bride_kundali_id: UUID
    groom_kundali_id: UUID


# ── Response Sub-Schemas ─────────────────────────────────────

class PlanetPosition(BaseModel):
    """Position data for a single planet."""
    planet: str
    longitude: float
    latitude: float
    rashi: str
    rashi_num: int
    degree_in_rashi: float
    nakshatra: str
    nakshatra_num: int
    pada: int
    house: int
    is_retrograde: bool
    speed: float


class HouseCusp(BaseModel):
    """A single house cusp position."""
    house: int
    sign: str
    sign_num: int
    degree: float


class AscendantData(BaseModel):
    """Ascendant (Lagna) data."""
    longitude: float
    rashi: str
    rashi_num: int
    degree_in_rashi: float
    nakshatra: str
    pada: int


class DashaPeriod(BaseModel):
    """A single Mahadasha period with optional sub-periods."""
    planet: str
    start_date: str
    end_date: str
    duration_years: float
    is_current: bool = False
    sub_periods: Optional[List["AntarDasha"]] = None


class AntarDasha(BaseModel):
    """Antardasha (sub-period) within a Mahadasha."""
    planet: str
    start_date: str
    end_date: str
    duration_days: float
    is_current: bool = False


class YogaResult(BaseModel):
    """A detected yoga or dosha."""
    name: str
    category: str
    is_present: bool
    description: str
    strength: Optional[str] = None


class ChartHouse(BaseModel):
    """Planets placed in a single house for chart rendering."""
    house_num: int
    sign: str
    planets: List[str]


class ShabdalaScore(BaseModel):
    """Simplified Shadbala strength for a planet."""
    planet: str
    total_score: float
    positional: float
    directional: float
    is_strong: bool


# ── Main Response Schema ─────────────────────────────────────

class KundaliResponse(BaseModel):
    """Complete Kundali generation response."""
    id: UUID
    full_name: str
    date_of_birth: date
    time_of_birth: str
    place_of_birth: str
    latitude: float
    longitude: float
    timezone: str
    ayanamsa_value: float

    # Core computed data
    ascendant: AscendantData
    planetary_positions: List[PlanetPosition]
    house_cusps: List[HouseCusp]

    # Charts
    rashi_chart: List[ChartHouse]
    navamsa_chart: List[ChartHouse]

    # Dasha
    dasha_periods: List[DashaPeriod]

    # Yogas & Doshas
    yogas: List[YogaResult]

    # Quick info
    moon_sign: str
    sun_sign: str
    nakshatra: str

    # Shadbala
    shadbala: Optional[List[ShabdalaScore]] = None

    created_at: datetime

    model_config = {"from_attributes": True}


class KundaliListItem(BaseModel):
    """Summary item for kundali history list."""
    id: UUID
    full_name: str
    date_of_birth: date
    place_of_birth: str
    moon_sign: str
    sun_sign: str
    created_at: datetime

    model_config = {"from_attributes": True}


class MatchmakingResponse(BaseModel):
    """Ashtakoot gun milan result."""
    bride_name: str
    groom_name: str
    total_score: float
    max_score: float = 36.0
    categories: List[dict]
    recommendation: str
