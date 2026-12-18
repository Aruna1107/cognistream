\# CogniStream: Developer Flow-State \& Cognitive Load Analytics



\## 1. Project Overview



CogniStream is a Python-based project designed to analyze developer productivity, flow-state, and cognitive load.



It processes developer activity data and generates analytical reports to understand developer performance and work patterns.



\## 2. Project Objectives



\- Analyze developer activity.

\- Calculate developer flow-state scores.

\- Measure cognitive load indicators.

\- Generate developer performance reports.

\- Display analytics through an interactive dashboard.

\- Provide analytics through REST APIs.



\## 3. Technologies Used



\- Python

\- Pandas

\- NumPy

\- Matplotlib

\- Seaborn

\- Scikit-learn

\- SQLite

\- FastAPI

\- Uvicorn

\- Streamlit

\- Pytest

\- Git and GitHub



\## 4. Project Architecture



```text

CogniStream/

│

├── data/

│   ├── raw/

│   ├── processed/

│   └── cognistream.db

│

├── src/

│   ├── data\_collection/

│   ├── preprocessing/

│   ├── analytics/

│   ├── backend/

│   ├── database/

│   └── dashboard/

│

├── tests/

│   ├── test\_analytics.py

│   ├── test\_api.py

│   ├── test\_database.py

│   ├── test\_preprocessing.py

│   └── test\_validation.py

│

├── docs/

│   └── screenshots/

│

├── requirements.txt

├── README.md

└── .gitignore

```



\## 5. Installation



Clone the repository:



```bash

git clone https://github.com/Aruna1107/cognistream.git

```



Open the project:



```bash

cd cognistream

```



Create a virtual environment:



```bash

python -m venv .venv

```



Activate it on Windows:



```cmd

.venv\\Scripts\\activate.bat

```



Install the required packages:



```bash

python -m pip install -r requirements.txt

```



\## 6. Running the Project



\### Database Setup



```bash

python -m src.database.db\_manager

```



\### Start FastAPI Backend



```bash

python -m uvicorn src.backend.main:app --reload

```



API URL:



http://127.0.0.1:8000



API documentation:



http://127.0.0.1:8000/docs



\### Start Streamlit Dashboard



Open another Command Prompt window:



```bash

python -m streamlit run src/dashboard/dashboard.py

```



Dashboard URL:



http://localhost:8501



\## 7. API Endpoints



| Method | Endpoint | Description |

|---|---|---|

| GET | / | Welcome message |

| GET | /health | API health check |

| GET | /database/health | Database health |

| GET | /developers/count | Developer count |

| GET | /analytics | All analytics |

| GET | /analytics/{developer\_id} | Individual developer analytics |



\## 8. Sample Analytics Results



| Developer ID | Average Flow Score | Average Cognitive Load |

|---|---:|---:|

| D001 | 74.79 | 32.00 |

| D002 | 71.46 | 33.38 |

| D003 | 80.83 | 25.00 |



\*Results are based on the current sample dataset.\*



\## 9. Testing



Run all automated tests:



```bash

python -m pytest -v

```



\### Testing Results



\*\*19 automated tests passed successfully.\*\*



Test coverage includes:



\- Data preprocessing

\- Data validation

\- Flow-state analytics

\- Cognitive load analytics

\- Performance analytics

\- Database operations

\- FastAPI endpoints



\## 10. Project Screenshots



Screenshots of the actual application will be added here.



\- Streamlit Dashboard: `docs/screenshots/dashboard.png`

\- FastAPI Documentation: `docs/screenshots/api\_docs.png`



\## 11. Future Enhancements



\- Real-time developer activity monitoring.

\- Advanced analytics and visualizations.

\- Machine learning-based cognitive load prediction.

\- Cloud deployment.

\- User authentication.



\## 12. GitHub Repository



Repository: https://github.com/Aruna1107/cognistream



Development branch

