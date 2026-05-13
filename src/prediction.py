import pandas as pd

def predict_diabetes(
    model,
    input_data
):

    input_df = pd.DataFrame(
        [input_data]
    )

    prediction = model.predict(
        input_df
    )[0]

    return prediction