import matplotlib.pyplot as plt

def plot_outcome_distribution(df):

    counts = df['Outcome'].value_counts()

    labels = [
        'No Diabetes',
        'Diabetes'
    ]

    plt.figure(
        figsize=(6,6)
    )

    plt.pie(
        counts,
        labels=labels,
        autopct='%1.1f%%'
    )

    plt.title(
        "Diabetes Outcome Distribution"
    )

    plt.show()