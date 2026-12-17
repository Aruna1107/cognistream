import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = BASE_DIR / "data" / "processed" / "cleaned_activity.csv"


def analyze_flow():
    print("Starting CogniStream Flow-State Analysis...")

    if not INPUT_FILE.exists():
        print("Error: Cleaned dataset not found!")
        return

    df = pd.read_csv(INPUT_FILE)

    # Calculate focus indicators
    df["activity_ratio"] = (
        df["active_minutes"] /
        (df["active_minutes"] + df["idle_minutes"])
    )

    # Estimate a flow indicator using activity and self-reported focus
    df["flow_score"] = (
        df["activity_ratio"] * 0.5 +
        (df["self_reported_focus"] / 5) * 0.5
    ) * 100

    print("\nFlow-State Analysis Results:")
    print(df[[
        "developer_id",
        "active_minutes",
        "idle_minutes",
        "self_reported_focus",
        "flow_score"
    ]])

    print("\nAverage Flow Indicator:",
          round(df["flow_score"].mean(), 2))

    print("\nFlow-state analysis completed successfully!")


if __name__ == "__main__":
    analyze_flow()