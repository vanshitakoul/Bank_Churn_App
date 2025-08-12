import streamlit as st 
import pandas as pd
import numpy as np
import pickle

# Load trained objects
rfc = pickle.load(open('rfc.pkl', 'rb'))
sclr = pickle.load(open('scaler.pkl', 'rb'))  # ✅ Load the scaler used in training
le_country = pickle.load(open('le_country.pkl', 'rb'))
le_gender = pickle.load(open('le_gender.pkl', 'rb'))

def prediction(credit_score, country, gender, age, tenure, balance, products_number, credit_card, active_member, estimated_salary):
    # Encode categorical features
    country_encoded = le_country.transform([country])[0]
    gender_encoded = le_gender.transform([gender])[0]
    credit_card_val = 1 if credit_card == "Yes" else 0
    active_member_val = 1 if active_member == "Yes" else 0

    # Prepare features (same order as training)
    features = np.array([[credit_score, country_encoded, gender_encoded, age, tenure,
                          balance, products_number, credit_card_val, active_member_val, estimated_salary]])
    
    # Scale with the training scaler
    features_scaled = sclr.transform(features)
    
    # Predict
    pred = rfc.predict(features_scaled)[0]
    return pred

# Streamlit UI
st.title('🏦 Bank Customer Churn Prediction')

credit_score = st.number_input('Credit Score', min_value=0)
country = st.selectbox('Country', ['France', 'Spain'])  # ✅ Fixed options
gender = st.selectbox('Gender', ['Male', 'Female'])     # ✅ Fixed options
age = st.number_input('Age', min_value=18, max_value=100)
tenure = st.number_input('Tenure (years)', min_value=0, max_value=50)
balance = st.number_input('Balance', min_value=0.0, format="%.2f")
products_number = st.number_input('Number of Products', min_value=1, max_value=10)
credit_card = st.selectbox('Has Credit Card?', ['Yes', 'No'])
active_member = st.selectbox('Is Active Member?', ['Yes', 'No'])
estimated_salary = st.number_input('Estimated Salary', min_value=0.0, format="%.2f")

if st.button('Predict'):
    pred = prediction(credit_score, country, gender, age, tenure, balance, products_number, credit_card, active_member, estimated_salary)
    if pred == 1:
        st.error("🚨 The customer is likely to leave.")
    else:
        st.success("✅ The customer is likely to stay.")
