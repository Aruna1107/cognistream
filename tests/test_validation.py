
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
FILE_PATH = BASE_DIR / "data" / "processed" / "cleaned_activity.csv"


def test_required_columns_present():
    df = pd.read_csv(FILE_PATH)

    required_columns = [
        "timestamp",
        "developer_id",
        "active_minutes",
        "idle_minutes",
        "task_switches",
        "commits",
        "breaks",
        "self_reported_focus"
    ]

    for column in required_columns:
        assert column in df.columns


def test_no_negative_activity_values():
    df = pd.read_csv(FILE_PATH)

    numeric_columns = [
        "active_minutes",
        "idle_minutes",
        "task_switches",
        "commits",
        "breaks"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    assert not (df[numeric_columns] < 0).any().any()


def test_focus_scores_are_valid():
    df = pd.read_csv(FILE_PATH)

    assert df["self_reported_focus"].between(1, 5).all()
