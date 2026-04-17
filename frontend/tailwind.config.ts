import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./src/pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/components/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  darkMode: "class",
  theme: {
    extend: {
      colors: {
        // Cosmic astrology palette
        cosmic: {
          50: "#f0f0ff",
          100: "#e0dffe",
          200: "#c7c4fd",
          300: "#a5a0fb",
          400: "#8b7cf7",
          500: "#7c5cf1",
          600: "#6d3de5",
          700: "#5e30c1",
          800: "#4d299d",
          900: "#41277e",
          950: "#271556",
        },
        gold: {
          50: "#fffbeb",
          100: "#fef3c7",
          200: "#fde68a",
          300: "#fcd34d",
          400: "#fbbf24",
          500: "#f59e0b",
          600: "#d97706",
          700: "#b45309",
          800: "#92400e",
          900: "#78350f",
        },
        night: {
          50: "#f5f5f7",
          100: "#e5e5ea",
          200: "#c7c7d1",
          300: "#a0a0b0",
          400: "#73738a",
          500: "#545470",
          600: "#44445a",
          700: "#383849",
          800: "#2d2d3d",
          900: "#1c1c2e",
          950: "#0f0f1a",
        },
      },
      fontFamily: {
        sans: ["Inter", "system-ui", "sans-serif"],
        display: ["Outfit", "system-ui", "sans-serif"],
      },
      animation: {
        "glow": "glow 2s ease-in-out infinite alternate",
        "float": "float 6s ease-in-out infinite",
        "shimmer": "shimmer 2.5s linear infinite",
        "spin-slow": "spin 15s linear infinite",
        "pulse-soft": "pulse-soft 3s ease-in-out infinite",
      },
      keyframes: {
        glow: {
          "0%": { boxShadow: "0 0 20px rgba(124, 92, 241, 0.3)" },
          "100%": { boxShadow: "0 0 40px rgba(124, 92, 241, 0.6)" },
        },
        float: {
          "0%, 100%": { transform: "translateY(0px)" },
          "50%": { transform: "translateY(-20px)" },
        },
        shimmer: {
          "0%": { backgroundPosition: "-200% 0" },
          "100%": { backgroundPosition: "200% 0" },
        },
        "pulse-soft": {
          "0%, 100%": { opacity: "0.6" },
          "50%": { opacity: "1" },
        },
      },
      backgroundImage: {
        "gradient-cosmic": "linear-gradient(135deg, #1c1c2e 0%, #271556 50%, #0f0f1a 100%)",
        "gradient-gold": "linear-gradient(135deg, #fbbf24 0%, #f59e0b 50%, #d97706 100%)",
        "shimmer-gradient": "linear-gradient(90deg, transparent, rgba(255,255,255,0.08), transparent)",
      },
    },
  },
  plugins: [],
};

export default config;
