
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = BASE_DIR / "data" / "processed" / "cleaned_activity.csv"


def analyze_cognitive_load():
    print("Starting CogniStream Cognitive Load Analysis...")

    if not INPUT_FILE.exists():
        print("Error: Cleaned dataset not found!")
        return

    df = pd.read_csv(INPUT_FILE)

    # Calculate task-switching indicator (maximum assumed: 10)
    df["switching_score"] = (
        df["task_switches"].clip(0, 10) / 10
    ) * 100

    # Calculate idle-time indicator
    total_time = df["active_minutes"] + df["idle_minutes"]

    df["idle_score"] = (
        df["idle_minutes"] / total_time.replace(0, pd.NA)
    ) * 100

    # Lower self-reported focus contributes to a higher load indicator
    df["focus_score"] = (
        (5 - df["self_reported_focus"]) / 4
    ) * 100

    # Combine the three indicators
    df["cognitive_load_indicator"] = (
        df["switching_score"] * 0.4
        + df["idle_score"] * 0.3
        + df["focus_score"] * 0.3
    )

    print("\nCognitive Load Analysis Results:")
    print(df[[
        "developer_id",
        "task_switches",
        "idle_minutes",
        "self_reported_focus",
        "cognitive_load_indicator"
    ]])

    print(
        "\nAverage Cognitive Load Indicator:",
        round(df["cognitive_load_indicator"].mean(), 2)
    )

    print("\nCognitive load analysis completed successfully!")


if __name__ == "__main__":
    analyze_cognitive_load()
