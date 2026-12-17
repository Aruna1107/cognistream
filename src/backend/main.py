
from fastapi import FastAPI
from pathlib import Path
import sqlite3

app = FastAPI(
    title="CogniStream API",
    description="Developer Flow-State and Cognitive Load Analytics",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parents[2]

DB_FILE = BASE_DIR / "data" / "cognistream.db"


def get_database_connection():
    return sqlite3.connect(DB_FILE)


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
    if not DB_FILE.exists():
        return {"error": "Database not found"}

    connection = get_database_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM developer_analytics"
    )

    records = cursor.fetchall()

    connection.close()

    return {
        "total_records": len(records),
        "analytics": records
    }


@app.get("/analytics/{developer_id}")
def get_developer_analytics(developer_id: str):
    if not DB_FILE.exists():
        return {"error": "Database not found"}

    connection = get_database_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM developer_analytics
        WHERE UPPER(developer_id) = UPPER(?)
    """, (developer_id,))

    records = cursor.fetchall()

    connection.close()

    if not records:
        return {"error": "Developer not found"}

    return {"analytics": records}
