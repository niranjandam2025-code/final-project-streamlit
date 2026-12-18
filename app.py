import streamlit as st
import joblib
import numpy as np

# Load the pre-trained model
model = joblib.load('student_model.pkl')

st.title("Student Marks Predictor")
st.write("Enter the number of hours studied to predict your expected marks.")

# Input field for study hours
hours = st.number_input("Study Hours", min_value=0.0, max_value=24.0, value=5.0, step=0.5)

# Prediction logic
if st.button("Predict"):
    prediction = model.predict(np.array([[hours]]))
    predicted_mark = min(100.0, float(prediction[0]))  # Caps marks at 100
    st.success(f"Predicted Marks: {predicted_mark:.2f}%")
