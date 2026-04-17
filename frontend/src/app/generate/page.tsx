"use client";

/**
 * Generate Kundali Page
 * ======================
 * Multi-field form for birth details with city presets and timezone selection.
 */

import { useState, FormEvent } from "react";
import { useRouter } from "next/navigation";
import { useAuth } from "@/context/AuthContext";
import { generateKundali } from "@/lib/api";
import { COMMON_CITIES } from "@/lib/utils";
import { useEffect } from "react";

export default function GeneratePage() {
  const { isAuthenticated, isLoading } = useAuth();
  const router = useRouter();

  const [fullName, setFullName] = useState("");
  const [dob, setDob] = useState("");
  const [tob, setTob] = useState("");
  const [place, setPlace] = useState("");
  const [lat, setLat] = useState("");
  const [lng, setLng] = useState("");
  const [tz, setTz] = useState("Asia/Kolkata");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (!isLoading && !isAuthenticated) {
      router.push("/login");
    }
  }, [isLoading, isAuthenticated, router]);

  const handleCitySelect = (cityName: string) => {
    const city = COMMON_CITIES.find((c) => c.name === cityName);
    if (city) {
      setPlace(city.name);
      setLat(String(city.lat));
      setLng(String(city.lng));
      setTz(city.tz);
    }
  };

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();
    setError("");

    if (!fullName || !dob || !tob || !place || !lat || !lng || !tz) {
      setError("Please fill in all fields.");
      return;
    }

    setLoading(true);
    try {
      const result = await generateKundali({
        full_name: fullName,
        date_of_birth: dob,
        time_of_birth: tob,
        place_of_birth: place,
        latitude: parseFloat(lat),
        longitude: parseFloat(lng),
        timezone: tz,
      });
      router.push(`/result/${result.id}`);
    } catch (err: any) {
      setError(err.message || "Failed to generate kundali.");
    } finally {
      setLoading(false);
    }
  };

  if (isLoading) {
    return (
      <div className="min-h-[80vh] flex items-center justify-center">
        <div className="loader" />
      </div>
    );
  }

  return (
    <div className="max-w-3xl mx-auto px-4 py-10">
      <div className="text-center mb-10">
        <h1 className="text-3xl font-display font-bold text-white mb-2">Generate Kundali</h1>
        <p className="text-white/40">Enter the birth details to generate a Vedic birth chart.</p>
      </div>

      <div className="glass-card p-8">
        {error && (
          <div className="mb-6 p-3 rounded-xl bg-red-500/10 border border-red-500/20 text-red-300 text-sm">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-6">
          {/* Full Name */}
          <div>
            <label htmlFor="gen-name" className="input-label">Full Name</label>
            <input
              id="gen-name"
              type="text"
              value={fullName}
              onChange={(e) => setFullName(e.target.value)}
              className="input-field"
              placeholder="Enter full name"
              required
            />
          </div>

          {/* Date & Time Row */}
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
              <label htmlFor="gen-dob" className="input-label">Date of Birth</label>
              <input
                id="gen-dob"
                type="date"
                value={dob}
                onChange={(e) => setDob(e.target.value)}
                className="input-field"
                required
              />
            </div>
            <div>
              <label htmlFor="gen-tob" className="input-label">Time of Birth (exact)</label>
              <input
                id="gen-tob"
                type="time"
                value={tob}
                onChange={(e) => setTob(e.target.value)}
                className="input-field"
                step="1"
                required
              />
            </div>
          </div>

          {/* Quick City Select */}
          <div>
            <label className="input-label">Quick City Select</label>
            <div className="flex flex-wrap gap-2">
              {COMMON_CITIES.slice(0, 8).map((city) => (
                <button
                  key={city.name}
                  type="button"
                  onClick={() => handleCitySelect(city.name)}
                  className={`px-3 py-1.5 rounded-lg text-sm border transition-all ${
                    place === city.name
                      ? "bg-cosmic-500/20 border-cosmic-500/50 text-cosmic-300"
                      : "bg-white/5 border-white/10 text-white/50 hover:bg-white/10"
                  }`}
                >
                  {city.name}
                </button>
              ))}
            </div>
          </div>

          {/* Place of Birth */}
          <div>
            <label htmlFor="gen-place" className="input-label">Place of Birth</label>
            <input
              id="gen-place"
              type="text"
              value={place}
              onChange={(e) => setPlace(e.target.value)}
              className="input-field"
              placeholder="City name"
              required
            />
          </div>

          {/* Coordinates Row */}
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
            <div>
              <label htmlFor="gen-lat" className="input-label">Latitude</label>
              <input
                id="gen-lat"
                type="number"
                step="any"
                value={lat}
                onChange={(e) => setLat(e.target.value)}
                className="input-field"
                placeholder="e.g. 28.6139"
                required
              />
            </div>
            <div>
              <label htmlFor="gen-lng" className="input-label">Longitude</label>
              <input
                id="gen-lng"
                type="number"
                step="any"
                value={lng}
                onChange={(e) => setLng(e.target.value)}
                className="input-field"
                placeholder="e.g. 77.2090"
                required
              />
            </div>
            <div>
              <label htmlFor="gen-tz" className="input-label">Timezone</label>
              <select
                id="gen-tz"
                value={tz}
                onChange={(e) => setTz(e.target.value)}
                className="input-field"
                required
              >
                <option value="Asia/Kolkata">Asia/Kolkata (IST +5:30)</option>
                <option value="Asia/Kathmandu">Asia/Kathmandu (+5:45)</option>
                <option value="Asia/Colombo">Asia/Colombo (+5:30)</option>
                <option value="Asia/Dhaka">Asia/Dhaka (+6:00)</option>
                <option value="Asia/Karachi">Asia/Karachi (+5:00)</option>
                <option value="Asia/Dubai">Asia/Dubai (+4:00)</option>
                <option value="Europe/London">Europe/London (GMT)</option>
                <option value="America/New_York">America/New_York (EST)</option>
                <option value="America/Chicago">America/Chicago (CST)</option>
                <option value="America/Los_Angeles">America/Los_Angeles (PST)</option>
                <option value="Australia/Sydney">Australia/Sydney (AEST)</option>
                <option value="Asia/Singapore">Asia/Singapore (+8:00)</option>
              </select>
            </div>
          </div>

          {/* Submit */}
          <button type="submit" disabled={loading} className="btn-gold w-full text-lg py-4">
            {loading ? (
              <span className="flex items-center justify-center gap-2">
                <span className="loader !w-5 !h-5 !border-2 !border-night-950/30 !border-t-night-950" />
                Calculating Planetary Positions...
              </span>
            ) : (
              <>✨ Generate Kundali</>
            )}
          </button>
        </form>
      </div>
    </div>
  );
}
