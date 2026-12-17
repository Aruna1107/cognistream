
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_FILE = BASE_DIR / "data" / "raw" / "developer_activity.csv"

def collect_data():
    print("Starting CogniStream data collection...")

    if not DATA_FILE.exists():
        print("Dataset not found:", DATA_FILE)
        return

    df = pd.read_csv(DATA_FILE)

    print("\nDataset loaded successfully!")
    print("Total records:", len(df))

    print("\nDataset columns:")
    print(df.columns.tolist())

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

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        print("Missing columns:", missing_columns)
        return

    print("\nAll required columns are available.")
    print("\nFirst five records:")
    print(df.head())

    print("\nData collection completed successfully!")

if __name__ == "__main__":
    collect_data()
