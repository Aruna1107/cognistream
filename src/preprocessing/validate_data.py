
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

FILE_PATH = BASE_DIR / "data" / "processed" / "cleaned_activity.csv"

def validate_data():
    print("Starting CogniStream data validation...")

    df = pd.read_csv(FILE_PATH)

    print("\nTotal records:", len(df))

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

    # Check required columns
    missing = [
        col for col in required_columns if col not in df.columns
    ]

    if missing:
        print("Missing columns:", missing)
        return

    # Check negative values
    numeric_columns = [
        "active_minutes",
        "idle_minutes",
        "task_switches",
        "commits",
        "breaks"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    if (df[numeric_columns] < 0).any().any():
        print("Error: Negative values found!")
        return

    # Check focus score
    if not df["self_reported_focus"].between(1, 5).all():
        print("Error: Invalid focus scores!")
        return

    print("\nAll required columns are present.")
    print("No negative activity values found.")
    print("Focus scores are valid.")
    print("\nData validation completed successfully!")

if __name__ == "__main__":
    validate_data()
