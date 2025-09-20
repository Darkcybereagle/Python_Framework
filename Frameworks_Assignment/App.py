import streamlit as st
import pandas as pd

# Load dataset
df = pd.read_csv("metadata.csv")
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
df["year"] = df["publish_time"].dt.year

st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

# Sidebar filter
year_range = st.slider("Select year range", 2015, 2023, (2019, 2021))
filtered = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

st.write("Number of papers in range:", filtered.shape[0])

# Show sample data
st.dataframe(filtered[["title", "journal", "year"]].head(10))

# Plot publications over time
year_counts = filtered["year"].value_counts().sort_index()
st.bar_chart(year_counts)
