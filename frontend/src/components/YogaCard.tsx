"use client";

/**
 * Yoga / Dosha Card Component
 * ============================
 * Glassmorphism card displaying a detected yoga or dosha with
 * presence indicator, strength, and description.
 */

import React from "react";
import type { YogaResult } from "@/types";

interface Props {
  yoga: YogaResult;
}

export default function YogaCard({ yoga }: Props) {
  const isDosha = yoga.category === "Dosha";

  return (
    <div
      className={`glass-card p-5 border transition-all ${
        yoga.is_present
          ? isDosha
            ? "border-red-500/20 bg-red-500/5"
            : "border-emerald-500/20 bg-emerald-500/5"
          : "border-white/5"
      }`}
    >
      <div className="flex items-start justify-between mb-2">
        <div>
          <h3 className="font-semibold text-white text-sm">{yoga.name}</h3>
          <span className="text-xs text-white/30">{yoga.category}</span>
        </div>
        <div className="flex items-center gap-2">
          {yoga.strength && yoga.is_present && (
            <span className={`text-xs px-2 py-0.5 rounded-full ${
              isDosha ? "bg-red-500/20 text-red-300" : "bg-emerald-500/20 text-emerald-300"
            }`}>
              {yoga.strength}
            </span>
          )}
          <span
            className={`w-3 h-3 rounded-full ${
              yoga.is_present
                ? isDosha
                  ? "bg-red-400"
                  : "bg-emerald-400"
                : "bg-white/20"
            }`}
          />
        </div>
      </div>
      <p className="text-white/40 text-xs leading-relaxed">{yoga.description}</p>
    </div>
  );
}
