import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("diabetes.csv")

# Replace invalid zero values with NaN
columns = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]
df[columns] = df[columns].replace(0, np.nan)

# Basic information
print("First 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

# 1. Diabetes Outcome Count
sns.countplot(x="Outcome", data=df)
plt.title("Diabetes Outcome Distribution")
plt.xlabel("Outcome (0 = Non-diabetic, 1 = Diabetic)")
plt.ylabel("Count")
plt.savefig("eda_outcome.png")
plt.show()

# 2. Glucose Distribution
sns.histplot(df["Glucose"].dropna(), kde=True)
plt.title("Glucose Distribution")
plt.xlabel("Glucose")
plt.savefig("eda_glucose.png")
plt.show()

# 3. BMI Distribution
sns.histplot(df["BMI"].dropna(), kde=True)
plt.title("BMI Distribution")
plt.xlabel("BMI")
plt.savefig("eda_bmi.png")
plt.show()

# 4. Correlation Heatmap
plt.figure(figsize=(10, 7))
sns.heatmap(df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Feature Correlation Heatmap")
plt.tight_layout()
plt.savefig("eda_correlation.png")
plt.show()

# 5. Glucose vs Outcome
sns.boxplot(x="Outcome", y="Glucose", data=df)
plt.title("Glucose vs Diabetes Outcome")
plt.savefig("eda_glucose_outcome.png")
plt.show()

print("\nEDA Completed Successfully!")