"use client";

/**
 * Kundali Result Page
 * ====================
 * Displays the full Kundali with:
 * - Birth details header
 * - Rashi (D1) & Navamsa (D9) charts
 * - Planetary positions table
 * - Dasha timeline
 * - Yogas & Doshas
 * - Print/PDF export
 */

import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import { useAuth } from "@/context/AuthContext";
import { getKundaliById } from "@/lib/api";
import { formatDate, formatDegree, SIGN_EMOJIS } from "@/lib/utils";
import type { KundaliResponse } from "@/types";
import KundaliChart from "@/components/KundaliChart";
import PlanetTable from "@/components/PlanetTable";
import DashaTimeline from "@/components/DashaTimeline";
import YogaCard from "@/components/YogaCard";

export default function ResultPage() {
  const params = useParams();
  const router = useRouter();
  const { isAuthenticated, isLoading: authLoading } = useAuth();
  const [kundali, setKundali] = useState<KundaliResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    if (!authLoading && !isAuthenticated) {
      router.push("/login");
    }
  }, [authLoading, isAuthenticated, router]);

  useEffect(() => {
    if (isAuthenticated && params.id) {
      getKundaliById(params.id as string)
        .then(setKundali)
        .catch((err) => setError(err.message))
        .finally(() => setLoading(false));
    }
  }, [isAuthenticated, params.id]);

  const handlePrint = () => {
    window.print();
  };

  const handleDownloadJSON = () => {
    if (!kundali) return;
    const blob = new Blob([JSON.stringify(kundali, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `kundali-${kundali.full_name.replace(/\s+/g, "_")}.json`;
    a.click();
    URL.revokeObjectURL(url);
  };

  if (loading || authLoading) {
    return (
      <div className="min-h-[80vh] flex items-center justify-center">
        <div className="text-center">
          <div className="loader mx-auto mb-4" />
          <p className="text-white/40">Loading kundali data...</p>
        </div>
      </div>
    );
  }

  if (error || !kundali) {
    return (
      <div className="min-h-[80vh] flex items-center justify-center">
        <div className="glass-card p-8 text-center max-w-md">
          <div className="text-4xl mb-4">❌</div>
          <h2 className="text-xl font-semibold text-white mb-2">Error</h2>
          <p className="text-white/40">{error || "Kundali not found."}</p>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-6xl mx-auto px-4 py-8" id="kundali-result">
      {/* ── Header: Birth Details ─────────────────────────────── */}
      <div className="glass-card p-6 md:p-8 mb-6">
        <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
          <div>
            <h1 className="text-2xl md:text-3xl font-display font-bold text-white mb-1">
              {kundali.full_name}
            </h1>
            <div className="flex flex-wrap gap-x-6 gap-y-1 text-sm text-white/40">
              <span>📅 {formatDate(kundali.date_of_birth)}</span>
              <span>🕐 {kundali.time_of_birth}</span>
              <span>📍 {kundali.place_of_birth}</span>
            </div>
          </div>
          <div className="flex gap-2 no-print">
            <button onClick={handlePrint} className="btn-ghost text-sm px-4 py-2">
              🖨️ Print
            </button>
            <button onClick={handleDownloadJSON} className="btn-ghost text-sm px-4 py-2">
              📥 Download
            </button>
          </div>
        </div>

        {/* Quick Info Badges */}
        <div className="flex flex-wrap gap-3 mt-5">
          <div className="badge-cosmic">
            {SIGN_EMOJIS[kundali.ascendant?.rashi] || "⬆️"} Lagna: {kundali.ascendant?.rashi} {formatDegree(kundali.ascendant?.degree_in_rashi || 0)}
          </div>
          <div className="badge-gold">
            ☀️ Sun: {kundali.sun_sign}
          </div>
          <div className="badge-cosmic">
            🌙 Moon: {kundali.moon_sign}
          </div>
          <div className="badge-cosmic">
            ⭐ Nakshatra: {kundali.nakshatra}
          </div>
          <div className="badge-green">
            Ayanamsa: {kundali.ayanamsa_value?.toFixed(4)}°
          </div>
        </div>
      </div>

      {/* ── Charts: Rashi & Navamsa ───────────────────────────── */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
        <div className="glass-card p-6">
          <h2 className="text-lg font-semibold text-white mb-4">
            Rashi Chart (D1) — {kundali.ascendant?.rashi} Lagna
          </h2>
          <KundaliChart chart={kundali.rashi_chart} label="D1" />
        </div>
        <div className="glass-card p-6">
          <h2 className="text-lg font-semibold text-white mb-4">
            Navamsa Chart (D9)
          </h2>
          <KundaliChart chart={kundali.navamsa_chart} label="D9" />
        </div>
      </div>

      {/* ── Planetary Positions ───────────────────────────────── */}
      <div className="glass-card p-6 mb-6">
        <h2 className="text-lg font-semibold text-white mb-4">Planetary Positions</h2>
        <PlanetTable positions={kundali.planetary_positions} />
      </div>

      {/* ── Vimshottari Dasha ─────────────────────────────────── */}
      <div className="glass-card p-6 mb-6">
        <h2 className="text-lg font-semibold text-white mb-4">Vimshottari Dasha Timeline</h2>
        <DashaTimeline periods={kundali.dasha_periods} />
      </div>

      {/* ── Yogas & Doshas ────────────────────────────────────── */}
      <div className="mb-6">
        <h2 className="text-lg font-semibold text-white mb-4">Yogas & Doshas</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {kundali.yogas?.map((yoga, i) => (
            <YogaCard key={i} yoga={yoga} />
          ))}
        </div>
      </div>

      {/* ── Shadbala (if available) ───────────────────────────── */}
      {kundali.shadbala && kundali.shadbala.length > 0 && (
        <div className="glass-card p-6 mb-6">
          <h2 className="text-lg font-semibold text-white mb-4">Shadbala — Planetary Strength</h2>
          <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-5 gap-3">
            {kundali.shadbala.map((s) => (
              <div key={s.planet} className="p-3 rounded-xl bg-white/5 border border-white/10 text-center">
                <p className="text-white/40 text-xs mb-1">{s.planet}</p>
                <p className={`text-xl font-bold ${s.is_strong ? "text-emerald-400" : "text-white/60"}`}>
                  {s.total_score}
                </p>
                <p className="text-xs text-white/30 mt-1">
                  {s.is_strong ? "Strong" : "Weak"}
                </p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
