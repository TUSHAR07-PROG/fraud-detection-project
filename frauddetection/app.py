import streamlit as st
import joblib
import numpy as np

# Load trained model
model = joblib.load("fraud_model.pkl")

# Title
st.title("💳 Credit Card Fraud Detection System")

st.write("Enter transaction details (30 values separated by commas)")

# Input box
input_data = st.text_area("Input Features (30 values)")

# Predict button
if st.button("Predict"):

    try:
        # Convert input string to list of floats
        data_list = list(map(float, input_data.split(",")))

        # Check if exactly 30 values
        if len(data_list) != 30:
            st.warning("⚠️ Please enter exactly 30 values")
        else:
            # Convert to numpy array
            data_array = np.array([data_list])

            # Prediction
            prediction = model.predict(data_array)

            # Show result
            if prediction[0] == 1:
                st.error("🚨 Fraud Transaction Detected!")
            else:
                st.success("✅ Normal Transaction")

    except:
        st.error("❌ Invalid input. Please enter numeric values only.")
