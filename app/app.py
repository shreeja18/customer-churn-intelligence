
from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

# Locate the project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Load the trained machine learning pipeline
MODEL_PATH = BASE_DIR / "outputs" / "models" / "customer_churn_pipeline.pkl"
model = joblib.load(MODEL_PATH)

# Page configuration
st.set_page_config(
    page_title="Customer Churn Intelligence",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Customer Churn Intelligence System")
st.write(
    "Enter customer information to estimate churn probability "
    "and identify the customer's risk category."
)

st.sidebar.header("About the Project")
st.sidebar.write(
    "This application uses a trained machine learning pipeline "
    "to predict customer churn."
)

# Customer input form
with st.form("customer_form"):

    st.subheader("Customer Information")

    col1, col2 = st.columns(2)

    with col1:
        gender = st.selectbox("Gender", ["Female", "Male"])
        senior_citizen = st.selectbox("Senior Citizen", [0, 1])
        partner = st.selectbox("Has Partner?", ["Yes", "No"])
        dependents = st.selectbox("Has Dependents?", ["Yes", "No"])
        tenure = st.slider("Tenure (months)", 0, 72, 12)
        phone_service = st.selectbox("Phone Service", ["Yes", "No"])
        multiple_lines = st.selectbox(
            "Multiple Lines",
            ["No phone service", "No", "Yes"]
        )
        internet_service = st.selectbox(
            "Internet Service",
            ["DSL", "Fiber optic", "No"]
        )

    with col2:
        online_security = st.selectbox(
            "Online Security",
            ["No internet service", "No", "Yes"]
        )
        online_backup = st.selectbox(
            "Online Backup",
            ["No internet service", "No", "Yes"]
        )
        device_protection = st.selectbox(
            "Device Protection",
            ["No internet service", "No", "Yes"]
        )
        tech_support = st.selectbox(
            "Tech Support",
            ["No internet service", "No", "Yes"]
        )
        streaming_tv = st.selectbox(
            "Streaming TV",
            ["No internet service", "No", "Yes"]
        )
        streaming_movies = st.selectbox(
            "Streaming Movies",
            ["No internet service", "No", "Yes"]
        )
        contract = st.selectbox(
            "Contract",
            ["Month-to-month", "One year", "Two year"]
        )
        paperless_billing = st.selectbox(
            "Paperless Billing",
            ["Yes", "No"]
        )

    payment_method = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )

    col3, col4 = st.columns(2)

    with col3:
        monthly_charges = st.number_input(
            "Monthly Charges",
            min_value=0.0,
            max_value=200.0,
            value=70.0
        )

    with col4:
        total_charges = st.number_input(
            "Total Charges",
            min_value=0.0,
            max_value=10000.0,
            value=840.0
        )

    submitted = st.form_submit_button("Predict Churn")

# Make prediction
if submitted:

    customer = pd.DataFrame([{
        "gender": gender,
        "SeniorCitizen": senior_citizen,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone_service,
        "MultipleLines": multiple_lines,
        "InternetService": internet_service,
        "OnlineSecurity": online_security,
        "OnlineBackup": online_backup,
        "DeviceProtection": device_protection,
        "TechSupport": tech_support,
        "StreamingTV": streaming_tv,
        "StreamingMovies": streaming_movies,
        "Contract": contract,
        "PaperlessBilling": paperless_billing,
        "PaymentMethod": payment_method,
        "MonthlyCharges": monthly_charges,
        "TotalCharges": total_charges
    }])

    probability = model.predict_proba(customer)[0][1]
    prediction = model.predict(customer)[0]
    st.write("Churn Probability:", f"{probability:.2%}")
    st.write("Retention Probability:", f"{(1 - probability):.2%}")

    if probability < 0.30:
        risk = "Low"
    elif probability < 0.70:
        risk = "Medium"
    else:
        risk = "High"

    st.divider()
    st.subheader("Prediction Results")

    result_col1, result_col2, result_col3 = st.columns(3)

    with result_col1:
        st.metric(
            "Churn Probability",
            f"{probability:.2%}"
        )

    with result_col2:
        st.metric(
            "Predicted Outcome",
            "Churn" if prediction == 1 else "No Churn"
        )

    with result_col3:
        st.metric("Risk Category", risk)

    if prediction == 1:
        st.warning("The model predicts that this customer may churn.")
    else:
        st.success("The model predicts that this customer may stay.")

