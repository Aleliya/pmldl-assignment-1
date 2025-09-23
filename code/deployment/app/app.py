import streamlit as st
import requests

st.title("🎓 Student Performance Predictor")

st.write("Enter the student's information:")

age = st.number_input("Age", min_value=15, max_value=25, value=18)
Medu = st.number_input("Mother's education (0-4)", 0, 4, 2)
Fedu = st.number_input("Father's education (0-4)", 0, 4, 2)
studytime = st.number_input("Study time (1-4)", 1, 4, 2)
failures = st.number_input("Number of failures", 0, 4, 0)
absences = st.number_input("Number of skipped classes", 0, 100, 5)

if st.button("Make a prediction whether a student will pass or fail the exam"):
    payload = {
        "age": age,
        "Medu": Medu,
        "Fedu": Fedu,
        "studytime": studytime,
        "failures": failures,
        "absences": absences
    }
    response = requests.post("http://api:8000/predict", json=payload)
    st.success(response.json()["prediction"])
