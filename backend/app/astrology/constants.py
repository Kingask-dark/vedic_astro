"""
Vedic Astrology Constants
=========================
Reference data for rashis, nakshatras, planets, and their relationships.
All indices are 0-based unless stated otherwise.
"""

from typing import Dict, List, Tuple

# ══════════════════════════════════════════════════════════════
#  RASHIS (Zodiac Signs)
# ══════════════════════════════════════════════════════════════

RASHIS: List[Dict] = [
    {"num": 1,  "name": "Aries",       "sanskrit": "Mesha",      "lord": "Mars",    "element": "Fire",  "quality": "Movable"},
    {"num": 2,  "name": "Taurus",      "sanskrit": "Vrishabha",  "lord": "Venus",   "element": "Earth", "quality": "Fixed"},
    {"num": 3,  "name": "Gemini",      "sanskrit": "Mithuna",    "lord": "Mercury", "element": "Air",   "quality": "Dual"},
    {"num": 4,  "name": "Cancer",      "sanskrit": "Karka",      "lord": "Moon",    "element": "Water", "quality": "Movable"},
    {"num": 5,  "name": "Leo",         "sanskrit": "Simha",      "lord": "Sun",     "element": "Fire",  "quality": "Fixed"},
    {"num": 6,  "name": "Virgo",       "sanskrit": "Kanya",      "lord": "Mercury", "element": "Earth", "quality": "Dual"},
    {"num": 7,  "name": "Libra",       "sanskrit": "Tula",       "lord": "Venus",   "element": "Air",   "quality": "Movable"},
    {"num": 8,  "name": "Scorpio",     "sanskrit": "Vrishchika", "lord": "Mars",    "element": "Water", "quality": "Fixed"},
    {"num": 9,  "name": "Sagittarius", "sanskrit": "Dhanu",      "lord": "Jupiter", "element": "Fire",  "quality": "Dual"},
    {"num": 10, "name": "Capricorn",   "sanskrit": "Makara",     "lord": "Saturn",  "element": "Earth", "quality": "Movable"},
    {"num": 11, "name": "Aquarius",    "sanskrit": "Kumbha",     "lord": "Saturn",  "element": "Air",   "quality": "Fixed"},
    {"num": 12, "name": "Pisces",      "sanskrit": "Meena",      "lord": "Jupiter", "element": "Water", "quality": "Dual"},
]

RASHI_NAMES: List[str] = [r["name"] for r in RASHIS]

# ══════════════════════════════════════════════════════════════
#  NAKSHATRAS (27 Lunar Mansions)
# ══════════════════════════════════════════════════════════════
# Each nakshatra spans 13°20' (13.3333°)

NAKSHATRAS: List[Dict] = [
    {"num": 1,  "name": "Ashwini",        "lord": "Ketu",    "start_deg": 0.0},
    {"num": 2,  "name": "Bharani",        "lord": "Venus",   "start_deg": 13.3333},
    {"num": 3,  "name": "Krittika",       "lord": "Sun",     "start_deg": 26.6667},
    {"num": 4,  "name": "Rohini",         "lord": "Moon",    "start_deg": 40.0},
    {"num": 5,  "name": "Mrigashira",     "lord": "Mars",    "start_deg": 53.3333},
    {"num": 6,  "name": "Ardra",          "lord": "Rahu",    "start_deg": 66.6667},
    {"num": 7,  "name": "Punarvasu",      "lord": "Jupiter", "start_deg": 80.0},
    {"num": 8,  "name": "Pushya",         "lord": "Saturn",  "start_deg": 93.3333},
    {"num": 9,  "name": "Ashlesha",       "lord": "Mercury", "start_deg": 106.6667},
    {"num": 10, "name": "Magha",          "lord": "Ketu",    "start_deg": 120.0},
    {"num": 11, "name": "Purva Phalguni", "lord": "Venus",   "start_deg": 133.3333},
    {"num": 12, "name": "Uttara Phalguni","lord": "Sun",     "start_deg": 146.6667},
    {"num": 13, "name": "Hasta",          "lord": "Moon",    "start_deg": 160.0},
    {"num": 14, "name": "Chitra",         "lord": "Mars",    "start_deg": 173.3333},
    {"num": 15, "name": "Swati",          "lord": "Rahu",    "start_deg": 186.6667},
    {"num": 16, "name": "Vishakha",       "lord": "Jupiter", "start_deg": 200.0},
    {"num": 17, "name": "Anuradha",       "lord": "Saturn",  "start_deg": 213.3333},
    {"num": 18, "name": "Jyeshtha",       "lord": "Mercury", "start_deg": 226.6667},
    {"num": 19, "name": "Moola",          "lord": "Ketu",    "start_deg": 240.0},
    {"num": 20, "name": "Purva Ashadha",  "lord": "Venus",   "start_deg": 253.3333},
    {"num": 21, "name": "Uttara Ashadha", "lord": "Sun",     "start_deg": 266.6667},
    {"num": 22, "name": "Shravana",       "lord": "Moon",    "start_deg": 280.0},
    {"num": 23, "name": "Dhanishta",      "lord": "Mars",    "start_deg": 293.3333},
    {"num": 24, "name": "Shatabhisha",    "lord": "Rahu",    "start_deg": 306.6667},
    {"num": 25, "name": "Purva Bhadrapada","lord": "Jupiter","start_deg": 320.0},
    {"num": 26, "name": "Uttara Bhadrapada","lord":"Saturn", "start_deg": 333.3333},
    {"num": 27, "name": "Revati",         "lord": "Mercury", "start_deg": 346.6667},
]

NAKSHATRA_SPAN = 13.333333333  # degrees per nakshatra
PADA_SPAN = 3.333333333        # degrees per pada (each nakshatra has 4 padas)

# ══════════════════════════════════════════════════════════════
#  PLANETS — Swiss Ephemeris IDs
# ══════════════════════════════════════════════════════════════
# pyswisseph planet constants

PLANET_IDS: Dict[str, int] = {
    "Sun":     0,   # swe.SUN
    "Moon":    1,   # swe.MOON
    "Mars":    4,   # swe.MARS
    "Mercury": 2,   # swe.MERCURY
    "Jupiter": 5,   # swe.JUPITER
    "Venus":   3,   # swe.VENUS
    "Saturn":  6,   # swe.SATURN
    "Rahu":    11,  # swe.MEAN_NODE (True node = 11, Mean node = 10)
}

# Ketu is always 180° opposite Rahu — not a separate Swiss Ephemeris body
PLANET_NAMES: List[str] = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]

# Planet abbreviations for chart display
PLANET_ABBREV: Dict[str, str] = {
    "Sun": "Su", "Moon": "Mo", "Mars": "Ma", "Mercury": "Me",
    "Jupiter": "Ju", "Venus": "Ve", "Saturn": "Sa", "Rahu": "Ra", "Ketu": "Ke",
}

# ══════════════════════════════════════════════════════════════
#  VIMSHOTTARI DASHA
# ══════════════════════════════════════════════════════════════
# Fixed sequence and year allocation for Vimshottari Dasha (total = 120 years)

DASHA_SEQUENCE: List[str] = [
    "Ketu", "Venus", "Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn", "Mercury"
]

DASHA_YEARS: Dict[str, float] = {
    "Ketu":    7.0,
    "Venus":   20.0,
    "Sun":     6.0,
    "Moon":    10.0,
    "Mars":    7.0,
    "Rahu":    18.0,
    "Jupiter": 16.0,
    "Saturn":  19.0,
    "Mercury": 17.0,
}

TOTAL_DASHA_YEARS = 120.0

# ══════════════════════════════════════════════════════════════
#  EXALTATION & DEBILITATION
# ══════════════════════════════════════════════════════════════

EXALTATION: Dict[str, int] = {
    "Sun": 0, "Moon": 1, "Mars": 9, "Mercury": 5,
    "Jupiter": 3, "Venus": 11, "Saturn": 6, "Rahu": 1, "Ketu": 7,
}

DEBILITATION: Dict[str, int] = {
    "Sun": 6, "Moon": 7, "Mars": 3, "Mercury": 11,
    "Jupiter": 9, "Venus": 5, "Saturn": 0, "Rahu": 7, "Ketu": 1,
}

# Own signs (rashi indices, 0-based)
OWN_SIGNS: Dict[str, List[int]] = {
    "Sun": [4],         # Leo
    "Moon": [3],        # Cancer
    "Mars": [0, 7],     # Aries, Scorpio
    "Mercury": [2, 5],  # Gemini, Virgo
    "Jupiter": [8, 11], # Sagittarius, Pisces
    "Venus": [1, 6],    # Taurus, Libra
    "Saturn": [9, 10],  # Capricorn, Aquarius
    "Rahu": [10],       # Aquarius (traditional)
    "Ketu": [7],        # Scorpio (traditional)
}

# Kendra houses (1, 4, 7, 10) — 0-indexed
KENDRA_HOUSES = [0, 3, 6, 9]

# Trikona houses (1, 5, 9) — 0-indexed
TRIKONA_HOUSES = [0, 4, 8]

# Dusthana houses (6, 8, 12) — 0-indexed
DUSTHANA_HOUSES = [5, 7, 11]

# ══════════════════════════════════════════════════════════════
#  ASHTAKOOT GUN MILAN — Matchmaking constants
# ══════════════════════════════════════════════════════════════

ASHTAKOOT_CATEGORIES = [
    {"name": "Varna",   "max_score": 1},
    {"name": "Vashya",  "max_score": 2},
    {"name": "Tara",    "max_score": 3},
    {"name": "Yoni",    "max_score": 4},
    {"name": "Graha Maitri", "max_score": 5},
    {"name": "Gana",    "max_score": 6},
    {"name": "Bhakoot", "max_score": 7},
    {"name": "Nadi",    "max_score": 8},
]

# Varna assignment per nakshatra (Brahmin, Kshatriya, Vaishya, Shudra) — cyclic
VARNA_MAP = [0, 1, 2, 3] * 7  # Simplified: 0=Brahmin, 1=Kshatriya, 2=Vaishya, 3=Shudra

# Yoni (animal) assignment for each nakshatra
YONI_MAP = [
    "Horse", "Elephant", "Sheep", "Serpent", "Dog", "Cat", "Rat", "Cow", "Buffalo",
    "Rat", "Cat", "Cow", "Buffalo", "Horse", "Buffalo", "Tiger", "Deer", "Deer",
    "Dog", "Monkey", "Mongoose", "Monkey", "Lion", "Horse", "Lion", "Cow", "Elephant",
]

# Gana assignment: 0=Deva, 1=Manushya, 2=Rakshasa
GANA_MAP = [
    0, 1, 2, 0, 0, 1, 0, 0, 2,
    2, 1, 0, 0, 2, 0, 2, 0, 2,
    2, 0, 1, 0, 2, 2, 1, 1, 0,
]

# Nadi assignment: 0=Aadi, 1=Madhya, 2=Antya
NADI_MAP = [
    0, 1, 2, 2, 1, 0, 0, 1, 2,
    0, 1, 2, 2, 1, 0, 0, 1, 2,
    0, 1, 2, 2, 1, 0, 0, 1, 2,
]

# Directional strength houses (0-based) for each planet
DIRECTIONAL_STRENGTH: Dict[str, int] = {
    "Sun": 9,      # 10th house
    "Moon": 3,     # 4th house
    "Mars": 9,     # 10th house
    "Mercury": 0,  # 1st house
    "Jupiter": 0,  # 1st house
    "Venus": 3,    # 4th house
    "Saturn": 6,   # 7th house
    "Rahu": 3,     # 4th house (traditional)
    "Ketu": 9,     # 10th house (traditional)
}
