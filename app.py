import pandas as pd
import plotly.express as px
import streamlit as st

st.title("✈️ Pilot Training Trends Dashboard")
st.subheader("Average Grade by Event Category × Syllabus (Interactive)")

# Load data
df = pd.read_csv("dataset.csv")

# Encode grades
grade_map = {"U": 1, "F": 2, "G": 3, "E": 4, "NG": None}
df["grade_num"] = df["synth_grade"].map(grade_map)

# Pivot table
heatmap_data = (
    df.groupby(["event_category", "syllabus_name"])["grade_num"]
      .mean()
      .reset_index()
      .pivot(index="event_category", columns="syllabus_name", values="grade_num")
)

# Create interactive heatmap
fig = px.imshow(
    heatmap_data,
    labels=dict(x="Syllabus Code", y="Event Category", color="Average Grade"),
    x=heatmap_data.columns,
    y=heatmap_data.index,
    color_continuous_scale="RdYlGn",
    text_auto=True
)

st.plotly_chart(fig, use_container_width=True)