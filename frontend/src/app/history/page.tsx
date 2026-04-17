"use client";

/**
 * History Page
 * =============
 * List all saved kundalis with links to view each one.
 */

import { useEffect, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useAuth } from "@/context/AuthContext";
import { getKundaliHistory } from "@/lib/api";
import { formatDate, SIGN_EMOJIS } from "@/lib/utils";
import type { KundaliListItem } from "@/types";

export default function HistoryPage() {
  const { isAuthenticated, isLoading } = useAuth();
  const [kundalis, setKundalis] = useState<KundaliListItem[]>([]);
  const [loading, setLoading] = useState(true);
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
        .finally(() => setLoading(false));
    }
  }, [isAuthenticated]);

  if (isLoading) {
    return (
      <div className="min-h-[80vh] flex items-center justify-center">
        <div className="loader" />
      </div>
    );
  }

  return (
    <div className="max-w-5xl mx-auto px-4 py-10">
      <div className="flex items-center justify-between mb-8">
        <h1 className="text-3xl font-display font-bold text-white">Saved Kundalis</h1>
        <Link href="/generate" className="btn-cosmic text-sm">
          + New Kundali
        </Link>
      </div>

      {loading ? (
        <div className="flex justify-center py-10">
          <div className="loader" />
        </div>
      ) : kundalis.length === 0 ? (
        <div className="glass-card p-12 text-center">
          <div className="text-5xl mb-4">📜</div>
          <h3 className="text-xl font-semibold text-white mb-2">No saved kundalis</h3>
          <p className="text-white/40 mb-6">Your generated kundalis will appear here.</p>
          <Link href="/generate" className="btn-cosmic">Generate Your First Kundali</Link>
        </div>
      ) : (
        <div className="space-y-3">
          {kundalis.map((k) => (
            <Link
              key={k.id}
              href={`/result/${k.id}`}
              className="glass-card-hover p-5 flex flex-col sm:flex-row sm:items-center gap-4 group block"
            >
              {/* Name + Details */}
              <div className="flex-1 min-w-0">
                <h3 className="font-semibold text-white group-hover:text-cosmic-300 transition-colors truncate">
                  {k.full_name}
                </h3>
                <div className="flex flex-wrap gap-x-4 gap-y-1 text-sm text-white/40 mt-1">
                  <span>📅 {formatDate(k.date_of_birth)}</span>
                  <span>📍 {k.place_of_birth}</span>
                </div>
              </div>

              {/* Badges */}
              <div className="flex items-center gap-2 flex-shrink-0">
                <span className="badge-gold text-xs">
                  ☀️ {k.sun_sign || "—"}
                </span>
                <span className="badge-cosmic text-xs">
                  🌙 {k.moon_sign || "—"}
                </span>
              </div>

              {/* Arrow */}
              <div className="text-white/20 group-hover:text-cosmic-400 transition-colors text-lg hidden sm:block">
                →
              </div>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}
