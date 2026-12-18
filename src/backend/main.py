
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
    connection = sqlite3.connect(DB_FILE)
    connection.row_factory = sqlite3.Row
    return connection


@app.get("/")
def home():
    return {
        "message": "Welcome to CogniStream API",
        "status": "Running successfully"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/database/health")
def database_health():
    if not DB_FILE.exists():
        return {"status": "error", "message": "Database not found"}

    try:
        connection = get_database_connection()
        try:
            connection.execute("SELECT 1")
            return {"status": "healthy", "message": "Database connected"}
        finally:
            connection.close()

    except sqlite3.Error as error:
        return {"status": "error", "message": str(error)}


@app.get("/developers/count")
def get_developer_count():
    if not DB_FILE.exists():
        return {"error": "Database not found"}

    connection = get_database_connection()

    try:
        cursor = connection.cursor()
        cursor.execute(
            "SELECT COUNT(DISTINCT developer_id) FROM developer_analytics"
        )
        count = cursor.fetchone()[0]

        return {"total_developers": count}

    finally:
        connection.close()


@app.get("/analytics")
def get_analytics():
    if not DB_FILE.exists():
        return {"error": "Database not found"}

    connection = get_database_connection()

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM developer_analytics")
        records = cursor.fetchall()

        return {
            "total_records": len(records),
            "analytics": [dict(record) for record in records]
        }

    finally:
        connection.close()


@app.get("/analytics/{developer_id}")
def get_developer_analytics(developer_id: str):
    if not DB_FILE.exists():
        return {"error": "Database not found"}

    connection = get_database_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM developer_analytics
            WHERE UPPER(developer_id) = UPPER(?)
        """, (developer_id,))

        records = cursor.fetchall()

        if not records:
            return {"error": "Developer not found"}

        return {"analytics": [dict(record) for record in records]}

    finally:
        connection.close()


