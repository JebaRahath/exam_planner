# exam_planner_unit_checkbox_days_left.py
import streamlit as st
from datetime import date
import pandas as pd

# ----------------------
# Custom CSS for dark modern styling
# ----------------------
st.markdown("""
<style>
body, .stApp {
    background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
    color: white;
}
h1 {
    color: #ffffff;
    text-align: center;
    font-family: 'Arial Black', sans-serif;
    text-shadow: 2px 2px 4px #000000;
}
.unit-card {
    padding: 10px;
    border-radius: 8px;
    margin-bottom: 5px;
    border: 1px solid rgba(255, 255, 255, 0.3);
    background-color: rgba(255, 255, 255, 0.1);
}
</style>
""", unsafe_allow_html=True)

# ----------------------
# App Title
# ----------------------
st.markdown("<h1>🎓 Exam Planner</h1>", unsafe_allow_html=True)

# ----------------------
# Multi-subject input
# ----------------------
num_subjects = st.number_input("Number of Subjects", min_value=1, max_value=5, step=1)

if "subjects_data" not in st.session_state:
    st.session_state.subjects_data = []

# Input section
for i in range(num_subjects):
    st.subheader(f"Subject {i+1}")
    subject_name = st.text_input(f"Subject Name {i+1}", key=f"name{i}")
    exam_date = st.date_input(f"Exam Date {i+1}", key=f"date{i}")
    units_text = st.text_area(f"Syllabus Units for {subject_name} (comma separated)", key=f"units{i}")

    if st.button(f"Save Subject {i+1}"):
        if subject_name and units_text:
            units_list = [u.strip() for u in units_text.split(",")]
            # Save in session_state
            st.session_state.subjects_data.append({
                "name": subject_name,
                "exam_date": exam_date,
                "units": units_list
            })
            st.success(f"Saved {subject_name} successfully!")

# ----------------------
# Display Study Plan, Days Left, and Unit Checkboxes
# ----------------------
if st.session_state.subjects_data:
    today = date.today()
    all_schedule = []

    st.subheader("📅 Days Left for Each Subject")
    for subject in st.session_state.subjects_data:
        days_left = (subject["exam_date"] - today).days
        if days_left < 0:
            st.error(f"⚠️ Exam date for {subject['name']} must be in the future!")
            continue
        st.info(f"**{subject['name']}** exam is in {days_left} day(s)")
        for i, unit in enumerate(subject["units"]):
            day = i % max(1, days_left) + 1
            all_schedule.append({
                "Day": f"Day {day}",
                "Subject": subject["name"],
                "Unit": unit
            })

    # Show table
    st.subheader("📚 Daily Study Schedule")
    df = pd.DataFrame(all_schedule)
    st.dataframe(df)

    # Show persistent checkboxes for units
    st.subheader("✅ Mark Units Completed")
    completed_units = []

    if "unit_status" not in st.session_state or len(st.session_state.unit_status) != len(all_schedule):
        st.session_state.unit_status = [False]*len(all_schedule)

    for idx, item in enumerate(all_schedule):
        st.session_state.unit_status[idx] = st.checkbox(
            f"{item['Day']} - {item['Subject']}: {item['Unit']}",
            value=st.session_state.unit_status[idx],
            key=f"unit_{idx}"
        )
        if st.session_state.unit_status[idx]:
            completed_units.append(f"{item['Subject']} - {item['Unit']}")

    if completed_units:
        st.success(f"🎉 Completed Units: {', '.join(completed_units)}")
    else:
        st.info("No units marked as completed yet.")
