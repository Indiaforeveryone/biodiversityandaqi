import streamlit as st
import numpy as np
import joblib

# Load model
rf = joblib.load("air_model.pkl")

st.title("🌍 AI Air Quality & Biodiversity Risk Predictor")

st.write("Enter air parameters to predict NO₂ pollution & wildlife risk ↓")

T = st.number_input("Temperature (°C)", value=15.0)
RH = st.number_input("Relative Humidity (%)", value=50.0)
AH = st.number_input("Absolute Humidity", value=0.75)
CO = st.number_input("CO(GT)", value=2.2)
NMHC = st.number_input("NMHC(GT)", value=80.0)
C6H6 = st.number_input("C6H6(GT)", value=9.0)
S1 = st.number_input("PT08.S1(CO)", value=1400.0)
S2 = st.number_input("PT08.S2(NMHC)", value=950.0)
S3 = st.number_input("PT08.S3(NOx)", value=1100.0)
S4 = st.number_input("PT08.S4(NO2)", value=1500.0)
S5 = st.number_input("PT08.S5(O3)", value=1050.0)

if st.button("Predict"):
    features = np.array([[T, RH, AH, CO, NMHC, C6H6, S1, S2, S3, S4, S5]])
    no2_pred = rf.predict(features)[0]

    st.subheader(f"NO₂ Prediction: {round(no2_pred, 2)}")

    if no2_pred < 50:
        st.success("🟢 Low Biodiversity Risk — Environment Stable")
    elif no2_pred < 100:
        st.warning("🟡 Moderate Risk — Some species are threatened")
    else:
        st.error("🔴 High Risk — Wildlife is in danger!")
