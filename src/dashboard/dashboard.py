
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

    st.success("Analytics data loaded successfully!")

    st.subheader("Developer Analytics Report")
    st.dataframe(df, width="stretch")

    st.subheader("Analytics Summary")
    st.write(df.describe())

else:
    st.error("Analytics CSV file not found. Please check the data folder.")
