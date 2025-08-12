# Bank Customer Churn Prediction

This repository contains a **Streamlit web app** for predicting whether a bank customer is likely to churn (leave) based on various features such as credit score, country, gender, age, tenure, balance, and more.

## 🚀 Live Demo

Try the app online here:  
[Bank Churn Prediction App](https://bank-churn-predictor-vk.streamlit.app/)

## 📋 Features

- User-friendly web interface built with Streamlit  
- Predicts customer churn using a trained Random Forest model  
- Inputs include credit score, country, gender, age, tenure, balance, products, credit card, active member status, and estimated salary  
- Interactive dropdowns for categorical features like Country and Gender  
- Clear prediction output: whether the customer is likely to stay or leave

## 🛠️ How to Run Locally

1. Clone the repo:  
   git clone https://github.com/your-username/bank_churn_app.git
   cd bank_churn_app
   
2. Install dependencies:
   pip install -r requirements.txt

3. Run the Streamlit app:
   streamlit run app.py
   
📁 Files
app.py — Main Streamlit app code

rfc.pkl — Pickled trained Random Forest model

scaler.pkl — Pickled StandardScaler object

le_country.pkl and le_gender.pkl — Pickled LabelEncoders for categorical features

requirements.txt — Python package dependencies

🤝 Contributions
Feel free to open issues or submit pull requests to improve the app!


Built with ❤️ by Vanshita


