import pandas as pd

def load_data():

    df = pd.read_csv(
        'Data/diabetes.csv'
    )

    return df