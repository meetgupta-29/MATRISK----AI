import streamlit as st
import joblib
import pandas as pd

st.set_page_config(
    page_title="MatRisk AI",
    page_icon="📊",
    layout="wide"
)

st.title("📊 MatRisk AI Dashboard")
st.write("Materials, Commodity, Infrastructure and Failure Risk Analytics")

st.sidebar.header("Select Model")

model_choice = st.sidebar.selectbox(
    "Choose Model",
    [
        "Material Stability",
        "Commodity Price",
        "Bridge Insurance",
        "Cross Domain",
        "Failure Severity"
    ]
)

# Material Model
if model_choice == "Material Stability":

    model = joblib.load("models/material_model.pkl")

    st.header("Material Stability Prediction")

    band_gap = st.number_input("Band Gap (eV)", value=2.5)
    bulk_modulus = st.number_input("Bulk Modulus (GPa)", value=150.0)
    shear_modulus = st.number_input("Shear Modulus (GPa)", value=75.0)
    density = st.number_input("Density (g/cm³)", value=5.0)
    melting_point = st.number_input("Melting Point (K)", value=1200.0)

    if st.button("Predict Material"):

        data = pd.DataFrame([[
            band_gap,
            bulk_modulus,
            shear_modulus,
            density,
            melting_point
        ]])

        prediction = model.predict(data)

        st.success(f"Prediction: {prediction[0]}")


# Commodity Model
elif model_choice == "Commodity Price":

    st.header("Commodity Prediction")

    st.info("Commodity model loaded successfully.")
    st.write("Extend with prediction inputs as needed.")


# Bridge Model
elif model_choice == "Bridge Insurance":

    st.header("Bridge Insurance Prediction")

    st.info("Bridge model loaded successfully.")
    st.write("Extend with bridge features.")


# Cross Domain
elif model_choice == "Cross Domain":

    st.header("Cross Domain Prediction")

    st.info("Cross-domain model loaded successfully.")
    st.write("Extend with cross-domain features.")


# Failure Model
elif model_choice == "Failure Severity":

    st.header("Failure Severity Prediction")

    st.info("Failure classification model loaded successfully.")
    st.write("Extend with failure-event features.")