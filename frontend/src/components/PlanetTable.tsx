"use client";

/**
 * Planetary Positions Table
 * ==========================
 * Responsive table showing all 9 planets with their positions.
 */

import React from "react";
import type { PlanetPosition } from "@/types";
import { formatDegree, SIGN_EMOJIS } from "@/lib/utils";

interface Props {
  positions: PlanetPosition[];
}

const PLANET_ICONS: Record<string, string> = {
  Sun: "☀️", Moon: "🌙", Mars: "♂️", Mercury: "☿️",
  Jupiter: "♃", Venus: "♀️", Saturn: "♄", Rahu: "☊", Ketu: "☋",
};

export default function PlanetTable({ positions }: Props) {
  return (
    <div className="overflow-x-auto">
      <table className="w-full text-sm">
        <thead>
          <tr className="border-b border-white/10">
            <th className="text-left py-3 px-3 text-white/40 font-medium">Planet</th>
            <th className="text-left py-3 px-3 text-white/40 font-medium">Sign</th>
            <th className="text-left py-3 px-3 text-white/40 font-medium">Degree</th>
            <th className="text-left py-3 px-3 text-white/40 font-medium hidden sm:table-cell">Nakshatra</th>
            <th className="text-center py-3 px-3 text-white/40 font-medium hidden sm:table-cell">Pada</th>
            <th className="text-center py-3 px-3 text-white/40 font-medium">House</th>
            <th className="text-center py-3 px-3 text-white/40 font-medium">Retro</th>
          </tr>
        </thead>
        <tbody>
          {positions.map((p) => (
            <tr
              key={p.planet}
              className="border-b border-white/5 hover:bg-white/5 transition-colors"
            >
              <td className="py-3 px-3">
                <span className="flex items-center gap-2 font-medium text-white">
                  <span>{PLANET_ICONS[p.planet] || "•"}</span>
                  {p.planet}
                </span>
              </td>
              <td className="py-3 px-3 text-white/70">
                {SIGN_EMOJIS[p.rashi] || ""} {p.rashi}
              </td>
              <td className="py-3 px-3 text-gold-400 font-mono text-xs">
                {formatDegree(p.degree_in_rashi)}
              </td>
              <td className="py-3 px-3 text-white/50 hidden sm:table-cell">
                {p.nakshatra}
              </td>
              <td className="py-3 px-3 text-center text-white/50 hidden sm:table-cell">
                {p.pada}
              </td>
              <td className="py-3 px-3 text-center">
                <span className="inline-flex w-7 h-7 items-center justify-center rounded-lg bg-cosmic-500/10 text-cosmic-300 text-xs font-semibold">
                  {p.house}
                </span>
              </td>
              <td className="py-3 px-3 text-center">
                {p.is_retrograde ? (
                  <span className="badge-red text-xs">R</span>
                ) : (
                  <span className="text-white/20">—</span>
                )}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
