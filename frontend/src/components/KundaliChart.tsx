"use client";

/**
 * North Indian Kundali Chart Component
 * ======================================
 * SVG-based diamond chart with 12 houses in the traditional
 * North Indian layout. Planets are rendered inside their respective houses.
 *
 * Layout (house numbers):
 *        ___________
 *       |\ 12 /\ 11|
 *       | \  /  \ |
 *       |1 \/  10|
 *       |  /\    /\  |
 *       | / 2\ /9 |
 *       |/____\/_____|
 *       |\  3 /\  8 |
 *       | \  /  \  |
 *       |4 \/  7 |
 *       |  /\    /\  |
 *       | / 5\ /6 |
 *       |/____\/_____|
 *
 * Traditional North Indian chart is a diamond (rotated square)
 * inscribed in a larger square, creating 12 triangular houses.
 */

import React from "react";
import type { ChartHouse } from "@/types";

interface Props {
  chart: ChartHouse[];
  label?: string;
}

export default function KundaliChart({ chart, label }: Props) {
  const size = 360;
  const mid = size / 2;
  const pad = 5;

  // The 12 houses in North Indian style:
  // Outer square corners: TL(0,0), TR(s,0), BR(s,s), BL(0,s)
  // Mid points of each side: T(mid,0), R(s,mid), B(mid,s), L(0,mid)
  // Center: C(mid,mid)

  const s = size;
  const m = mid;

  // Define house polygons as arrays of [x,y] points
  // North Indian chart layout — house numbering starts from Ascendant (house 1)
  const housePolygons: { [key: number]: number[][] } = {
    // Top row
    12: [[0, 0], [m, 0], [m, m]],
    1:  [[0, 0], [m, m], [0, m]],
    11: [[m, 0], [s, 0], [m, m]],
    10: [[s, 0], [s, m], [m, m]],

    // Middle-left and middle-right
    2:  [[0, m], [m, m], [0, s]],
    9:  [[m, m], [s, m], [s, s]],

    // Bottom row
    3:  [[0, s], [m, m], [m, s]],
    4:  [[0, s], [0, m], [m, m]],  // Correction needed
    8:  [[m, m], [s, m], [m, s]],  // Correction needed
    7:  [[s, m], [s, s], [m, s]],

    5:  [[0, s], [m, s], [m, m]],
    6:  [[m, s], [s, s], [m, m]],
  };

  // Actually, let's use the canonical North Indian chart layout
  // It's a square with an inscribed diamond, creating 12 triangular houses
  //
  // The outer square has corners at (0,0), (s,0), (s,s), (0,s)
  // The inner diamond has corners at (m,0), (s,m), (m,s), (0,m)
  // where m = s/2
  //
  // House 1 = top center (Ascendant)

  const houses: { points: string; textX: number; textY: number }[] = [
    // House 1 (Ascendant) — top center diamond
    { points: `${m},${pad} ${s-pad},${m} ${m},${m} ${pad},${m}`, textX: m, textY: m * 0.45 },
    // House 2 — top-left triangle (inside left-top)
    { points: `${pad},${pad} ${m},${pad} ${pad},${m}`, textX: m * 0.32, textY: m * 0.45 },
    // House 3 — left-top triangle
    { points: `${pad},${pad} ${pad},${m} ${m},${m}`, textX: m * 0.35, textY: m * 0.72 },
    // House 4 — left center diamond
    { points: `${pad},${m} ${m},${m} ${pad},${s-pad} ${m},${s-pad}`, textX: m * 0.35, textY: m },
    // House 5 — left-bottom triangle
    { points: `${pad},${s-pad} ${m},${m} ${m},${s-pad}`, textX: m * 0.35, textY: m * 1.3 },
    // House 6 — bottom-left triangle
    { points: `${pad},${s-pad} ${m},${s-pad} ${m},${s-pad}`, textX: m * 0.32, textY: m * 1.55 },
    // House 7 — bottom center diamond
    { points: `${m},${s-pad} ${s-pad},${m} ${m},${m} ${pad},${m}`, textX: m, textY: m * 1.55 },
    // House 8 — bottom-right triangle
    { points: `${m},${s-pad} ${s-pad},${s-pad} ${s-pad},${m}`, textX: m * 1.68, textY: m * 1.55 },
    // House 9 — right-bottom triangle
    { points: `${s-pad},${s-pad} ${s-pad},${m} ${m},${m}`, textX: m * 1.65, textY: m * 1.3 },
    // House 10 — right center diamond
    { points: `${s-pad},${m} ${m},${m} ${s-pad},${pad} ${m},${pad}`, textX: m * 1.65, textY: m },
    // House 11 — right-top triangle
    { points: `${s-pad},${pad} ${s-pad},${m} ${m},${m}`, textX: m * 1.65, textY: m * 0.72 },
    // House 12 — top-right triangle
    { points: `${m},${pad} ${s-pad},${pad} ${s-pad},${m}`, textX: m * 1.68, textY: m * 0.45 },
  ];

  // Simplified: Use a clean diamond-in-square layout
  // Let's draw it properly with lines

  return (
    <div className="kundali-chart flex justify-center">
      <svg
        viewBox={`0 0 ${size} ${size}`}
        className="w-full max-w-[360px]"
        style={{ fontFamily: "'Inter', sans-serif" }}
      >
        {/* Outer square */}
        <rect
          x={pad} y={pad}
          width={s - pad * 2} height={s - pad * 2}
          className="house-border"
          strokeWidth="2"
        />

        {/* Inner diamond (connecting midpoints) */}
        <polygon
          points={`${m},${pad} ${s-pad},${m} ${m},${s-pad} ${pad},${m}`}
          className="house-border"
          strokeWidth="1.5"
        />

        {/* Diagonal lines from corners to center */}
        <line x1={pad} y1={pad} x2={m} y2={m} className="house-border" />
        <line x1={s-pad} y1={pad} x2={m} y2={m} className="house-border" />
        <line x1={s-pad} y1={s-pad} x2={m} y2={m} className="house-border" />
        <line x1={pad} y1={s-pad} x2={m} y2={m} className="house-border" />

        {/* Ascendant marker — triangle in house 1 */}
        <polygon
          points={`${m},${pad+8} ${m-8},${pad+20} ${m+8},${pad+20}`}
          className="ascendant-marker"
        />

        {/* House numbers and planets */}
        {chart.map((house, idx) => {
          // Calculate text positions for each house
          const positions = getHouseTextPosition(idx + 1, m, pad, s);

          return (
            <g key={idx}>
              {/* House sign label */}
              <text
                x={positions.signX}
                y={positions.signY}
                textAnchor="middle"
                className="house-label"
                fontSize="9"
              >
                {house.sign.substring(0, 3)}
              </text>

              {/* Planets in this house */}
              {house.planets.map((planet, pi) => (
                <text
                  key={pi}
                  x={positions.planetX}
                  y={positions.planetY + pi * 14}
                  textAnchor="middle"
                  className={`planet-text ${planet.includes("(R)") ? "retrograde" : ""}`}
                  fontSize="11"
                >
                  {planet}
                </text>
              ))}
            </g>
          );
        })}

        {/* Chart label */}
        {label && (
          <text x={m} y={m + 4} textAnchor="middle" fill="rgba(255,255,255,0.15)" fontSize="24" fontWeight="bold">
            {label}
          </text>
        )}
      </svg>
    </div>
  );
}

/**
 * Get text positions for sign label and planets within each house.
 * House numbering: 1 = top center (Ascendant), clockwise.
 */
function getHouseTextPosition(
  houseNum: number,
  m: number,
  pad: number,
  s: number,
): { signX: number; signY: number; planetX: number; planetY: number } {
  // Approximate text positions for each triangular house
  // in the North Indian diamond layout
  const positions: Record<number, { signX: number; signY: number; planetX: number; planetY: number }> = {
    1:  { signX: m, signY: m * 0.35, planetX: m, planetY: m * 0.48 },
    2:  { signX: m * 0.42, signY: m * 0.28, planetX: m * 0.38, planetY: m * 0.42 },
    3:  { signX: m * 0.28, signY: m * 0.65, planetX: m * 0.3, planetY: m * 0.78 },
    4:  { signX: m * 0.35, signY: m, planetX: m * 0.38, planetY: m * 1.1 },
    5:  { signX: m * 0.28, signY: m * 1.38, planetX: m * 0.3, planetY: m * 1.28 },
    6:  { signX: m * 0.42, signY: m * 1.72, planetX: m * 0.38, planetY: m * 1.6 },
    7:  { signX: m, signY: m * 1.65, planetX: m, planetY: m * 1.52 },
    8:  { signX: m * 1.58, signY: m * 1.72, planetX: m * 1.62, planetY: m * 1.6 },
    9:  { signX: m * 1.72, signY: m * 1.38, planetX: m * 1.7, planetY: m * 1.28 },
    10: { signX: m * 1.65, signY: m, planetX: m * 1.62, planetY: m * 1.1 },
    11: { signX: m * 1.72, signY: m * 0.65, planetX: m * 1.7, planetY: m * 0.78 },
    12: { signX: m * 1.58, signY: m * 0.28, planetX: m * 1.62, planetY: m * 0.42 },
  };

  return positions[houseNum] || { signX: m, signY: m, planetX: m, planetY: m };
}
