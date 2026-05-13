from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.model_training import train_model
from src.prediction import predict_diabetes
from src.visualization import plot_outcome_distribution

def main():

    # Load dataset
    df = load_data()

    print(
        df.head()
    )

    # Visualization
    plot_outcome_distribution(df)

    # Preprocess
    X_train, X_test, y_train, y_test = preprocess_data(
        df
    )

    # Train model
    model = train_model(
        X_train,
        X_test,
        y_train,
        y_test
    )

    # User Input
    print(
        "\nEnter Patient Details"
    )

    pregnancies = int(input("Pregnancies: "))
    glucose = int(input("Glucose: "))
    blood_pressure = int(input("Blood Pressure: "))
    skin_thickness = int(input("Skin Thickness: "))
    insulin = int(input("Insulin: "))
    bmi = float(input("BMI: "))
    diabetes_pedigree = float(input("Diabetes Pedigree Function: "))
    age = int(input("Age: "))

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

    if prediction == 1:

        print(
            "\nHigh Diabetes Risk Detected"
        )

    else:

        print(
            "\nLow Diabetes Risk"
        )

if __name__ == "__main__":

    main()