import streamlit as st
import numpy as np
import pickle

# Load model
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

# Page config
st.set_page_config(page_title="Student Performance Prediction", layout="centered")

st.title("🎓 Student Performance Prediction")
st.write("Predict whether a student will **Pass or Fail**")

# Inputs
study_hours = st.number_input("📚 Study Hours per Day", 0.0, 15.0, step=0.5)
attendance = st.number_input("🏫 Attendance (%)", 0.0, 100.0, step=1.0)
previous_score = st.number_input("📝 Previous Exam Score", 0.0, 100.0, step=1.0)
sleep_hours = st.number_input("😴 Sleep Hours", 0.0, 12.0, step=0.5)

if st.button("Predict Result"):
    input_data = np.array([[study_hours, attendance, previous_score, sleep_hours]])
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("✅ Prediction: **PASS**")
    else:
        st.error("❌ Prediction: **FAIL**")
