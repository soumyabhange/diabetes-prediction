import pandas as pd
import numpy as np

# Load dataset
def load_dataset():
    df = pd.read_csv("diabetes.csv")
    return df

# Clean dataset
def clean_dataset(df):
    columns = [
        "Glucose",
        "BloodPressure",
        "SkinThickness",
        "Insulin",
        "BMI"
    ]

    df[columns] = df[columns].replace(0, np.nan)
    return df

# Prepare data
def prepare_data():
    df = load_dataset()

    print("Original Dataset:")
    print(df.head())

    print("\nDataset Shape:")
    print(df.shape)

    print("\nMissing Values Before Cleaning:")
    print(df.isnull().sum())

    df = clean_dataset(df)

    print("\nMissing Values After Cleaning:")
    print(df.isnull().sum())

    X = df.drop("Outcome", axis=1)
    y = df["Outcome"]

    return X, y

# Main program
if __name__ == "__main__":
    X, y = prepare_data()

    print("\nFeatures:")
    print(X.head())

    print("\nTarget:")
    print(y.head())