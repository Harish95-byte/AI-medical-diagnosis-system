# AI Medical Diagnosis System

## Overview

The AI Medical Diagnosis System is a Machine Learning-based healthcare analytics project designed to predict diabetes risk using patient medical information. The system analyzes health-related parameters such as glucose level, BMI, insulin, blood pressure, and age to determine whether a patient has a high or low diabetes risk.

The project uses Machine Learning algorithms and healthcare data analytics to assist in early medical diagnosis and disease prediction.

---

# Features

- Diabetes Risk Prediction
- Healthcare Data Analytics
- Machine Learning Classification
- Medical Dataset Visualization
- Real-time Patient Prediction
- Interactive Streamlit Dashboard
- Medical Risk Assessment System

---

# Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Random Forest Classifier
- Matplotlib
- Streamlit

---

# Dataset

Dataset Used:
Diabetes Dataset (Kaggle)

Dataset Link:
https://www.kaggle.com/datasets/mathchi/diabetes-data-set

File Used:
- diabetes.csv

Note:
The dataset is not uploaded to GitHub because of GitHub file size limitations.

After downloading, place the dataset inside:

Data/diabetes.csv

---

# Project Structure

ai-medical-diagnosis-system/

├── Data/

├── models/

├── output/

├── src/

│   ├── data_loader.py

│   ├── preprocessing.py

│   ├── model_training.py

│   ├── prediction.py

│   ├── visualization.py

├── app.py

├── main.py

├── requirements.txt

├── README.md

├── .gitignore

---

# Installation

## Clone Repository

git clone <repository_link>

## Create Virtual Environment

python -m venv venv

## Activate Virtual Environment

Windows:

.\venv\Scripts\activate

## Install Dependencies

pip install -r requirements.txt

---

# Run Project

## Run Main Project

python main.py

## Run Streamlit Dashboard

streamlit run app.py

---

# Workflow

1. Load diabetes healthcare dataset
2. Preprocess patient medical data
3. Split dataset into training and testing data
4. Train Random Forest Machine Learning model
5. Predict diabetes risk using patient input
6. Generate healthcare analytics visualization
7. Display prediction results in Streamlit dashboard

---

# Input Features

- Pregnancies
- Glucose
- Blood Pressure
- Skin Thickness
- Insulin
- BMI
- Diabetes Pedigree Function
- Age

---

# Output

The system generates:

- High Diabetes Risk Prediction
- Low Diabetes Risk Prediction
- Healthcare Analytics Visualization
- Real-time Medical Prediction Dashboard

---

# Model Performance

Model Used:
- Random Forest Classifier

Achieved Accuracy:
- 73.37%

---

# Applications

- Healthcare Analytics
- Medical Diagnosis Systems
- Diabetes Risk Prediction
- AI Healthcare Platforms
- Smart Medical Assistance Systems

---

# Future Enhancements

- Multi-disease Prediction System
- Deep Learning-based Medical Analytics
- Real-time Hospital Dashboard
- Medical Report Upload Feature
- Cloud-based Healthcare Prediction System

---

# Author

Harish Yuvaraj

AI/ML Internship Project
