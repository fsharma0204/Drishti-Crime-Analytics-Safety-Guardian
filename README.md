# Drishti: Crime Analytics and Data-Driven Personal Safety Guardian for Delhi

[![Django Version](https://img.shields.io/badge/Django-5.2%20LTS-092E20?logo=django)](https://www.djangoproject.com/)
[![Python Version](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://www.python.org/)
[![Database](https://img.shields.io/badge/Database-SQLite3-003B57?logo=sqlite)](https://www.sqlite.org/)
[![Visualizations](https://img.shields.io/badge/Plotly.js-Vendored%20Locally-3F4F75)](https://plotly.com/javascript/)
[![License](https://img.shields.io/badge/License-GODL--India%20%2F%20Academic-green)](https://data.gov.in)

> **Sidebar Tagline:** Crime Analytics and Personal Safety Guardian for Delhi  
> **Academic Context:** MCA 1st-Semester Minor Project (Specialization: Data Analytics)  
> **Institution:** Jagan Institute of Management Studies (JIMS Rohini) / Guru Gobind Singh Indraprastha University (GGSIPU)

---

## 🚨 Emergency Disclaimer
**In an immediate emergency or crime in progress, call 112 (National Emergency Helpline).**  
Drishti is an academic analytics and decision-support tool. It does not replace emergency response services.

---

## 📖 Project Overview
Drishti is an end-to-end web system built with **Django 5.2 LTS** and designed around two synergistic pillars:
1. **Part A: Crime Analytics Dashboard (Phase 2):** An evidence-based exploration platform built on **14,062+ verified NCRB incident records** across 25+ years (2001–2025) and 22 Delhi policing precincts. Includes year-over-year trends, top categories, district exposure comparisons, a part-to-whole composition stacked bar, and a Leaflet choropleth map with Caution Index rankings.
2. **Part B: Safe Trip Guardian (Phase 3):** An active personal safety monitor with graduated escalation (`ACTIVE -> CHECKIN_PENDING -> ESCALATING -> ALERT_SENT`), server-side timers, and dynamic check-in intervals adjusted via route crime exposure ($R$).
3. **Part C: Simulation Demo Mode (Phase 4):** Reviewer evaluation mode using real OSRM routing, an on-screen Contact Inbox, and simulated vehicle route progression.

---

## ⚖️ Honest Analytics Principles (Hard Rules)
- **Reported count is not a crime rate:** Visualizations show police-registered First Information Reports (FIRs), not absolute victimization rates.
- **No false safety claims:** Places are never labeled "safe" or "unsafe"; only *"higher/lower reported-crime exposure"*.
- **Caution Index Formula:**
  $$R = \left( \frac{\text{District Reported Count}}{\text{Delhi Average District Count}} \right) \times T$$
  *(where $T = 1.0$ baseline, as hourly timestamps are not published in open district tables).*
- **Strict Percentage Baseline:** Year-over-year percentage change is only computed when the previous period value is strictly $> 0$. Missing data is never coerced to zero.
- **Zero Synthetic Crime Data:** All crime records are 100% verified from official government sources (NCRB / OpenCity).

---

## 🛠️ Tech Stack
- **Backend:** Python 3.10.11, Django 5.2.18 LTS
- **API Framework:** Django REST Framework (Session Auth + CSRF protection)
- **Data Analysis & GIS:** Pandas 2.3.3, Shapely 2.1.2
- **Frontend / Visualizations:** Server-rendered templates, Vanilla JavaScript, Plotly.js 2.35.2 (vendored locally, zero CDN runtime), Leaflet 1.9.4
- **Design System:** Dark Futuristic aesthetic (Google Fonts: *Outfit* & *Space Grotesk*), glassmorphism cards, neon cyan accents (`#00F0FF`), full light/dark mode toggle.

---

## 🚀 Quickstart & Setup

### 1. Clone & Navigate
```bash
cd c:\Users\DELL\Desktop\drishtii
```

### 2. Environment Configuration
Copy `.env.example` to `.env`:
```bash
copy .env.example .env
```

### 3. Install Dependencies
```bash
python -m pip install -r requirements.txt
```

### 4. Run Database Migrations
```bash
python manage.py migrate
```

### 5. Ingest Verified NCRB Datasets
```bash
python manage.py import_crime_data --file data/raw/01_District_wise_crimes_committed_IPC_2001_2012.csv
python manage.py import_crime_data --file data/raw/crime_data.csv --title "NCRB Crime in India 2014" --years "2014"
```

### 6. Run Test Suite
```bash
python manage.py test crime_dashboard
```

### 7. Launch Development Server
```bash
python manage.py runserver
```
Visit `http://127.0.0.1:8000/` in your browser.

---

## 📁 Repository Structure
```
drishti/
├── manage.py
├── requirements.txt
├── .env.example
├── .env
├── .gitignore
├── README.md
├── drishti/                  # Project configuration
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── crime_dashboard/          # Phase 2 App: Analytics & Ingestion
│   ├── models.py             # DatasetSource, ImportJob, CrimeRecord
│   ├── services/
│   │   └── importer.py       # Strict CSV importer with SHA-256 deduplication
│   ├── analytics.py          # Caution Index R & KPI computation engine
│   ├── views.py              # Web views & CSV streaming export
│   ├── api.py                # REST endpoints for charts & map data
│   ├── urls.py
│   └── tests.py              # Automated test suite
├── safe_trip/                # Phase 3 App: Guardian state machine
├── demo_mode/                # Phase 4 App: Viva simulation mode
├── data/
│   └── raw/                  # Verified NCRB CSV datasets
├── static/
│   ├── css/drishti.css       # Futuristic Dark Design System
│   ├── js/                   # Chart & Map initialization
│   ├── data/                 # Delhi District GeoJSON
│   └── vendor/               # Locally vendored Plotly.js & Leaflet
└── templates/
    ├── base.html             # Master layout with Emergency Banner
    └── crime_dashboard/      # Home, Dashboard, Provenance, About
```
