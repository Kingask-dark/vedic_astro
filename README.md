# 🪐 Vedic Astrology Kundali Generator

A production-ready full-stack Vedic Astrology Kundali (birth chart) Generator application.

## 🏗️ Tech Stack

| Layer        | Technology                                  |
|-------------|---------------------------------------------|
| Frontend    | Next.js 14 (App Router), TypeScript, Tailwind CSS |
| Backend     | FastAPI (Python), async                      |
| Astrology   | pyswisseph (Swiss Ephemeris), Lahiri Ayanamsa |
| Database    | PostgreSQL 16 + SQLAlchemy async             |
| Auth        | JWT (python-jose) + bcrypt                   |
| Deployment  | Docker + docker-compose                      |

## ✨ Features

### Kundali Generation
- **9 Vedic Planets**: Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu, Ketu
- **Sidereal Calculations**: Lahiri Ayanamsa via Swiss Ephemeris
- **Rashi Chart (D1)**: North Indian diamond-style SVG chart
- **Navamsa Chart (D9)**: Divisional chart
- **Nakshatra & Pada**: For all planets
- **House Placements**: Whole Sign house system
- **Retrograde Detection**: From planetary speed data

### Dasha System
- **Vimshottari Mahadasha**: Full 120-year cycle
- **Antardasha**: Sub-periods within each Mahadasha
- **Current Period**: Highlighted in the timeline

### Yogas & Doshas
- Gajakesari Yoga
- Budhaditya Yoga
- Pancha Mahapurusha Yogas (Ruchaka, Bhadra, Hamsa, Malavya, Shasha)
- Raj Yoga, Dhana Yoga
- Manglik Dosha
- Kal Sarp Dosha
- Simplified Shadbala scoring

### Other Features
- JWT authentication (register, login, logout)
- Kundali history (saved per user)
- Ashtakoot Gun Milan matchmaking
- Dark mode / Light mode
- Print / PDF export
- JSON download
- Mobile responsive

---

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose installed
- OR: Python 3.12+ and Node.js 20+ for local development

### 1. Clone & Configure

```bash
cd vedic-astrology-app
cp .env.example .env
# Edit .env with your own JWT secret and database credentials
```

### 2. Run with Docker

```bash
docker-compose up --build
```

This starts:
- **PostgreSQL** on port `5432`
- **FastAPI backend** on port `8000` → http://localhost:8000/docs
- **Next.js frontend** on port `3000` → http://localhost:3000

### 3. Run Locally (without Docker)

#### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Set environment variables or create a .env file
# Make sure PostgreSQL is running
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend
```bash
cd frontend
npm install
npm run dev
```

---

## 📡 API Endpoints

| Method | Endpoint                  | Description                | Auth |
|--------|--------------------------|----------------------------|------|
| POST   | `/api/auth/register`     | Register new user          | No   |
| POST   | `/api/auth/login`        | Login, get JWT             | No   |
| GET    | `/api/auth/me`           | Get current user profile   | Yes  |
| POST   | `/api/kundali/generate`  | Generate a new kundali     | Yes  |
| GET    | `/api/kundali/history`   | List saved kundalis        | Yes  |
| GET    | `/api/kundali/{id}`      | Get specific kundali       | Yes  |
| POST   | `/api/kundali/matchmaking` | Gun Milan matchmaking    | Yes  |

Full API docs available at: http://localhost:8000/docs

---

## 📁 Project Structure

```
vedic-astrology-app/
├── docker-compose.yml
├── .env.example
├── README.md
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app/
│       ├── main.py              # FastAPI entry point
│       ├── config.py            # Pydantic Settings
│       ├── api/                 # Route handlers
│       │   ├── auth.py
│       │   ├── kundali.py
│       │   └── deps.py
│       ├── services/            # Business logic
│       │   ├── auth_service.py
│       │   └── kundali_service.py
│       ├── models/              # SQLAlchemy ORM models
│       │   ├── user.py
│       │   └── kundali.py
│       ├── schemas/             # Pydantic request/response
│       │   ├── auth.py
│       │   └── kundali.py
│       ├── astrology/           # Core computation engine
│       │   ├── constants.py     # Rashis, Nakshatras, etc.
│       │   ├── engine.py        # Swiss Ephemeris wrapper
│       │   ├── charts.py        # D1, D9 chart builders
│       │   ├── dasha.py         # Vimshottari Dasha
│       │   ├── yogas.py         # Yoga/Dosha detection
│       │   └── transit.py       # Gochar/transits
│       ├── database/            # DB engine and session
│       └── utils/               # JWT, password hashing
└── frontend/
    ├── Dockerfile
    ├── package.json
    ├── tailwind.config.ts
    └── src/
        ├── app/                 # Next.js App Router pages
        │   ├── page.tsx         # Landing
        │   ├── login/
        │   ├── register/
        │   ├── dashboard/
        │   ├── generate/
        │   ├── result/[id]/
        │   └── history/
        ├── components/          # React components
        │   ├── KundaliChart.tsx  # North Indian SVG chart
        │   ├── PlanetTable.tsx
        │   ├── DashaTimeline.tsx
        │   ├── YogaCard.tsx
        │   └── Navbar.tsx
        ├── context/             # Auth context
        ├── lib/                 # API client, utilities
        └── types/               # TypeScript interfaces
```

---

## 🧮 How the Astrology Engine Works

1. **Julian Day**: Birth date/time/timezone → Julian Day Number (UT)
2. **Ayanamsa**: Lahiri Ayanamsa applied via `swe.set_sid_mode(SIDM_LAHIRI)`
3. **Planets**: `swe.calc_ut()` with `FLG_SIDEREAL | FLG_SPEED` for all planets
4. **Ketu**: Calculated as 180° from Rahu (Mean Node)
5. **Houses**: Whole Sign system via `swe.houses_ex()` with sidereal flag
6. **Nakshatras**: `longitude / 13.333°` → nakshatra index, pada from sub-division
7. **Dasha**: Moon's nakshatra lord → Vimshottari sequence with balance calculation
8. **Yogas**: Rule-based detection from house/sign placements

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.
