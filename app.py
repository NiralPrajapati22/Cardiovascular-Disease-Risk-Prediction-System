import streamlit as st
import pandas as pd
import joblib

# -------------------------
# Page Config
# -------------------------
st.set_page_config(page_title="Cardio Risk Predictor", page_icon="❤️", layout="centered")

# Load model
model = joblib.load("cardio_model.pkl")

st.title("❤️ Cardiovascular Disease Risk Predictor")
st.write("Enter patient health information to estimate cardiovascular risk")

st.divider()

# -------------------------
# User Inputs
# -------------------------

col1, col2 = st.columns(2)

with col1:
    age = st.slider("Age (Years)", 18, 90, 40)
    gender = st.selectbox("Gender", ["Female", "Male"])
    height = st.number_input("Height (cm)", 140, 210, 170)
    weight = st.number_input("Weight (kg)", 40, 150, 70)

with col2:
    ap_hi = st.number_input("Systolic BP", 90, 200, 120)
    ap_lo = st.number_input("Diastolic BP", 60, 130, 80)
    cholesterol = st.selectbox("Cholesterol Level", ["Normal", "Above Normal", "Well Above Normal"])
    gluc = st.selectbox("Glucose Level", ["Normal", "Above Normal", "Well Above Normal"])

col3, col4, col5 = st.columns(3)

with col3:
    smoke = st.selectbox("Smoking", ["No", "Yes"])

with col4:
    alco = st.selectbox("Alcohol Intake", ["No", "Yes"])

with col5:
    active = st.selectbox("Physically Active", ["No", "Yes"])

# -------------------------
# Convert Inputs
# -------------------------

gender = 1 if gender == "Female" else 2
cholesterol = ["Normal","Above Normal","Well Above Normal"].index(cholesterol) + 1
gluc = ["Normal","Above Normal","Well Above Normal"].index(gluc) + 1
smoke = 1 if smoke == "Yes" else 0
alco = 1 if alco == "Yes" else 0
active = 1 if active == "Yes" else 0

height_m = height / 100
BMI = weight / (height_m ** 2)

st.info(f"Calculated BMI: **{BMI:.2f}**")

st.divider()

# -------------------------
# Prediction Button
# -------------------------

if st.button("🔍 Predict Cardiovascular Risk"):

    patient = pd.DataFrame([{
        'gender': gender,
        'ap_hi': ap_hi,
        'ap_lo': ap_lo,
        'cholesterol': cholesterol,
        'gluc': gluc,
        'smoke': smoke,
        'alco': alco,
        'active': active,
        'age_years': age,
        'height_m': height_m,
        'BMI': BMI
    }])

    prob = model.predict_proba(patient)[:,1][0]
    pred = model.predict(patient)[0]

    # Risk category
    if prob < 0.30:
        risk = "Low Risk"
        color = "green"
    elif prob < 0.60:
        risk = "Moderate Risk"
        color = "orange"
    else:
        risk = "High Risk"
        color = "red"

    # Risk factors
    factors = []

    if ap_hi > 130:
        factors.append("High Systolic BP")

    if ap_lo > 85:
        factors.append("High Diastolic BP")

    if cholesterol > 1:
        factors.append("High Cholesterol")

    if gluc > 1:
        factors.append("High Glucose")

    if smoke == 1:
        factors.append("Smoking")

    if age > 50:
        factors.append("Age Risk")

    st.subheader("📊 Prediction Results")

    c1, c2, c3 = st.columns(3)

    with c1:
        if pred == 1:
            st.metric("Disease Status", "Present")
        else:
            st.metric("Disease Status", "Not Detected")

    with c2:
        st.metric("Risk Probability", f"{prob*100:.1f}%")

    with c3:
        st.metric("Risk Category", risk)

    st.divider()

    st.write("### 📈 Risk Level")

    st.progress(float(prob))

    if risk == "Low Risk":
        st.success("Low cardiovascular risk detected")
    elif risk == "Moderate Risk":
        st.warning("Moderate cardiovascular risk")
    else:
        st.error("High cardiovascular risk")

    st.divider()

    st.write("### ⚠️ Contributing Risk Factors")

    if len(factors) == 0:
        st.success("No major risk factors detected")
    else:
        for f in factors:
            st.write("•", f)




