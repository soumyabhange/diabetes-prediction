import pandas as pd
import numpy as np

from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier

# Load dataset
df = pd.read_csv("diabetes.csv")

# Replace invalid zeros
zero_columns = [
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI"
]

for col in zero_columns:
    df[col] = df[col].replace(0, np.nan)

# Define feature sets
features_5 = [
    "Pregnancies",
    "Glucose",
    "BloodPressure",
    "BMI",
    "Age"
]

features_8 = [
    "Pregnancies",
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
    "DiabetesPedigreeFunction",
    "Age"
]

y = df["Outcome"]

# Create Random Forest pipeline
def create_model():
    return Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("model", RandomForestClassifier(
            n_estimators=200,
            class_weight="balanced",
            random_state=42,
            n_jobs=-1
        ))
    ])

# 5-fold stratified cross-validation
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

scoring = {
    "accuracy": "accuracy",
    "precision": "precision",
    "recall": "recall",
    "f1": "f1",
    "roc_auc": "roc_auc"
}

results = []

for name, features in [
    ("5-Feature Random Forest", features_5),
    ("8-Feature Random Forest", features_8)
]:

    X = df[features]

    scores = cross_validate(
        create_model(),
        X,
        y,
        cv=cv,
        scoring=scoring,
        n_jobs=-1
    )

    result = {"Model": name}

    for metric in scoring:
        result[metric.upper()] = scores[
            "test_" + metric
        ].mean()

    results.append(result)

# Display results
comparison = pd.DataFrame(results)

print("\n5-FOLD CROSS-VALIDATION RESULTS")
print(comparison.to_string(index=False))

# Save results
comparison.to_csv(
    "cross_validation_results.csv",
    index=False
)

print("\nResults saved successfully!")