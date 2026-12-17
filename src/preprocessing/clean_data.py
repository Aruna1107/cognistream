
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = BASE_DIR / "data" / "raw" / "developer_activity.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "cleaned_activity.csv"


def clean_data():
    print("Starting CogniStream data cleaning...")

    df = pd.read_csv(INPUT_FILE)

    print("\nOriginal records:", len(df))

    # Remove duplicate records
    df = df.drop_duplicates()

    # Check missing values
    print("\nMissing values:")
    print(df.isnull().sum())

    # Convert timestamp
    df["timestamp"] = pd.to_datetime(
        df["timestamp"], errors="coerce"
    )

    # Remove rows with invalid required values
    required = [
        "timestamp",
        "developer_id",
        "active_minutes",
        "idle_minutes",
        "task_switches",
        "commits",
        "breaks",
        "self_reported_focus"
    ]

    df = df.dropna(subset=required)

    # Save cleaned dataset
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)

    print("\nCleaned records:", len(df))
    print("Cleaned dataset saved successfully!")
    print(OUTPUT_FILE)


if __name__ == "__main__":
    clean_data()
