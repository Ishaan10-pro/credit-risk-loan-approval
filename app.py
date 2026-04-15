import streamlit as st
import pickle
import pandas as pd

# Load model
model = pickle.load(open("model.pkl", "rb"))

# Title
st.title("Credit Risk Loan Approval System")

st.write("Enter applicant details to predict loan approval")

st.markdown("---")

# Layout
col1, col2 = st.columns(2)

with col1:
    income = st.number_input("Annual Income", min_value=0)
    loan_amount = st.number_input("Loan Amount", min_value=0)
    loan_term = st.number_input("Loan Term", min_value=0)
    cibil_score = st.slider("CIBIL Score", 300, 900, 600)

    dependents = st.number_input("Number of Dependents", min_value=0)

with col2:
    res_assets = st.number_input("Residential Assets Value", min_value=0)
    com_assets = st.number_input("Commercial Assets Value", min_value=0)
    lux_assets = st.number_input("Luxury Assets Value", min_value=0)
    bank_assets = st.number_input("Bank Asset Value", min_value=0)

    education = st.selectbox("Education", ["Graduate", "Not Graduate"])
    self_employed = st.selectbox("Self Employed", ["Yes", "No"])

# Convert categorical
education = 1 if education == "Graduate" else 0
self_employed = 1 if self_employed == "Yes" else 0

st.markdown("---")

# Prediction
if st.button("Predict"):

    input_data = pd.DataFrame([[
        dependents,
        income,
        loan_amount,
        loan_term,
        cibil_score,
        res_assets,
        com_assets,
        lux_assets,
        bank_assets,
        education,
        self_employed
    ]])

    prediction = model.predict(input_data)

    st.subheader("Result")

    if prediction[0] == 1:
        st.success("Loan Approved")
    else:
        st.error("Loan Rejected")