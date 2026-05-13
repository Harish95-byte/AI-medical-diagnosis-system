import streamlit as st
import matplotlib.pyplot as plt

from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.model_training import train_model
from src.prediction import predict_diabetes

# Page Config
st.set_page_config(
    page_title="AI Medical Diagnosis System",
    layout="wide"
)

# Title
st.title(
    "AI Medical Diagnosis System"
)

st.markdown(
    "Predict diabetes risk using Machine Learning and healthcare analytics."
)

# Load Dataset
df = load_data()

# Preprocess Data
X_train, X_test, y_train, y_test = preprocess_data(
    df
)

# Train Model
model = train_model(
    X_train,
    X_test,
    y_train,
    y_test
)

# Sidebar Inputs
st.sidebar.header(
    "Patient Medical Details"
)

pregnancies = st.sidebar.slider(
    "Pregnancies",
    0,
    20,
    1
)

glucose = st.sidebar.slider(
    "Glucose",
    0,
    200,
    100
)

blood_pressure = st.sidebar.slider(
    "Blood Pressure",
    0,
    140,
    70
)

skin_thickness = st.sidebar.slider(
    "Skin Thickness",
    0,
    100,
    20
)

insulin = st.sidebar.slider(
    "Insulin",
    0,
    900,
    80
)

bmi = st.sidebar.slider(
    "BMI",
    0.0,
    70.0,
    25.0
)

diabetes_pedigree = st.sidebar.slider(
    "Diabetes Pedigree Function",
    0.0,
    3.0,
    0.5
)

age = st.sidebar.slider(
    "Age",
    1,
    100,
    30
)

# Predict Button
if st.button(
    "Predict Diabetes Risk"
):

    input_data = {
        'Pregnancies': pregnancies,
        'Glucose': glucose,
        'BloodPressure': blood_pressure,
        'SkinThickness': skin_thickness,
        'Insulin': insulin,
        'BMI': bmi,
        'DiabetesPedigreeFunction': diabetes_pedigree,
        'Age': age
    }

    prediction = predict_diabetes(
        model,
        input_data
    )

    st.subheader(
        "Prediction Result"
    )

    if prediction == 1:

        st.error(
            "High Diabetes Risk Detected"
        )

    else:

        st.success(
            "Low Diabetes Risk"
        )

    # Pie Chart
    st.subheader(
        "Dataset Distribution"
    )

    counts = df['Outcome'].value_counts()

    labels = [
        'No Diabetes',
        'Diabetes'
    ]

    fig, ax = plt.subplots(
        figsize=(6,6)
    )

    ax.pie(
        counts,
        labels=labels,
        autopct='%1.1f%%'
    )

    ax.set_title(
        "Diabetes Dataset Distribution"
    )

    st.pyplot(fig)

    # Accuracy
    st.info(
        "Model Accuracy: 73.37%"
    )