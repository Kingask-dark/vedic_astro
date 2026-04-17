"use client";

/**
 * Navbar Component
 * =================
 * Responsive navigation with auth-aware menu, mobile hamburger, and dark mode toggle.
 */

import React, { useState } from "react";
import Link from "next/link";
import { useAuth } from "@/context/AuthContext";
import ThemeToggle from "./ThemeToggle";

export default function Navbar() {
  const { user, isAuthenticated, logout } = useAuth();
  const [mobileOpen, setMobileOpen] = useState(false);

  return (
    <nav className="sticky top-0 z-50 border-b border-white/5 bg-night-950/80 backdrop-blur-xl no-print">
      <div className="max-w-6xl mx-auto px-4 h-16 flex items-center justify-between">
        {/* Logo */}
        <Link href="/" className="flex items-center gap-2 group">
          <span className="text-2xl group-hover:animate-spin-slow">🪐</span>
          <span className="font-display font-bold text-lg bg-gradient-to-r from-gold-400 to-gold-500 bg-clip-text text-transparent">
            Jyotish
          </span>
        </Link>

        {/* Desktop Nav */}
        <div className="hidden md:flex items-center gap-6">
          {isAuthenticated ? (
            <>
              <Link href="/dashboard" className="text-sm text-white/50 hover:text-white transition-colors">
                Dashboard
              </Link>
              <Link href="/generate" className="text-sm text-white/50 hover:text-white transition-colors">
                Generate
              </Link>
              <Link href="/history" className="text-sm text-white/50 hover:text-white transition-colors">
                History
              </Link>
              <div className="h-4 w-px bg-white/10" />
              <span className="text-sm text-white/30 truncate max-w-[120px]">
                {user?.full_name}
              </span>
              <button
                onClick={logout}
                className="text-sm text-white/50 hover:text-red-400 transition-colors"
              >
                Logout
              </button>
            </>
          ) : (
            <>
              <Link href="/login" className="text-sm text-white/50 hover:text-white transition-colors">
                Sign In
              </Link>
              <Link href="/register" className="btn-cosmic text-sm px-4 py-2">
                Get Started
              </Link>
            </>
          )}
          <ThemeToggle />
        </div>

        {/* Mobile menu toggle */}
        <button
          className="md:hidden text-white/60 hover:text-white p-2"
          onClick={() => setMobileOpen(!mobileOpen)}
        >
          {mobileOpen ? "✕" : "☰"}
        </button>
      </div>

      {/* Mobile Nav */}
      {mobileOpen && (
        <div className="md:hidden border-t border-white/5 bg-night-950/95 backdrop-blur-xl px-4 py-4 space-y-3">
          {isAuthenticated ? (
            <>
              <Link href="/dashboard" onClick={() => setMobileOpen(false)} className="block text-white/60 py-2">
                Dashboard
              </Link>
              <Link href="/generate" onClick={() => setMobileOpen(false)} className="block text-white/60 py-2">
                Generate Kundali
              </Link>
              <Link href="/history" onClick={() => setMobileOpen(false)} className="block text-white/60 py-2">
                History
              </Link>
              <div className="border-t border-white/10 pt-3">
                <p className="text-white/30 text-sm mb-2">{user?.full_name}</p>
                <button onClick={logout} className="text-red-400 text-sm">
                  Logout
                </button>
              </div>
            </>
          ) : (
            <>
              <Link href="/login" onClick={() => setMobileOpen(false)} className="block text-white/60 py-2">
                Sign In
              </Link>
              <Link href="/register" onClick={() => setMobileOpen(false)} className="block btn-cosmic text-center">
                Get Started
              </Link>
            </>
          )}
        </div>
      )}
    </nav>
  );
}
