
import streamlit as st
import pandas as pd
import joblib

# Load trained model
import os

MODEL_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "models",
    "final_water_quality_model.pkl"
)

model_bundle = joblib.load(MODEL_PATH)

model = model_bundle["model"]
threshold = model_bundle["threshold"]

# Page configuration
st.set_page_config(
    page_title="Water Quality Prediction",
    page_icon="💧",
    layout="centered"
)
# Custom application styling
st.markdown("""
<style>
    .block-container {
        max-width: 1100px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    h1 {
        font-size: 2.5rem !important;
        font-weight: 750 !important;
    }

    h2 {
        font-weight: 650 !important;
    }

    div.stButton > button {
        border-radius: 10px;
        font-weight: 600;
        padding: 0.6rem 1.5rem;
    }

    div[data-testid="stMetric"] {
        background-color: rgba(100, 150, 200, 0.08);
        padding: 18px;
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)

# Application title
st.title("💧 Water Quality Prediction System")
st.markdown(
    """
    <p style="font-size:18px; color:#A9B4C2;">
        An intelligent machine learning application for predicting
        water potability using nine physicochemical parameters.
    </p>
    """,
    unsafe_allow_html=True
)


st.write(
    "Enter the water-quality parameters below "
    "to obtain a machine-learning-based potability prediction."
)

st.info(
    "This application provides educational predictions only. "
    "It does not replace certified laboratory water testing."
)

# Input section
st.header("Enter Water Quality Parameters")

col1, col2 = st.columns(2)

with col1:
    ph = st.number_input("pH", value=7.0)
    hardness = st.number_input("Hardness", value=200.0)
    solids = st.number_input("Solids", value=15000.0)
    chloramines = st.number_input("Chloramines", value=7.0)
    sulfate = st.number_input("Sulfate", value=350.0)

with col2:
    conductivity = st.number_input("Conductivity", value=400.0)
    organic_carbon = st.number_input("Organic Carbon", value=12.0)
    trihalomethanes = st.number_input("Trihalomethanes", value=70.0)
    turbidity = st.number_input("Turbidity", value=4.0)


# Prediction button
if st.button("Predict Water Quality", type="primary"):

    # Clear any previous prediction
    st.session_state.pop("prediction_result", None)

    # Validate input values
    if ph < 0 or ph > 14:
        st.error("pH must be between 0 and 14.")

    elif any(value < 0 for value in [
        hardness, solids, chloramines, sulfate,
        conductivity, organic_carbon,
        trihalomethanes, turbidity
    ]):
        st.error("Water-quality measurements cannot be negative.")

    else:
        input_data = pd.DataFrame([{
            "ph": ph,
            "Hardness": hardness,
            "Solids": solids,
            "Chloramines": chloramines,
            "Sulfate": sulfate,
            "Conductivity": conductivity,
            "Organic_carbon": organic_carbon,
            "Trihalomethanes": trihalomethanes,
            "Turbidity": turbidity
        }])

        probability = model.predict_proba(input_data)[0][1]
        prediction = int(probability >= threshold)

        # Store the latest valid prediction
        st.session_state["prediction_result"] = {
            "probability": probability,
            "prediction": prediction
        }

# Display the latest valid prediction
if "prediction_result" in st.session_state:

    result = st.session_state["prediction_result"]

    st.subheader("Prediction Result")

    st.metric(
        "Potability Probability",
        f"{result['probability'] * 100:.2f}%"
    )

    if result["prediction"] == 1:
        st.success("Model Prediction: Potable")
    else:
        st.error("Model Prediction: Non-Potable")

    st.caption(f"Classification threshold: {threshold:.2f}")

    st.warning(
        "A Potable prediction does not establish that water is safe "
        "to drink. Always verify water quality through certified laboratory testing."
    )



# About the Project
st.divider()

with st.expander("📘 About This Project"):

    st.subheader("Project Overview")

    st.write(
        "This project uses machine learning to predict water potability "
        "based on nine physicochemical parameters."
    )

    st.subheader("Dataset Information")

    st.write("""
    - Dataset: Water Potability Dataset
    - Total observations: 3,276
    - Input features: 9
    - Target variable: Potability
    - Class 0: Non-Potable
    - Class 1: Potable
    """)

    st.subheader("Machine Learning Model")

    st.write("""
    - Algorithm: Tuned Random Forest Classifier
    - Missing value treatment: Median imputation
    - Hyperparameter optimization: GridSearchCV
    - Classification threshold: 0.30
    """)

    st.subheader("Model Evaluation")

    st.write("""
    | Metric | Test Score |
    |---|---:|
    | Accuracy | 53.20% |
    | Precision | 44.59% |
    | Recall | 82.03% |
    | F1-Score | 57.77% |
    | ROC-AUC | 66.89% |
    | PR-AUC | 60.48% |
    """)

    st.subheader("Important Limitation")

    st.warning(
        "This model is intended for educational and preliminary screening "
        "purposes. Its predictions cannot establish drinking-water safety. "
        "Certified laboratory testing is essential."
    )
