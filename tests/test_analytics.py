
import pandas as pd
import pytest

from src.analytics import flow_analysis
from src.analytics import cognitive_load
from src.analytics import combined_report
from src.analytics import performance_analysis


@pytest.fixture
def sample_data():
    return pd.DataFrame({
        "timestamp": ["2026-12-18 09:00", "2026-12-18 10:00"],
        "developer_id": ["D001", "D002"],
        "active_minutes": [60, 80],
        "idle_minutes": [40, 20],
        "task_switches": [5, 2],
        "commits": [2, 1],
        "breaks": [1, 1],
        "self_reported_focus": [4, 5]
    })


def test_flow_analysis(sample_data, tmp_path, monkeypatch, capsys):
    input_file = tmp_path / "cleaned_activity.csv"
    sample_data.to_csv(input_file, index=False)

    monkeypatch.setattr(flow_analysis, "INPUT_FILE", input_file)

    flow_analysis.analyze_flow()

    output = capsys.readouterr().out

    assert "Flow-State Analysis Results" in output
    assert "70.0" in output
    assert "90.0" in output


def test_cognitive_load_analysis(
    sample_data, tmp_path, monkeypatch, capsys
):
    input_file = tmp_path / "cleaned_activity.csv"
    sample_data.to_csv(input_file, index=False)

    monkeypatch.setattr(cognitive_load, "INPUT_FILE", input_file)

    cognitive_load.analyze_cognitive_load()

    output = capsys.readouterr().out

    assert "Cognitive Load Analysis Results" in output
    assert "39.5" in output


def test_combined_report(
    sample_data, tmp_path, monkeypatch
):
    input_file = tmp_path / "cleaned_activity.csv"
    output_file = tmp_path / "combined_report.csv"

    sample_data.to_csv(input_file, index=False)

    monkeypatch.setattr(combined_report, "INPUT_FILE", input_file)
    monkeypatch.setattr(combined_report, "OUTPUT_FILE", output_file)

    combined_report.generate_report()

    assert output_file.exists()

    report = pd.read_csv(output_file)

    assert len(report) == 2
    assert "developer_id" in report.columns
    assert "average_flow_score" in report.columns
    assert "average_cognitive_load" in report.columns

    assert report.loc[0, "average_flow_score"] == 70.0
    assert report.loc[0, "average_cognitive_load"] == 39.5


def test_performance_analysis(
    sample_data, tmp_path, monkeypatch
):
    input_file = tmp_path / "cleaned_activity.csv"
    output_file = tmp_path / "performance_summary.csv"

    sample_data.to_csv(input_file, index=False)

    monkeypatch.setattr(performance_analysis, "INPUT_FILE", input_file)
    monkeypatch.setattr(performance_analysis, "OUTPUT_FILE", output_file)

    performance_analysis.analyze_performance()

    assert output_file.exists()

    summary = pd.read_csv(output_file)

    assert len(summary) == 2
    assert "developer_id" in summary.columns
    assert "total_commits" in summary.columns
    assert "average_activity_ratio" in summary.columns
