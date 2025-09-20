import streamlit as st
import requests
import os

FASTAPI_URL = os.getenv("FASTAPI_URL", "http://localhost:8000/predict")

st.title("Medical Insurance Cost Prediction")

age = st.number_input("Age", min_value=0, max_value=120, value=20, step=1)
bmi = st.number_input("BMI", min_value=10.0, max_value=50.0, value=20.0, step=0.01)
children = st.number_input("Childrens", min_value=0, max_value=10, value=0, step=1)

gender = st.selectbox("Gender", ["male", "female"])
region = st.selectbox("Region", ["southwest", "southeast", "northwest", "northeast"])
smoker = st.selectbox("Smoker", ["yes", "no"])

if st.button("Predict"):
    input_data = {
        "age": age,
        "bmi": bmi,
        "children": children,
        "gender": gender,
        "smoker": smoker,
        "region": region
    }

    response = requests.post(FASTAPI_URL, json=input_data)
    prediction = response.json()["prediction"]

    st.success(f"The predicted medical insuranse cost: {prediction}$")
