import joblib
import pandas as pd
import streamlit as st

model = joblib.load("model.joblib")
columns = joblib.load("columns.joblib")

st.title("Bank Churn Prediction")

credit = st.number_input("Credit Score", 300, 900, 650)
country = st.selectbox("Geography", ["France", "Germany", "Spain"])
gender = st.selectbox("Gender", ["Female", "Male"])
age = st.number_input("Age", 18, 100, 40)
tenure = st.number_input("Tenure", 0, 10, 5)
balance = st.number_input("Balance", 0.0, 300000.0, 75000.0)
products = st.number_input("Number of Products", 1, 4, 1)
card = st.selectbox("Has Credit Card?", ["Yes", "No"])
active = st.selectbox("Is Active Member?", ["Yes", "No"])
salary = st.number_input("Estimated Salary", 0.0, 250000.0, 100000.0)

if st.button("Predict"):
    row = pd.DataFrame([{
        "CreditScore": credit, "Age": age, "Tenure": tenure,
        "Balance": balance, "NumOfProducts": products,
        "HasCrCard": int(card == "Yes"),
        "IsActiveMember": int(active == "Yes"),
        "EstimatedSalary": salary,
        "Geography_Germany": int(country == "Germany"),
        "Geography_Spain": int(country == "Spain"),
        "Gender_Male": int(gender == "Male"),
    }])[columns]
    prob = model.predict_proba(row)[0, 1]
    st.metric("Churn Probability", f"{prob*100:.0f}%")
