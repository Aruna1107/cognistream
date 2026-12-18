
import sqlite3
import pytest

from fastapi.testclient import TestClient
from src.backend import main


@pytest.fixture
def api_client(tmp_path, monkeypatch):
    db_file = tmp_path / "test_api.db"

    connection = sqlite3.connect(db_file)
    connection.execute("""
        CREATE TABLE developer_analytics (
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

    connection.execute("""
        INSERT INTO developer_analytics
        (developer_id, total_active_minutes, total_idle_minutes,
         total_commits, average_focus, average_flow_score,
         average_cognitive_load)
        VALUES ('D001', 170, 60, 4, 3.75, 74.79, 32.0)
    """)

    connection.commit()
    connection.close()

    monkeypatch.setattr(main, "DB_FILE", db_file)
    return TestClient(main.app)


def test_home_api(api_client):
    response = api_client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "Running successfully"


def test_health_api(api_client):
    response = api_client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_database_health_api(api_client):
    response = api_client.get("/database/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_developer_count_api(api_client):
    response = api_client.get("/developers/count")
    assert response.status_code == 200
    assert response.json()["total_developers"] == 1


def test_all_analytics_api(api_client):
    response = api_client.get("/analytics")
    assert response.status_code == 200
    assert response.json()["total_records"] == 1


def test_single_developer_api(api_client):
    response = api_client.get("/analytics/D001")
    assert response.status_code == 200
    assert response.json()["analytics"][0]["developer_id"] == "D001"


def test_unknown_developer_api(api_client):
    response = api_client.get("/analytics/D999")
    assert response.status_code == 200
    assert response.json() == {"error": "Developer not found"}
