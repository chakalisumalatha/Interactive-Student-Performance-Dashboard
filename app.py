"""
Task 3: Interactive Student Performance Dashboard
Run:
    pip install -r requirements.txt
    streamlit run app.py
"""
from pathlib import Path
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

DATA_FILE = Path(__file__).with_name("student_data.csv")
SUBJECTS = ["Python", "Java", "Mathematics"]

st.set_page_config(page_title="Student Performance Dashboard", page_icon="📊", layout="wide")
st.title("📊 Student Performance Dashboard")
st.write("Explore sample student marks, attendance, and subject-wise performance.")

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_FILE)
    for col in SUBJECTS + ["Attendance"]:
        data[col] = pd.to_numeric(data[col], errors="coerce")
    data = data.dropna(subset=["Student"] + SUBJECTS + ["Attendance"]).drop_duplicates()
    data["Average"] = data[SUBJECTS].mean(axis=1).round(2)
    return data

try:
    df = load_data()
except FileNotFoundError:
    st.error("student_data.csv was not found. Place it in the same folder as app.py.")
    st.stop()

with st.sidebar:
    st.header("Filters")
    names = sorted(df["Student"].unique().tolist())
    selected_names = st.multiselect("Choose students", names, default=names)
    min_attendance = st.slider("Minimum attendance (%)", 0, 100, 0)
    st.caption("The supplied dataset is illustrative sample data.")

filtered = df[
    df["Student"].isin(selected_names) &
    (df["Attendance"] >= min_attendance)
].copy()

if filtered.empty:
    st.warning("No students match the selected filters.")
    st.stop()

col1, col2, col3 = st.columns(3)
col1.metric("Students shown", len(filtered))
col2.metric("Class average", f"{filtered['Average'].mean():.2f}")
col3.metric("Average attendance", f"{filtered['Attendance'].mean():.1f}%")

st.subheader("Student records")
st.dataframe(filtered, use_container_width=True, hide_index=True)

left, right = st.columns(2)
with left:
    st.subheader("Average marks by student")
    chart_data = filtered.set_index("Student")["Average"]
    st.bar_chart(chart_data)
with right:
    st.subheader("Subject-wise average")
    subject_avg = filtered[SUBJECTS].mean().round(2)
    st.bar_chart(subject_avg)

st.subheader("Attendance compared with average marks")
fig, ax = plt.subplots()
ax.scatter(filtered["Attendance"], filtered["Average"])
ax.set_xlabel("Attendance (%)")
ax.set_ylabel("Average marks")
ax.set_title("Attendance vs Average Marks")
ax.grid(True, alpha=0.3)
st.pyplot(fig)
plt.close(fig)

st.subheader("Individual student report")
student_name = st.selectbox("Select a student", sorted(filtered["Student"].unique()))
student = filtered.loc[filtered["Student"] == student_name].iloc[0]
report = (
    f"Student: {student['Student']}\n"
    f"Python: {student['Python']}\n"
    f"Java: {student['Java']}\n"
    f"Mathematics: {student['Mathematics']}\n"
    f"Average: {student['Average']}\n"
    f"Attendance: {student['Attendance']}%\n"
)
st.text(report)
st.download_button(
    "Download individual report",
    data=report,
    file_name=f"{student_name.lower()}_report.txt",
    mime="text/plain",
)
