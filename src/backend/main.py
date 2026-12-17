
from fastapi import FastAPI
from pathlib import Path
import pandas as pd

app = FastAPI(
    title="CogniStream API",
    description="Developer Flow-State and Cognitive Load Analytics",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parents[2]

REPORT_FILE = (
    BASE_DIR / "data" / "processed"
    / "combined_analytics_report.csv"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to CogniStream API",
        "status": "Running successfully"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/analytics")
def get_analytics():
    if not REPORT_FILE.exists():
        return {"error": "Analytics report not found"}

    df = pd.read_csv(REPORT_FILE)

    return df.to_dict(orient="records")


@app.get("/analytics/{developer_id}")
def get_developer_analytics(developer_id: str):
    if not REPORT_FILE.exists():
        return {"error": "Analytics report not found"}

    df = pd.read_csv(REPORT_FILE)

    result = df[
        df["developer_id"].str.upper()
        == developer_id.upper()
    ]

    if result.empty:
        return {"error": "Developer not found"}

    return result.to_dict(orient="records")
