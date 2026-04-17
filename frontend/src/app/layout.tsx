import type { Metadata } from "next";
import "./globals.css";
import { AuthProvider } from "@/context/AuthContext";
import Navbar from "@/components/Navbar";

export const metadata: Metadata = {
  title: "Jyotish – Vedic Astrology Kundali Generator",
  description:
    "Generate accurate Vedic Kundali charts with planetary positions, Vimshottari Dasha, Yogas, and more. Powered by Swiss Ephemeris.",
  keywords: ["vedic astrology", "kundali", "horoscope", "jyotish", "birth chart", "dasha"],
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className="dark">
      <body className="min-h-screen">
        <div className="stars-bg" />
        <AuthProvider>
          <Navbar />
          <main className="relative z-10">{children}</main>
        </AuthProvider>
      </body>
    </html>
  );
}
