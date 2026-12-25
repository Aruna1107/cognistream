
import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="CogniStream Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("CogniStream")
st.subheader("Developer Flow-State & Cognitive Load Analytics")

file_path = os.path.join(
    "data",
    "processed",
    "combined_analytics_report.csv"
)

if os.path.exists(file_path):
    df = pd.read_csv(file_path)

    if df.empty:
        st.warning("The analytics CSV file is empty.")
    else:
        st.success("Analytics data loaded successfully!")

        st.sidebar.header("Developer Filter")

        developers = ["All Developers"] + df["developer_id"].tolist()

        selected_developer = st.sidebar.selectbox(
            "Select Developer",
            developers
        )

        if selected_developer == "All Developers":
            filtered_df = df
        else:
            filtered_df = df[
                df["developer_id"] == selected_developer
            ]

        st.subheader("Analytics Summary")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Developers",
                filtered_df["developer_id"].nunique()
            )

        with col2:
            st.metric(
                "Average Flow Score",
                round(filtered_df["average_flow_score"].mean(), 2)
            )

        with col3:
            st.metric(
                "Average Cognitive Load",
                round(filtered_df["average_cognitive_load"].mean(), 2)
            )

        st.subheader("Developer Analytics Report")

        st.dataframe(filtered_df, width="stretch")

        st.subheader("Developer Flow Scores")

        flow_chart = filtered_df.set_index("developer_id")[
            ["average_flow_score"]
        ]

        st.bar_chart(flow_chart)

        st.subheader("Developer Cognitive Load")

        load_chart = filtered_df.set_index("developer_id")[
            ["average_cognitive_load"]
        ]

        st.bar_chart(load_chart)

        st.subheader("Statistical Analytics Summary")

        st.write(filtered_df.describe())

else:
    st.error(
        "Analytics CSV file not found. Please check the data folder."
    )
