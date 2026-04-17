"use client";

/**
 * Dashboard Page
 * ===============
 * User's main hub — welcome card, stats, recent kundalis, and quick actions.
 */

import { useEffect, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useAuth } from "@/context/AuthContext";
import { getKundaliHistory } from "@/lib/api";
import { formatDate } from "@/lib/utils";
import type { KundaliListItem } from "@/types";

export default function DashboardPage() {
  const { user, isAuthenticated, isLoading } = useAuth();
  const [kundalis, setKundalis] = useState<KundaliListItem[]>([]);
  const [loadingData, setLoadingData] = useState(true);
  const router = useRouter();

  useEffect(() => {
    if (!isLoading && !isAuthenticated) {
      router.push("/login");
    }
  }, [isLoading, isAuthenticated, router]);

  useEffect(() => {
    if (isAuthenticated) {
      getKundaliHistory()
        .then(setKundalis)
        .catch(console.error)
        .finally(() => setLoadingData(false));
    }
  }, [isAuthenticated]);

  if (isLoading || !isAuthenticated) {
    return (
      <div className="min-h-[80vh] flex items-center justify-center">
        <div className="loader" />
      </div>
    );
  }

  return (
    <div className="max-w-6xl mx-auto px-4 py-10">
      {/* ── Welcome Card ──────────────────────────────────────── */}
      <div className="glass-card p-8 mb-8 relative overflow-hidden">
        <div className="absolute top-0 right-0 w-64 h-64 bg-cosmic-500/10 rounded-full blur-[80px]" />
        <div className="relative z-10">
          <p className="text-white/40 text-sm mb-1">Welcome back,</p>
          <h1 className="text-3xl font-display font-bold text-white mb-2">
            {user?.full_name} 🌟
          </h1>
          <p className="text-white/40">
            You have generated <span className="text-cosmic-400 font-semibold">{kundalis.length}</span> kundali{kundalis.length !== 1 ? "s" : ""}.
          </p>
        </div>
      </div>

      {/* ── Stats Cards ───────────────────────────────────────── */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 mb-10">
        <div className="stat-card">
          <span className="text-white/40 text-sm">Total Charts</span>
          <span className="text-3xl font-display font-bold text-white">{kundalis.length}</span>
        </div>
        <div className="stat-card">
          <span className="text-white/40 text-sm">Latest Kundali</span>
          <span className="text-lg font-semibold text-white truncate">
            {kundalis.length > 0 ? kundalis[0].full_name : "—"}
          </span>
        </div>
        <Link href="/generate" className="stat-card group cursor-pointer hover:border-cosmic-500/30 transition-all">
          <span className="text-white/40 text-sm">Quick Action</span>
          <span className="text-lg font-semibold text-cosmic-400 group-hover:text-cosmic-300 transition-colors">
            + Generate New Kundali
          </span>
        </Link>
      </div>

      {/* ── Recent Kundalis ───────────────────────────────────── */}
      <div className="flex items-center justify-between mb-6">
        <h2 className="section-heading text-xl">Recent Kundalis</h2>
        {kundalis.length > 0 && (
          <Link href="/history" className="text-sm text-cosmic-400 hover:text-cosmic-300 transition-colors">
            View all →
          </Link>
        )}
      </div>

      {loadingData ? (
        <div className="flex justify-center py-10">
          <div className="loader" />
        </div>
      ) : kundalis.length === 0 ? (
        <div className="glass-card p-12 text-center">
          <div className="text-5xl mb-4">🌌</div>
          <h3 className="text-xl font-semibold text-white mb-2">No kundalis yet</h3>
          <p className="text-white/40 mb-6">Generate your first Vedic birth chart to get started.</p>
          <Link href="/generate" className="btn-cosmic">
            Generate Kundali
          </Link>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {kundalis.slice(0, 6).map((k) => (
            <Link
              key={k.id}
              href={`/result/${k.id}`}
              className="glass-card-hover p-5 group"
            >
              <div className="flex items-start justify-between mb-3">
                <h3 className="font-semibold text-white group-hover:text-cosmic-300 transition-colors truncate">
                  {k.full_name}
                </h3>
                <span className="badge-cosmic">{k.moon_sign || "—"}</span>
              </div>
              <div className="space-y-1 text-sm text-white/40">
                <p>📅 {formatDate(k.date_of_birth)}</p>
                <p>📍 {k.place_of_birth}</p>
                <p>☀️ Sun: {k.sun_sign || "—"} · 🌙 Moon: {k.moon_sign || "—"}</p>
              </div>
              <div className="mt-3 text-xs text-white/20">
                Created {formatDate(k.created_at)}
              </div>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}
