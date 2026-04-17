"use client";

/**
 * Vimshottari Dasha Timeline
 * ===========================
 * Vertical timeline showing Mahadasha periods with expandable Antardashas.
 */

import React, { useState } from "react";
import type { DashaPeriod } from "@/types";

interface Props {
  periods: DashaPeriod[];
}

const PLANET_COLORS: Record<string, string> = {
  Sun: "bg-amber-500", Moon: "bg-slate-300", Mars: "bg-red-500",
  Mercury: "bg-emerald-500", Jupiter: "bg-yellow-500", Venus: "bg-pink-500",
  Saturn: "bg-indigo-500", Rahu: "bg-slate-500", Ketu: "bg-purple-500",
};

const PLANET_BG: Record<string, string> = {
  Sun: "bg-amber-500/10 border-amber-500/30", Moon: "bg-slate-300/10 border-slate-300/30",
  Mars: "bg-red-500/10 border-red-500/30", Mercury: "bg-emerald-500/10 border-emerald-500/30",
  Jupiter: "bg-yellow-500/10 border-yellow-500/30", Venus: "bg-pink-500/10 border-pink-500/30",
  Saturn: "bg-indigo-500/10 border-indigo-500/30", Rahu: "bg-slate-500/10 border-slate-500/30",
  Ketu: "bg-purple-500/10 border-purple-500/30",
};

export default function DashaTimeline({ periods }: Props) {
  const [expandedIndex, setExpandedIndex] = useState<number | null>(() => {
    // Auto-expand the current running Mahadasha
    const idx = periods.findIndex((p) => p.is_current);
    return idx >= 0 ? idx : null;
  });

  return (
    <div className="space-y-3">
      {periods.map((period, idx) => {
        const isExpanded = expandedIndex === idx;
        const colorDot = PLANET_COLORS[period.planet] || "bg-white/30";
        const bgClass = PLANET_BG[period.planet] || "bg-white/5 border-white/10";

        return (
          <div key={idx} className="relative">
            {/* Mahadasha bar */}
            <button
              onClick={() => setExpandedIndex(isExpanded ? null : idx)}
              className={`w-full text-left p-4 rounded-xl border transition-all ${bgClass} ${
                period.is_current ? "ring-2 ring-gold-400/40" : ""
              } hover:bg-white/10`}
            >
              <div className="flex items-center gap-3">
                {/* Color dot */}
                <div className={`w-3 h-3 rounded-full ${colorDot} flex-shrink-0`} />

                {/* Planet name */}
                <span className="font-semibold text-white min-w-[70px]">
                  {period.planet}
                </span>

                {/* Duration */}
                <span className="text-white/40 text-sm">
                  {period.duration_years} years
                </span>

                {/* Date range */}
                <span className="text-white/30 text-xs ml-auto hidden sm:inline">
                  {period.start_date} → {period.end_date}
                </span>

                {/* Current badge */}
                {period.is_current && (
                  <span className="badge-gold text-xs ml-2">Current</span>
                )}

                {/* Expand arrow */}
                <span className={`text-white/30 transition-transform ${isExpanded ? "rotate-180" : ""}`}>
                  ▾
                </span>
              </div>
            </button>

            {/* Antardasha sub-periods */}
            {isExpanded && period.sub_periods && (
              <div className="mt-2 ml-6 pl-4 border-l-2 border-white/10 space-y-1.5">
                {period.sub_periods.map((sub, si) => (
                  <div
                    key={si}
                    className={`flex items-center gap-3 py-2 px-3 rounded-lg text-sm ${
                      sub.is_current
                        ? "bg-gold-500/10 border border-gold-500/20"
                        : "hover:bg-white/5"
                    } transition-colors`}
                  >
                    <div className={`w-2 h-2 rounded-full ${PLANET_COLORS[sub.planet] || "bg-white/30"}`} />
                    <span className="text-white/70 min-w-[60px] font-medium">{sub.planet}</span>
                    <span className="text-white/30 text-xs">
                      {sub.start_date} → {sub.end_date}
                    </span>
                    <span className="text-white/20 text-xs ml-auto">
                      {Math.round(sub.duration_days)} days
                    </span>
                    {sub.is_current && (
                      <span className="badge-gold text-[10px]">Active</span>
                    )}
                  </div>
                ))}
              </div>
            )}
          </div>
        );
      })}
    </div>
  );
}
