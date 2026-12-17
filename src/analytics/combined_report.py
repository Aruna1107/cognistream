
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = BASE_DIR / "data" / "processed" / "cleaned_activity.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "combined_analytics_report.csv"


def generate_report():
    print("Starting CogniStream Combined Analytics Report...")

    if not INPUT_FILE.exists():
        print("Error: Cleaned dataset not found!")
        return

    df = pd.read_csv(INPUT_FILE)

    # Calculate flow-state indicator
    total_time = df["active_minutes"] + df["idle_minutes"]

    df["activity_ratio"] = (
        df["active_minutes"] / total_time.replace(0, pd.NA)
    )

    df["flow_score"] = (
        df["activity_ratio"] * 0.5
        + (df["self_reported_focus"] / 5) * 0.5
    ) * 100

    # Calculate cognitive-load indicator
    df["switching_score"] = (
        df["task_switches"].clip(0, 10) / 10
    ) * 100

    df["idle_score"] = (
        df["idle_minutes"] / total_time.replace(0, pd.NA)
    ) * 100

    df["focus_load_score"] = (
        (5 - df["self_reported_focus"]) / 4
    ) * 100

    df["cognitive_load_indicator"] = (
        df["switching_score"] * 0.4
        + df["idle_score"] * 0.3
        + df["focus_load_score"] * 0.3
    )

    # Developer-wise summary
    report = df.groupby("developer_id").agg(
        total_active_minutes=("active_minutes", "sum"),
        total_idle_minutes=("idle_minutes", "sum"),
        total_commits=("commits", "sum"),
        average_focus=("self_reported_focus", "mean"),
        average_flow_score=("flow_score", "mean"),
        average_cognitive_load=("cognitive_load_indicator", "mean")
    ).reset_index()

    # Round calculated values
    report = report.round(2)

    # Save report
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    report.to_csv(OUTPUT_FILE, index=False)

    print("\nCombined Analytics Report:")
    print(report.to_string(index=False))

    print("\nReport saved successfully:")
    print(OUTPUT_FILE)

    print("\nDay 10 Combined Analytics completed successfully!")


if __name__ == "__main__":
    generate_report()
