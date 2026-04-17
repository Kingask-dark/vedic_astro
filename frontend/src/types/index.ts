/**
 * TypeScript interfaces matching backend Pydantic schemas.
 * Single source of truth for all data shapes used across the frontend.
 */

// ── Auth ────────────────────────────────────────────────────

export interface User {
  id: string;
  email: string;
  full_name: string;
  created_at: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
  user: User;
}

export interface LoginPayload {
  email: string;
  password: string;
}

export interface RegisterPayload {
  email: string;
  password: string;
  full_name: string;
}

// ── Kundali Input ───────────────────────────────────────────

export interface KundaliInput {
  full_name: string;
  date_of_birth: string; // YYYY-MM-DD
  time_of_birth: string; // HH:MM or HH:MM:SS
  place_of_birth: string;
  latitude: number;
  longitude: number;
  timezone: string;
}

// ── Kundali Response ────────────────────────────────────────

export interface PlanetPosition {
  planet: string;
  longitude: number;
  latitude: number;
  rashi: string;
  rashi_num: number;
  degree_in_rashi: number;
  nakshatra: string;
  nakshatra_num: number;
  pada: number;
  house: number;
  is_retrograde: boolean;
  speed: number;
}

export interface HouseCusp {
  house: number;
  sign: string;
  sign_num: number;
  degree: number;
}

export interface AscendantData {
  longitude: number;
  rashi: string;
  rashi_num: number;
  degree_in_rashi: number;
  nakshatra: string;
  pada: number;
}

export interface DashaPeriod {
  planet: string;
  start_date: string;
  end_date: string;
  duration_years: number;
  is_current: boolean;
  sub_periods?: AntarDasha[];
}

export interface AntarDasha {
  planet: string;
  start_date: string;
  end_date: string;
  duration_days: number;
  is_current: boolean;
}

export interface YogaResult {
  name: string;
  category: string;
  is_present: boolean;
  description: string;
  strength: string | null;
}

export interface ChartHouse {
  house_num: number;
  sign: string;
  planets: string[];
}

export interface ShabdalaScore {
  planet: string;
  total_score: number;
  positional: number;
  directional: number;
  is_strong: boolean;
}

export interface KundaliResponse {
  id: string;
  full_name: string;
  date_of_birth: string;
  time_of_birth: string;
  place_of_birth: string;
  latitude: number;
  longitude: number;
  timezone: string;
  ayanamsa_value: number;
  ascendant: AscendantData;
  planetary_positions: PlanetPosition[];
  house_cusps: HouseCusp[];
  rashi_chart: ChartHouse[];
  navamsa_chart: ChartHouse[];
  dasha_periods: DashaPeriod[];
  yogas: YogaResult[];
  moon_sign: string;
  sun_sign: string;
  nakshatra: string;
  shadbala?: ShabdalaScore[];
  created_at: string;
}

export interface KundaliListItem {
  id: string;
  full_name: string;
  date_of_birth: string;
  place_of_birth: string;
  moon_sign: string;
  sun_sign: string;
  created_at: string;
}

export interface MatchmakingResponse {
  bride_name: string;
  groom_name: string;
  total_score: number;
  max_score: number;
  categories: { name: string; score: number; max: number; description: string }[];
  recommendation: string;
}
