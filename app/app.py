import streamlit as st
import pandas as pd
import joblib
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.preprocess import preprocess_input


st.set_page_config(
    page_title="Bad Debt Prediction System",
    layout="wide"
)

st.title("💳 Bad Debt Prediction System")

st.write(
    "This application predicts the **risk of default** for a customer using "
    "historical credit and behavioral attributes. The system prioritizes "
    "**recall on defaulters** to reduce financial risk."
)


@st.cache_resource
def load_artifacts():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

    model_path = os.path.join(base_dir, "models", "credit_risk_model.pkl")
    feature_path = os.path.join(base_dir, "models", "feature_columns.pkl")
    data_path = os.path.join(base_dir, "data", "bad_debt_data_cleaned.csv")

    model = joblib.load(model_path)
    feature_columns = joblib.load(feature_path)
    customer_data = pd.read_csv(data_path)

    return model, feature_columns, customer_data


model, feature_columns, customer_data = load_artifacts()
THRESHOLD = 0.35


st.subheader("Customer Risk Assessment")

customer_id = st.text_input(
    "Enter Customer ID",
    placeholder="Enter Customer ID"
)


if customer_id:
    if "Customer ID" not in customer_data.columns:
        st.error("Customer ID column not found in data.")
        st.stop()

    customer_data["Customer ID"] = (
        customer_data["Customer ID"]
        .astype(str)
        .str.replace(".0", "", regex=False)
        .str.strip()
    )

    customer_id_clean = customer_id.strip()

    customer_row = customer_data[
        customer_data["Customer ID"] == customer_id_clean
    ]

    if customer_row.empty:
        st.error("Customer ID not found in records.")
    else:
        try:
            X_processed = preprocess_input(customer_row, feature_columns)

            risk_probability = model.predict_proba(X_processed)[0][1]

            st.subheader("Risk Result")
            st.metric(
                label="Probability of Default",
                value=f"{risk_probability:.2%}"
            )

            risk_label = (
                "High Risk" if risk_probability >= THRESHOLD else "Low Risk"
            )

            st.metric(
                label="Risk Category",
                value=risk_label
            )

            st.info(f"Decision threshold used: {THRESHOLD}")

        except Exception as e:
            st.error("Prediction failed due to preprocessing or model error.")
            st.exception(e)


st.sidebar.header("Model Information")
st.sidebar.write(
    """
    **Model:** XGBoost Classifier  
    **Primary Metric:** Recall on defaulters  
    **Decision Threshold:** 0.35  
    **Usage:** Internal credit risk assessment tool
    """
)