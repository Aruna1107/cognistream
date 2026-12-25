# CogniStream: Developer Flow-State & Cognitive Load Analytics

## 1. Project Overview

CogniStream is a Python-based developer analytics project designed to analyze developer productivity, flow-state performance, and cognitive load indicators.

The project processes developer activity data and generates analytical reports to understand developer performance and work patterns.

It provides an interactive Streamlit dashboard and REST APIs using FastAPI.

## 2. Project Objectives

- Analyze developer activity data.
- Calculate developer flow-state scores.
- Measure cognitive load indicators.
- Generate developer performance reports.
- Compare multiple developers interactively.
- Rank developers based on flow-state performance.
- Display cognitive load status indicators.
- Provide analytics through an interactive dashboard.
- Provide analytics through REST APIs.

## 3. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- SQLite
- FastAPI
- Uvicorn
- Streamlit
- Pytest
- Git and GitHub

## 4. Project Architecture

```text
CogniStream/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── cognistream.db
│
├── src/
│   ├── data_collection/
│   ├── preprocessing/
│   ├── analytics/
│   ├── backend/
│   ├── database/
│   └── dashboard/
│
├── tests/
│   ├── test_analytics.py
│   ├── test_api.py
│   ├── test_database.py
│   ├── test_preprocessing.py
│   └── test_validation.py
│
├── docs/
│   └── screenshots/
│       ├── dashboard.png
│       ├── dashboard_updated.png
│       ├── dashboard_day23_final.png
│       └── api.png
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 5. Installation

Clone the repository:

```bash
git clone https://github.com/Aruna1107/cognistream.git
```

Open the project directory:

```bash
cd cognistream
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```cmd
.venv\Scripts\activate.bat
```

Install required packages:

```bash
python -m pip install -r requirements.txt
```

## 6. Running the Project

### Database Setup

```bash
python -m src.database.db_manager
```

### Start FastAPI Backend

```bash
python -m uvicorn src.backend.main:app --reload
```

API URL:

http://127.0.0.1:8000

Interactive API documentation:

http://127.0.0.1:8000/docs

### Start Streamlit Dashboard

Open another Command Prompt window, activate the virtual environment, and run:

```bash
python -m streamlit run src/dashboard/dashboard.py
```

Dashboard URL:

http://localhost:8501

## 7. Advanced Dashboard Features

The Day 23 dashboard includes:

1. **Interactive Developer Comparison**
   - Select multiple developers.
   - Compare flow-state scores.
   - Compare cognitive load values.
   - View detailed comparison tables.

2. **Flow-State Performance Ranking**
   - Rank developers from highest to lowest flow score.
   - Display developer rankings.
   - Visualize flow-state performance using charts.

3. **Cognitive Load Status Indicators**
   - Low: Below 30.
   - Moderate: 30 to 40.
   - High: Above 40.
   - Display developer-level cognitive load classifications.

   Note: These are project-defined analytical display thresholds, not medical or scientifically validated diagnostic categories.

4. **Analytics Summary**
   - Total developers.
   - Average flow score.
   - Average cognitive load.
   - Total commits.

5. **Statistical Analytics**
   - Mean.
   - Standard deviation.
   - Minimum and maximum values.
   - Quartile summaries.

6. **CSV Report Download**
   - Download the complete developer analytics report.

## 8. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | API health check |
| GET | `/database/health` | Database health |
| GET | `/developers/count` | Developer count |
| GET | `/analytics` | All analytics |
| GET | `/analytics/{developer_id}` | Individual developer analytics |

## 9. Sample Analytics Results

| Developer ID | Average Flow Score | Average Cognitive Load |
|---|---:|---:|
| D001 | 74.79 | 32.00 |
| D002 | 71.46 | 33.38 |
| D003 | 80.83 | 25.00 |

### Flow-State Performance Ranking

| Rank | Developer ID | Flow Score |
|---:|---|---:|
| 1 | D003 | 80.83 |
| 2 | D001 | 74.79 |
| 3 | D002 | 71.46 |

### Cognitive Load Classification

| Developer ID | Cognitive Load | Status |
|---|---:|---|
| D001 | 32.00 | Moderate |
| D002 | 33.38 | Moderate |
| D003 | 25.00 | Low |

Results are based on the current sample dataset.

## 10. Testing

Run all automated tests:

```bash
python -m pytest -v
```

### Testing Coverage

- Data preprocessing.
- Data validation.
- Flow-state analytics.
- Cognitive load analytics.
- Performance analytics.
- Database operations.
- FastAPI endpoints.

The previous project test run completed with 19 passing tests. Run the test command above to verify the current project state.

## 11. Project Screenshots

The following screenshots demonstrate the application:

### Streamlit Dashboard

`docs/screenshots/dashboard.png`

### Updated Dashboard

`docs/screenshots/dashboard_updated.png`

### Day 23 Advanced Analytics Dashboard

`docs/screenshots/dashboard_day23_final.png`

### FastAPI Documentation

`docs/screenshots/api.png`

## 12. Future Enhancements

- Real-time developer activity monitoring.
- Historical developer performance analysis.
- Advanced analytics visualizations.
- Additional dashboard filters.
- More comprehensive developer productivity reports.
- Cloud deployment and hosting.

## 13. GitHub Repository

Repository:

https://github.com/Aruna1107/cognistream

Development branch:

`cognistream-dev`

---

**Project:** CogniStream – Developer Flow-State & Cognitive Load Analytics

**Dashboard:** Streamlit

**Backend:** FastAPI

**Database:** SQLite

**Language:** Python
## Day 24 – Final Project Verification

### Automated Testing
- Total automated tests: 19
- Passed: 19
- Failed: 0
- Execution time: 3.14 seconds

### Backend Verification
All six FastAPI endpoints were tested successfully:
- `/`
- `/health`
- `/database/health`
- `/developers/count`
- `/analytics`
- `/analytics/D001`

### Dashboard Verification
- Interactive developer filters tested successfully.
- D001, D002 and D003 filters verified.
- All Developers filter verified.
- Flow-state ranking and cognitive load indicators verified.
- Statistical analytics summary verified.

### Final Status
CogniStream successfully passed its automated tests, API endpoint checks and interactive dashboard verification.