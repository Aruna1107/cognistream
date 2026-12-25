
import streamlit as st
import pandas as pd
import os

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="CogniStream | Advanced Analytics",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM DASHBOARD DESIGN
# --------------------------------------------------

st.markdown("""
<style>
.main-title {
    font-size: 38px;
    font-weight: 700;
    color: #2563EB;
}
.subtitle {
    font-size: 17px;
    color: #64748B;
}
div[data-testid="stMetric"] {
    background-color: rgba(128, 128, 128, 0.08);
    padding: 16px;
    border-radius: 12px;
    border: 1px solid rgba(128, 128, 128, 0.2);
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">📊 CogniStream</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Advanced Developer Flow-State & Cognitive Load Analytics'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# --------------------------------------------------
# LOAD ANALYTICS DATA
# --------------------------------------------------

file_path = os.path.join(
    "data",
    "processed",
    "combined_analytics_report.csv"
)

required_columns = [
    "developer_id",
    "total_active_minutes",
    "total_idle_minutes",
    "total_commits",
    "average_focus",
    "average_flow_score",
    "average_cognitive_load"
]

if not os.path.exists(file_path):
    st.error(
        "Analytics CSV file not found. "
        "Please check the data/processed folder."
    )
    st.stop()

try:
    df = pd.read_csv(file_path)
except Exception as error:
    st.error(f"Unable to read analytics CSV: {error}")
    st.stop()

if df.empty:
    st.warning("The analytics CSV file is empty.")
    st.stop()

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    st.error(f"Missing required columns: {missing_columns}")
    st.stop()

# Convert numeric columns safely
numeric_columns = [
    "total_active_minutes",
    "total_idle_minutes",
    "total_commits",
    "average_focus",
    "average_flow_score",
    "average_cognitive_load"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

df = df.dropna(subset=numeric_columns)

if df.empty:
    st.error("No valid numeric analytics records were found.")
    st.stop()

# --------------------------------------------------
# COGNITIVE LOAD STATUS
# --------------------------------------------------

def get_cognitive_status(value):
    if value < 30:
        return "Low"
    elif value <= 40:
        return "Moderate"
    else:
        return "High"

df["cognitive_status"] = (
    df["average_cognitive_load"].apply(get_cognitive_status)
)

st.success("Analytics data loaded successfully!")

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("Dashboard Controls")

developers = sorted(df["developer_id"].unique().tolist())

selected_developer = st.sidebar.selectbox(
    "Select developer for overview",
    ["All Developers"] + developers
)

if selected_developer == "All Developers":
    filtered_df = df.copy()
else:
    filtered_df = df[
        df["developer_id"] == selected_developer
    ].copy()

st.sidebar.divider()

st.sidebar.caption(
    "Cognitive load display thresholds: "
    "Low < 30, Moderate 30–40, High > 40."
)

# --------------------------------------------------
# KPI SUMMARY
# --------------------------------------------------

st.header("📌 Analytics Summary")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Developers",
        filtered_df["developer_id"].nunique()
    )

with col2:
    st.metric(
        "Average Flow Score",
        f"{filtered_df['average_flow_score'].mean():.2f}"
    )

with col3:
    st.metric(
        "Average Cognitive Load",
        f"{filtered_df['average_cognitive_load'].mean():.2f}"
    )

with col4:
    st.metric(
        "Total Commits",
        int(filtered_df["total_commits"].sum())
    )

st.divider()

# --------------------------------------------------
# INTERACTIVE DEVELOPER COMPARISON
# --------------------------------------------------

st.header("🔍 Interactive Developer Comparison")

comparison_developers = st.multiselect(
    "Choose developers to compare",
    options=developers,
    default=developers
)

if comparison_developers:
    comparison_df = df[
        df["developer_id"].isin(comparison_developers)
    ].copy()

    st.subheader("Flow Score Comparison")

    flow_comparison = comparison_df.set_index(
        "developer_id"
    )[["average_flow_score"]]

    st.bar_chart(flow_comparison)

    st.subheader("Cognitive Load Comparison")

    load_comparison = comparison_df.set_index(
        "developer_id"
    )[["average_cognitive_load"]]

    st.bar_chart(load_comparison)

    st.subheader("Detailed Comparison")

    st.dataframe(
        comparison_df[
            [
                "developer_id",
                "average_focus",
                "average_flow_score",
                "average_cognitive_load",
                "cognitive_status"
            ]
        ],
        width="stretch",
        hide_index=True
    )
else:
    st.info("Select at least one developer to compare.")

st.divider()

# --------------------------------------------------
# FLOW-STATE PERFORMANCE RANKING
# --------------------------------------------------

st.header("🏆 Flow-State Performance Ranking")

ranking_df = df.sort_values(
    by="average_flow_score",
    ascending=False
).reset_index(drop=True)

ranking_df.insert(
    0,
    "Rank",
    range(1, len(ranking_df) + 1)
)

ranking_df["average_flow_score"] = (
    ranking_df["average_flow_score"].round(2)
)

st.dataframe(
    ranking_df[
        ["Rank", "developer_id", "average_flow_score"]
    ].rename(
        columns={
            "developer_id": "Developer",
            "average_flow_score": "Flow Score"
        }
    ),
    width="stretch",
    hide_index=True
)

st.bar_chart(
    ranking_df.set_index("developer_id")[
        ["average_flow_score"]
    ]
)

# --------------------------------------------------
# COGNITIVE LOAD STATUS INDICATORS
# --------------------------------------------------

st.divider()

st.header("🧠 Cognitive Load Status")

status_columns = st.columns(3)

status_information = [
    ("Low", "🟢", "Below 30"),
    ("Moderate", "🟡", "30 to 40"),
    ("High", "🔴", "Above 40")
]

for column, (status, symbol, description) in zip(
    status_columns,
    status_information
):
    count = (
        df["cognitive_status"] == status
    ).sum()

    with column:
        st.metric(
            f"{symbol} {status} Load",
            int(count)
        )
        st.caption(description)

st.subheader("Developer Cognitive Load Details")

status_df = df[
    [
        "developer_id",
        "average_cognitive_load",
        "cognitive_status"
    ]
].copy()

status_df = status_df.rename(
    columns={
        "developer_id": "Developer",
        "average_cognitive_load": "Cognitive Load",
        "cognitive_status": "Status"
    }
)

st.dataframe(
    status_df,
    width="stretch",
    hide_index=True
)

# --------------------------------------------------
# DEVELOPER ANALYTICS REPORT
# --------------------------------------------------

st.divider()

st.header("📋 Developer Analytics Report")

st.dataframe(
    filtered_df,
    width="stretch",
    hide_index=True
)

# --------------------------------------------------
# STATISTICAL SUMMARY
# --------------------------------------------------

st.header("📈 Statistical Analytics Summary")

st.dataframe(
    filtered_df[numeric_columns].describe().round(2),
    width="stretch"
)

# --------------------------------------------------
# DOWNLOAD REPORT
# --------------------------------------------------

st.divider()

st.header("📥 Download Analytics Report")

csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Complete Analytics CSV",
    data=csv_data,
    file_name="cognistream_day23_analytics.csv",
    mime="text/csv"
)

st.caption(
    "CogniStream | Day 23 Advanced Developer Analytics Dashboard"
)
