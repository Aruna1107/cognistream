
import sqlite3
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]

DB_FILE = BASE_DIR / "data" / "cognistream.db"
REPORT_FILE = (
    BASE_DIR / "data" / "processed"
    / "combined_analytics_report.csv"
)


def create_database():
    print("Starting CogniStream database setup...")

    DB_FILE.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS developer_analytics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            developer_id TEXT NOT NULL,
            total_active_minutes INTEGER,
            total_idle_minutes INTEGER,
            total_commits INTEGER,
            average_focus REAL,
            average_flow_score REAL,
            average_cognitive_load REAL
        )
    """)

    connection.commit()

    if not REPORT_FILE.exists():
        print("Analytics report not found!")
        connection.close()
        return

    df = pd.read_csv(REPORT_FILE)

    cursor.execute("DELETE FROM developer_analytics")

    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO developer_analytics (
                developer_id,
                total_active_minutes,
                total_idle_minutes,
                total_commits,
                average_focus,
                average_flow_score,
                average_cognitive_load
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            row["developer_id"],
            int(row["total_active_minutes"]),
            int(row["total_idle_minutes"]),
            int(row["total_commits"]),
            float(row["average_focus"]),
            float(row["average_flow_score"]),
            float(row["average_cognitive_load"])
        ))

    connection.commit()

    cursor.execute(
        "SELECT * FROM developer_analytics"
    )

    records = cursor.fetchall()

    print("\nDatabase records:")
    for record in records:
        print(record)

    connection.close()

    print("\nDatabase created and records inserted successfully!")


if __name__ == "__main__":
    create_database()
