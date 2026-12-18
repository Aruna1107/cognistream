
import pandas as pd
import sqlite3

from src.database import db_manager


def test_database_creation(tmp_path, monkeypatch):
    db_file = tmp_path / "test_cognistream.db"
    report_file = tmp_path / "combined_report.csv"

    sample_report = pd.DataFrame({
        "developer_id": ["D001", "D002"],
        "total_active_minutes": [170, 175],
        "total_idle_minutes": [60, 65],
        "total_commits": [4, 4],
        "average_focus": [3.75, 3.50],
        "average_flow_score": [74.79, 71.46],
        "average_cognitive_load": [32.00, 33.38]
    })

    sample_report.to_csv(report_file, index=False)

    monkeypatch.setattr(db_manager, "DB_FILE", db_file)
    monkeypatch.setattr(db_manager, "REPORT_FILE", report_file)

    db_manager.create_database()

    assert db_file.exists()

    connection = sqlite3.connect(db_file)
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT COUNT(*) FROM developer_analytics")
        assert cursor.fetchone()[0] == 2
    finally:
        connection.close()


def test_database_contains_developer_records(tmp_path, monkeypatch):
    db_file = tmp_path / "test_cognistream.db"
    report_file = tmp_path / "combined_report.csv"

    sample_report = pd.DataFrame({
        "developer_id": ["D001"],
        "total_active_minutes": [170],
        "total_idle_minutes": [60],
        "total_commits": [4],
        "average_focus": [3.75],
        "average_flow_score": [74.79],
        "average_cognitive_load": [32.00]
    })

    sample_report.to_csv(report_file, index=False)

    monkeypatch.setattr(db_manager, "DB_FILE", db_file)
    monkeypatch.setattr(db_manager, "REPORT_FILE", report_file)

    db_manager.create_database()

    connection = sqlite3.connect(db_file)
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT developer_id FROM developer_analytics")
        records = cursor.fetchall()
        assert records == [("D001",)]
    finally:
        connection.close()
