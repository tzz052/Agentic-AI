 
# ============================================
# IMPORT LIBRARIES
# ============================================
import streamlit as st
import pandas as pd

# ============================================
# INPUT SECTION
# ============================================

name = st.text_input("Enter Student Name")

m1 = st.number_input("Enter marks for Subject 1", min_value=0, max_value=100)
m2 = st.number_input("Enter marks for Subject 2", min_value=0, max_value=100)
m3 = st.number_input("Enter marks for Subject 3", min_value=0, max_value=100)

# ============================================
# CALCULATION SECTION
# ============================================

if st.button("Calculate"):
    total = m1 + m2 + m3
    average = total / 3

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 50:
        grade = "C"
    else:
        grade = "Fail"

    # ============================================
    # DISPLAY RESULTS
    # ============================================

    st.subheader("Results")
    st.write(f"Student Name: {name}")
    st.write(f"Total Marks: {total}")
    st.write(f"Average Marks: {average}")
    st.write(f"Grade: {grade}")

    # ============================================
    # DATA FOR VISUALIZATION
    # ============================================

    data = {
        "Subjects": ["Subject 1", "Subject 2", "Subject 3"],
        "Marks": [m1, m2, m3]
    }

    df = pd.DataFrame(data)

    # ============================================
    # BAR CHART
    # ============================================

    st.subheader("Marks Comparison (Bar Chart)")
    st.bar_chart(df.set_index("Subjects"))

    # ============================================
    # LINE CHART
    # ============================================

    st.subheader("Marks Trend (Line Chart)")
    st.line_chart(df.set_index("Subjects"))

    # ============================================
    # TABLE VIEW
    # ============================================

    st.subheader("Marks Table")
    st.dataframe(df)