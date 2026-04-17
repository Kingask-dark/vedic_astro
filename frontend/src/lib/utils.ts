/** Utility helpers for the frontend. */

/**
 * Format a date string (YYYY-MM-DD or ISO) into a human-readable format.
 */
export function formatDate(dateStr: string): string {
  try {
    const d = new Date(dateStr);
    return d.toLocaleDateString("en-IN", {
      year: "numeric",
      month: "long",
      day: "numeric",
    });
  } catch {
    return dateStr;
  }
}

/**
 * Format a degree value to degrees°minutes' format.
 */
export function formatDegree(degree: number): string {
  const deg = Math.floor(degree);
  const min = Math.round((degree - deg) * 60);
  return `${deg}°${min.toString().padStart(2, "0")}'`;
}

/**
 * Planet color mapping for chart rendering.
 */
export const PLANET_COLORS: Record<string, string> = {
  Su: "#f59e0b",   // Gold
  Mo: "#e0e7ff",   // Silver
  Ma: "#ef4444",   // Red
  Me: "#22c55e",   // Green
  Ju: "#fbbf24",   // Yellow
  Ve: "#ec4899",   // Pink
  Sa: "#6366f1",   // Indigo
  Ra: "#64748b",   // Slate
  Ke: "#a78bfa",   // Purple
};

/**
 * Get zodiac sign emoji.
 */
export const SIGN_EMOJIS: Record<string, string> = {
  Aries: "♈", Taurus: "♉", Gemini: "♊", Cancer: "♋",
  Leo: "♌", Virgo: "♍", Libra: "♎", Scorpio: "♏",
  Sagittarius: "♐", Capricorn: "♑", Aquarius: "♒", Pisces: "♓",
};

/**
 * Common Indian cities with coordinates for quick selection.
 */
export const COMMON_CITIES = [
  { name: "New Delhi", lat: 28.6139, lng: 77.2090, tz: "Asia/Kolkata" },
  { name: "Mumbai", lat: 19.0760, lng: 72.8777, tz: "Asia/Kolkata" },
  { name: "Bangalore", lat: 12.9716, lng: 77.5946, tz: "Asia/Kolkata" },
  { name: "Chennai", lat: 13.0827, lng: 80.2707, tz: "Asia/Kolkata" },
  { name: "Kolkata", lat: 22.5726, lng: 88.3639, tz: "Asia/Kolkata" },
  { name: "Hyderabad", lat: 17.3850, lng: 78.4867, tz: "Asia/Kolkata" },
  { name: "Pune", lat: 18.5204, lng: 73.8567, tz: "Asia/Kolkata" },
  { name: "Ahmedabad", lat: 23.0225, lng: 72.5714, tz: "Asia/Kolkata" },
  { name: "Jaipur", lat: 26.9124, lng: 75.7873, tz: "Asia/Kolkata" },
  { name: "Lucknow", lat: 26.8467, lng: 80.9462, tz: "Asia/Kolkata" },
  { name: "Varanasi", lat: 25.3176, lng: 82.9739, tz: "Asia/Kolkata" },
  { name: "Kathmandu", lat: 27.7172, lng: 85.3240, tz: "Asia/Kathmandu" },
  { name: "London", lat: 51.5074, lng: -0.1278, tz: "Europe/London" },
  { name: "New York", lat: 40.7128, lng: -74.0060, tz: "America/New_York" },
];
