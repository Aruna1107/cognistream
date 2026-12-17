
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
INPUT_FILE = BASE_DIR / "data" / "processed" / "cleaned_activity.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "performance_summary.csv"


def analyze_performance():
    print("Starting CogniStream Developer Performance Analysis...")

    if not INPUT_FILE.exists():
        print("Error: Cleaned dataset not found!")
        return

    df = pd.read_csv(INPUT_FILE)

    # Convert required columns to numeric values
    numeric_columns = [
        "active_minutes",
        "idle_minutes",
        "task_switches",
        "commits",
        "self_reported_focus"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=numeric_columns)

    # Calculate activity ratio
    total_time = df["active_minutes"] + df["idle_minutes"]
    df["activity_ratio"] = (
        df["active_minutes"] / total_time.replace(0, pd.NA)
    ) * 100

    # Summarize each developer
    summary = df.groupby("developer_id").agg(
        total_active_minutes=("active_minutes", "sum"),
        total_idle_minutes=("idle_minutes", "sum"),
        total_commits=("commits", "sum"),
        average_task_switches=("task_switches", "mean"),
        average_focus=("self_reported_focus", "mean"),
        average_activity_ratio=("activity_ratio", "mean")
    ).reset_index()

    # Save performance summary
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    summary.to_csv(OUTPUT_FILE, index=False)

    print("\nDeveloper Performance Summary:")
    print(summary.round(2).to_string(index=False))

    print("\nPerformance summary saved to:")
    print(OUTPUT_FILE)

    print("\nDeveloper performance analysis completed successfully!")


if __name__ == "__main__":
    analyze_performance()
