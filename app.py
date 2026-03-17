import streamlit as st
import pandas as pd
import os
import pickle

# Correct way to load model
model_path = os.path.join(os.path.dirname(__file__), "model.pkl")
model = pickle.load(open(model_path, "rb"))

st.title("Glucose Level Prediction App")

st.write("Enter patient details")

# Inputs
age = st.number_input("Age", min_value=1, max_value=100)
bmi = st.number_input("BMI", min_value=10.0, max_value=50.0)
gender = st.selectbox("Gender", ["Male", "Female"])
cholesterol = st.number_input("Cholesterol Level", min_value=100, max_value=400)

# Convert gender to numeric
gender = 1 if gender == "Male" else 0

# Prediction
if st.button("Predict Glucose Level"):

    input_data = pd.DataFrame([[age, bmi, gender, cholesterol]],
                             columns=['Age','BMI','Gender','Cholesterol'])

    prediction = model.predict(input_data)

    st.success(f"Predicted Glucose Level: {prediction[0]:.2f}")

if prediction[0] < 70:
    st.warning("Low glucose level")
elif prediction[0] > 140:
    st.error("High glucose level")
else:
    st.success("Normal glucose level")