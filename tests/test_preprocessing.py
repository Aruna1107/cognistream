
import pandas as pd


def test_cleaned_dataset_exists():
    import os

    file_path = "data/processed/cleaned_activity.csv"

    assert os.path.exists(file_path)


def test_cleaned_dataset_not_empty():
    df = pd.read_csv("data/processed/cleaned_activity.csv")

    assert not df.empty


def test_cleaned_dataset_has_columns():
    df = pd.read_csv("data/processed/cleaned_activity.csv")

    assert "developer_id" in df.columns
