"use client";

/**
 * Landing Page
 * =============
 * Hero section with cosmic background, feature cards, and CTA.
 */

import Link from "next/link";
import { useAuth } from "@/context/AuthContext";

const FEATURES = [
  {
    icon: "🪐",
    title: "Accurate Planetary Positions",
    desc: "Swiss Ephemeris-powered sidereal calculations with Lahiri Ayanamsa for all 9 Vedic planets.",
  },
  {
    icon: "📊",
    title: "North Indian Kundali Chart",
    desc: "Traditional diamond-style Rashi and Navamsa (D9) charts rendered with precision.",
  },
  {
    icon: "⏳",
    title: "Vimshottari Dasha",
    desc: "Complete Mahadasha and Antardasha timeline from birth, with current running period highlighted.",
  },
  {
    icon: "✨",
    title: "Yoga & Dosha Detection",
    desc: "Gajakesari, Budhaditya, Raj Yoga, Manglik Dosha, Kal Sarp Dosha, and more.",
  },
  {
    icon: "💑",
    title: "Kundali Matchmaking",
    desc: "Ashtakoot Gun Milan — 8 factor compatibility scoring for marriage compatibility.",
  },
  {
    icon: "📥",
    title: "Export & Download",
    desc: "Print or download your Kundali as a PDF. Save unlimited charts to your account.",
  },
];

export default function LandingPage() {
  const { isAuthenticated } = useAuth();

  return (
    <div className="relative">
      {/* ── Hero Section ──────────────────────────────────────── */}
      <section className="relative min-h-[90vh] flex items-center justify-center px-4">
        {/* Decorative orbs */}
        <div className="absolute top-20 left-10 w-72 h-72 bg-cosmic-500/20 rounded-full blur-[120px] animate-pulse-soft" />
        <div className="absolute bottom-20 right-10 w-96 h-96 bg-gold-500/10 rounded-full blur-[150px] animate-pulse-soft" />

        <div className="text-center max-w-4xl mx-auto relative z-10">
          {/* Badge */}
          <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-cosmic-500/10 border border-cosmic-500/20 mb-8">
            <span className="w-2 h-2 rounded-full bg-cosmic-400 animate-pulse" />
            <span className="text-sm text-cosmic-300 font-medium">Powered by Swiss Ephemeris</span>
          </div>

          {/* Main heading */}
          <h1 className="text-5xl md:text-7xl font-display font-bold mb-6 leading-tight">
            <span className="bg-gradient-to-r from-white via-white to-white/60 bg-clip-text text-transparent">
              Vedic Astrology
            </span>
            <br />
            <span className="bg-gradient-to-r from-gold-300 via-gold-400 to-gold-500 bg-clip-text text-transparent">
              Kundali Generator
            </span>
          </h1>

          <p className="text-lg md:text-xl text-white/50 max-w-2xl mx-auto mb-10 leading-relaxed">
            Generate precise Vedic birth charts with planetary positions, Nakshatra analysis,
            Vimshottari Dasha, Yoga detection, and traditional North Indian chart visualization.
          </p>

          {/* CTA Buttons */}
          <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
            <Link
              href={isAuthenticated ? "/generate" : "/register"}
              className="btn-cosmic text-lg px-8 py-4"
            >
              <span>✨</span>
              Generate Your Kundali
            </Link>
            <Link href={isAuthenticated ? "/dashboard" : "/login"} className="btn-ghost text-lg px-8 py-4">
              {isAuthenticated ? "Go to Dashboard" : "Sign In"}
            </Link>
          </div>
        </div>
      </section>

      {/* ── Features Grid ─────────────────────────────────────── */}
      <section className="px-4 py-20 max-w-6xl mx-auto">
        <div className="text-center mb-16">
          <h2 className="section-heading mb-4">Comprehensive Vedic Analysis</h2>
          <p className="text-white/40 max-w-xl mx-auto">
            Everything you need for a complete Jyotish reading, calculated with astronomical precision.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {FEATURES.map((feature) => (
            <div key={feature.title} className="glass-card-hover p-6 group">
              <div className="text-4xl mb-4 group-hover:scale-110 transition-transform duration-300">
                {feature.icon}
              </div>
              <h3 className="text-lg font-semibold text-white mb-2">{feature.title}</h3>
              <p className="text-white/40 text-sm leading-relaxed">{feature.desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* ── How It Works ──────────────────────────────────────── */}
      <section className="px-4 py-20 max-w-4xl mx-auto">
        <div className="text-center mb-16">
          <h2 className="section-heading mb-4">How It Works</h2>
        </div>

        <div className="space-y-8">
          {[
            { step: "01", title: "Enter Birth Details", desc: "Provide date, exact time, and place of birth with coordinates." },
            { step: "02", title: "Astronomical Computation", desc: "Swiss Ephemeris calculates precise sidereal planetary positions using Lahiri Ayanamsa." },
            { step: "03", title: "Complete Analysis", desc: "Get your Rashi chart, Navamsa, Dasha timeline, Yogas, and Doshas — all in one view." },
          ].map((item) => (
            <div key={item.step} className="flex items-start gap-6 glass-card p-6">
              <div className="flex-shrink-0 w-14 h-14 rounded-xl bg-gradient-to-br from-cosmic-500 to-cosmic-700 flex items-center justify-center font-display font-bold text-lg">
                {item.step}
              </div>
              <div>
                <h3 className="text-lg font-semibold text-white mb-1">{item.title}</h3>
                <p className="text-white/40 text-sm">{item.desc}</p>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* ── Footer ────────────────────────────────────────────── */}
      <footer className="border-t border-white/5 py-8 px-4 text-center">
        <p className="text-white/30 text-sm">
          © {new Date().getFullYear()} Jyotish — Vedic Astrology Kundali Generator. Built with precision.
        </p>
      </footer>
    </div>
  );
}
