
# 🛡️ Drishti – Crime Analytics and Data-Driven Personal Safety Guardian for Delhi

> Transforming crime data into meaningful insights for informed travel decisions and personal safety awareness.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2_LTS-092E20?logo=django)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analytics-150458?logo=pandas)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-3F4F75?logo=plotly)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

---

## 📌 Project Overview

**Drishti** is a data-driven web-based application designed to analyze historical crime patterns across Delhi and enhance personal safety awareness through interactive visualizations, geographical crime analysis, route exposure assessment, and automated safety check-in mechanisms.

The project integrates data analytics, geographical information systems (GIS), web development, and personal safety monitoring into a unified platform.

Drishti utilizes historical crime datasets sourced from the National Crime Records Bureau (NCRB) and public data repositories to provide meaningful insights into reported crime patterns.

The system combines three major modules:

- Crime Analytics Dashboard
- Safe Trip Guardian
- Interactive Journey and Emergency Alert Simulation

---

## 🎓 Academic Information

| Particular | Details |
|---|---|
| Project Name | Drishti |
| Project Type | Minor Project |
| Course | Master of Computer Applications (MCA) |
| Semester | First Semester |
| Specialization | Data Analytics |
| Institution | Jagan Institute of Management Studies (JIMS), Rohini |
| University | Guru Gobind Singh Indraprastha University (GGSIPU) |
| Academic Year | 2026 |
| Project Status | Completed |

---

## ❓ Problem Statement

Personal safety and crime awareness are significant concerns in metropolitan cities like Delhi.

Although historical crime data is publicly available, it is often presented in complex statistical formats that make it difficult for ordinary users to understand crime patterns and compare geographical areas.

Traditional crime reporting systems primarily focus on historical information rather than integrating crime analysis with personal safety monitoring.

Drishti addresses this gap by transforming historical crime records into interactive visualizations and integrating them with a data-driven journey monitoring and emergency alert simulation system.

---

## 🎯 Project Objectives

- To analyze historical crime data across Delhi.
- To identify crime patterns, trends, and geographical distributions.
- To develop an interactive crime analytics dashboard.
- To visualize district-wise reported crime exposure.
- To calculate a data-driven Caution Index.
- To integrate geographical route analysis with personal safety monitoring.
- To implement automated safety check-ins and escalation mechanisms.
- To demonstrate emergency alert workflows through interactive simulations.
- To promote informed decision-making through accessible data analytics.

---

## ✨ Key Features

### 1. Crime Analytics Dashboard

- Interactive crime statistics and visualizations.
- Year-wise crime trend analysis.
- District-wise crime comparisons.
- Crime category analysis.
- Year-over-year percentage analysis.
- Crime composition charts.
- Interactive geographical crime maps.
- CSV data export functionality.
- Historical crime dataset exploration.

### 2. Safe Trip Guardian

- Journey monitoring interface.
- Route-based reported crime exposure assessment.
- Dynamic safety check-in intervals.
- Server-side safety timers.
- Missed check-in detection.
- Graduated emergency escalation.
- Emergency contact management.

### 3. Interactive Journey Simulation

- Simulated vehicle movement along geographical routes.
- OSRM-based route integration.
- Interactive journey checkpoints.
- Safety confirmation prompts.
- Simulated emergency situations.
- Emergency contact inbox demonstration.
- Visual representation of distress alerts.

### 4. User Interface

- Modern and responsive web interface.
- Dark and light mode support.
- Interactive dashboards and geographical maps.
- Futuristic design with glassmorphism elements.
- Desktop and mobile-friendly layouts.
- User-friendly navigation.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Django 5.2 LTS |
| API Framework | Django REST Framework |
| Frontend | HTML5, CSS3, JavaScript |
| Database | SQLite3 |
| Data Analysis | Pandas |
| Data Visualization | Plotly.js |
| Geographical Mapping | Leaflet.js |
| Geospatial Processing | Shapely, GeoJSON |
| Routing | OSRM |
| Environment Configuration | Python-dotenv |
| Browser Testing | Playwright |
| Version Control | Git and GitHub |

---

## 📊 Dataset Information

The project utilizes historical crime data obtained from official and publicly available crime data repositories.

According to the project's dataset documentation:

| Parameter | Details |
|---|---|
| Data Sources | NCRB and public data repositories |
| Geographical Coverage | Delhi |
| Historical Coverage | 2001–2025 |
| Crime Data Records | 14,062+ |
| Policing Precincts | 22 |
| Data Format | CSV |
| Data Processing | Python and Pandas |

### Data Sources

- National Crime Records Bureau (NCRB)
- Open Government Data Platform India
- OpenCity Data Portal

**Reference Websites:**

- https://www.ncrb.gov.in/
- https://www.data.gov.in/
- https://data.opencity.in/

### Data Preprocessing

The data processing methodology includes:

- Dataset collection and ingestion.
- Data validation.
- Data cleaning and standardization.
- Duplicate record detection using SHA-256.
- Crime category classification.
- District-wise data aggregation.
- Statistical analysis.
- Handling missing and unavailable values.

---

## 📈 Caution Index

Drishti uses a Caution Index to compare reported crime exposure across geographical areas.

$$
R = \frac{\text{District Reported Crime Count}}{\text{Delhi Average District Crime Count}} \times T
$$

Where:

- **R** represents the Caution Index.
- **District Reported Crime Count** represents the reported crime count of a selected district.
- **Delhi Average District Crime Count** represents the average reported crime count across the relevant districts.
- **T** represents the temporal adjustment factor.

The temporal adjustment factor is maintained at a baseline value of **1.0** because hourly crime information is unavailable in the underlying district-level datasets.

A higher Caution Index indicates relatively higher reported crime exposure, while a lower value indicates relatively lower reported crime exposure.

The index does not represent the probability of experiencing a crime.

---

## ⚙️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Web Interface]
    B --> C[Django Backend]
    C --> D[Crime Analytics Module]
    C --> E[Safe Trip Guardian]
    C --> F[Simulation Module]
    D --> G[Pandas and Analytics Engine]
    G --> H[(SQLite Database)]
    D --> I[Plotly and Leaflet Visualizations]
    E --> J[Route Exposure Assessment]
    J --> K[Safety Check-In Mechanism]
    K --> L[Emergency Escalation]
    F --> M[Journey and Alert Simulation]
```

---

## 🔄 Project Methodology

### Phase 1: Data Collection

Historical crime datasets were collected from official and publicly available crime data sources.

### Phase 2: Data Processing and Analysis

The collected datasets were cleaned, validated, standardized, and processed using Python and Pandas.

Statistical analysis was performed to identify crime trends and geographical distributions.

### Phase 3: Dashboard Development

Interactive charts, graphs, statistical summaries, and geographical maps were developed using Plotly.js and Leaflet.js.

### Phase 4: Personal Safety Guardian

A journey monitoring system was integrated with route exposure assessment, dynamic check-ins, and missed check-in escalation.

### Phase 5: Simulation and Testing

Journey progression, safety confirmation, emergency escalation, responsive layouts, and user interactions were evaluated through simulation and browser verification.

---

## 🚨 Safety Escalation Mechanism

Drishti implements a graduated safety escalation workflow.

```mermaid
flowchart TD
    A[Journey Active] --> B[Safety Check-In]
    B --> C{Check-In Received?}
    C -->|Yes| D[Continue Journey]
    D --> B
    C -->|No| E[Escalation Initiated]
    E --> F[Alert Mechanism]
    F --> G[Emergency Contact Notification or Simulation]
```

### Guardian States

| State | Description |
|---|---|
| ACTIVE | Journey monitoring is active |
| CHECKIN_PENDING | Waiting for safety confirmation |
| ESCALATING | A missed check-in initiates escalation |
| ALERT_SENT | The configured alert workflow has been triggered |

Emergency alerts are demonstrated through the simulation module. Actual notification delivery depends on the configured notification backend.

---

## 📁 Project Structure

```text
Drishti/
│
├── drishti/                   # Django project configuration
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── crime_dashboard/           # Crime analytics module
│   ├── models.py
│   ├── views.py
│   ├── analytics.py
│   ├── api.py
│   ├── urls.py
│   ├── tests.py
│   └── services/
│       └── importer.py
│
├── safe_trip/                 # Personal safety guardian
├── demo_mode/                 # Journey simulation module
│
├── data/
│   └── raw/                   # Historical crime datasets
│
├── static/
│   ├── css/                   # Stylesheets
│   ├── js/                    # JavaScript files
│   ├── data/                  # Geographical data
│   └── vendor/                # Visualization libraries
│
├── templates/                 # HTML templates
├── docs/                      # Project documentation
│   └── screenshots/
│
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
├── run.bat
├── test.bat
├── capture_screenshots.py
├── verify_cockpit_full.py
└── README.md
```

---

## 🚀 Installation and Setup

### Prerequisites

Make sure the following software is installed:

- Python 3.10 or above
- Git
- pip
- A modern web browser

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Drishti-Crime-Analytics-Safety-Guardian.git
cd Drishti-Crime-Analytics-Safety-Guardian
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file using `.env.example`.

**Windows:**

```bash
copy .env.example .env
```

**Linux/macOS:**

```bash
cp .env.example .env
```

Configure the required environment variables and generate a unique Django secret key.

Do not commit the `.env` file or confidential credentials to GitHub.

### Step 5: Apply Database Migrations

```bash
python manage.py migrate
```

### Step 6: Import Crime Datasets

```bash
python manage.py import_crime_data --file data/raw/01_District_wise_crimes_committed_IPC_2001_2012.csv
```

```bash
python manage.py import_crime_data --file data/raw/crime_data.csv --title "NCRB Crime in India 2014" --years "2014"
```

Import any additional datasets using their corresponding files and metadata to reproduce the complete dashboard.

### Step 7: Run the Development Server

```bash
python manage.py runserver
```

Open the following URL in your browser:

```text
http://127.0.0.1:8000/
```

---

## 🌐 Application Modules

| Module | Endpoint |
|---|---|
| Home Page | `/` |
| Crime Analytics Dashboard | `/dashboard/` |
| Safe Trip Guardian | `/guardian/` |
| Emergency Contacts | `/guardian/contacts/` |
| About Project | `/about/` |

---

## 📸 Project Screenshots

### Home Page

![Home Page](docs/screenshots/01_home_hero_desktop.png)

### Crime Analytics Dashboard

![Crime Analytics Dashboard](docs/screenshots/03_crime_analytics_dashboard_desktop.png)

### Safe Trip Guardian

![Safe Trip Guardian](docs/screenshots/02_safe_trip_cockpit_desktop.png)

### Journey Simulation

![Journey Simulation](docs/screenshots/cockpit_driving_active.png)

### Safety Check-In

![Safety Check-In](docs/screenshots/cockpit_checkpoint_modal.png)

### Emergency Alert Simulation

![Emergency Alert](docs/screenshots/cockpit_distress_escalation.png)

### Mobile Responsive Interface

![Mobile Interface](docs/screenshots/cockpit_mobile.png)

---

## 🧪 Testing

The project includes automated testing and browser verification scripts.

### Run Django Tests

```bash
python manage.py test
```

### Install Browser Testing Dependencies

```bash
python -m pip install playwright
python -m playwright install chromium
```

### Capture Application Screenshots

With the development server running:

```bash
python capture_screenshots.py
```

### Verify Guardian Workflow

```bash
python verify_cockpit_full.py
```

The verification scripts cover:

- Desktop and mobile interfaces.
- Dashboard accessibility.
- Journey simulation.
- Safety checkpoint interactions.
- Emergency escalation simulation.

---

## 🔐 Security and Data Privacy

- Environment-based configuration.
- Django CSRF protection.
- Session-based authentication for configured API endpoints.
- Separation of confidential configuration from source code.
- Local database exclusion from version control.
- Responsible use of historical crime data.
- Simulation-based emergency alert demonstration.

---

## 📋 Responsible Data Analytics

Drishti follows responsible data interpretation principles:

- Reported crime counts are not equivalent to crime rates.
- Historical data does not guarantee future safety.
- Areas are not classified as absolutely safe or unsafe.
- Missing data is not automatically treated as zero.
- Percentage changes are calculated only when a valid positive baseline exists.
- Crime exposure assessments depend on available historical records.

The platform is designed to support awareness and informed decision-making rather than predict individual criminal incidents.

---

## 🏆 Project Outcomes

The project demonstrates the practical integration of data analytics, geographical visualization, and full-stack web development.

Major outcomes include:

- Transformation of historical crime records into accessible visual insights.
- Interactive analysis of crime trends across Delhi.
- Geographical representation of reported crime exposure.
- Development of a data-driven Caution Index.
- Integration of journey monitoring and safety check-in mechanisms.
- Demonstration of emergency escalation workflows.
- Development of a responsive and interactive web application.

---

## 🔮 Future Scope

Potential future enhancements include:

- Real-time crime data integration.
- GPS-based live location tracking.
- Dedicated Android and iOS applications.
- Machine learning-based crime trend forecasting.
- Real-time SMS and push notification integration.
- Advanced route comparison and recommendation systems.
- Population-adjusted crime exposure analysis.
- Expansion to other metropolitan cities across India.
- Cloud deployment and improved scalability.
- Integration with authorized emergency response systems.

---

## 👩‍💻 Developer Information

**Developed by:** Your Name

**Course:** Master of Computer Applications (MCA)

**Specialization:** Data Analytics

**Institution:** Jagan Institute of Management Studies (JIMS), Rohini

**University:** Guru Gobind Singh Indraprastha University

**GitHub:** https://github.com/YOUR_USERNAME

---

## 🙏 Acknowledgements

Special thanks to:

- Jagan Institute of Management Studies (JIMS), Rohini.
- Guru Gobind Singh Indraprastha University.
- Faculty members and project mentors.
- National Crime Records Bureau (NCRB).
- Open Government Data Platform India.
- OpenCity Data Portal.
- The open-source developer community.

---

## 📜 License and Data Attribution

This project has been developed for academic and educational purposes.

Third-party datasets, mapping resources, and software libraries remain subject to their respective licenses and attribution requirements.

---

## ⚠️ Disclaimer

Drishti is an academic project designed for crime data analysis, personal safety awareness, and decision support.

It does not guarantee personal safety, predict individual criminal incidents, or replace professional emergency response services.

In case of an immediate emergency, contact India's emergency helpline: **112**.

---

<div align="center">

### Drishti — Empowering Awareness Through Data

**Data Analytics | Technology | Personal Safety**

⭐ Star this repository if you find the project useful.

</div>
