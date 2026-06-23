import streamlit as st
import pandas as pd
import joblib


model = joblib.load("LogisticRegression.pkl")
scaler = joblib.load("scaler.pkl")
expected_columns = joblib.load("columns.pkl")


st.title("Heartstroke prediction by Sarthak")
st.markdown("Provide the following details")


age = st.slider("Age", 18, 100, 40)
sex = st.selectbox("Sex", ["M", "F"])
chestpain = st.selectbox("Chest Pain Type", ["ATA", "NAP", "TA", "ASY"])
restingBP = st.number_input("RestingBP (mm Hg)", min_value=80, max_value=200, value=120)
cholesterol = st.number_input("Cholesterol (mg/dL)", min_value=100, max_value=600, value=200)
fasting_bp = st.selectbox("Fasting Blood Sugar > 120 mg/dL", [0, 1])
maxHR = st.slider("Max Heart Rate", 60, 220, 150)
excercise_anginast = st.selectbox("Exercise Induced Angina", ["Y", "N"])
oldpeak = st.slider("Oldpeak(St Depression)", 0.0, 6.0, 1.0)
st_slope = st.selectbox("ST Slope", ["up", "Flat", "Down"]) 
resting_ecg = st.selectbox("RestingECG", ["Normal", "ST", "LVH"])


if st.button("Predict"):
    
    raw_data = {
        "Age": [age],
        "Sex": [sex],
        "ChestPainType": [chestpain],
        "RestingBP": [restingBP],
        "Cholesterol": [cholesterol],
        "FastingBS": [fasting_bp],
        "MaxHR": [maxHR],
        "ExerciseAngina": [excercise_anginast],
        "Oldpeak": [oldpeak],
        "ST_Slope": [st_slope],
        "RestingECG": [resting_ecg]
    }
    
   
    raw_df = pd.DataFrame(raw_data)
    
    
    input_df = pd.get_dummies(raw_df)
    
   
    input_df = input_df.reindex(columns=expected_columns, fill_value=0)
    
    
    scaled_input = scaler.transform(input_df)
    prediction = model.predict(scaled_input)
       
    
    if int(prediction[0]) == 1:
        st.error("⚠️ High Risk of heart Disease")   
    else:
        st.success("✅ Low Risk of heart Disease")


