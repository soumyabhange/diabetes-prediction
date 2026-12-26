import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score
)

# 1. Load dataset
df = pd.read_csv("diabetes.csv")

# 2. Handle invalid zero values
zero_columns = [
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI"
]

for col in zero_columns:
    df[col] = df[col].replace(0, np.nan)

# 3. Define features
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
X = df[features_8]

# 4. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

results = []

# 5. Evaluation function
def evaluate_model(name, features, model):

    X_train_part = X_train[features]
    X_test_part = X_test[features]

    model.fit(X_train_part, y_train)

    predictions = model.predict(X_test_part)
    probabilities = model.predict_proba(X_test_part)[:, 1]

    metrics = {
        "Model": name,
        "Accuracy": accuracy_score(y_test, predictions),
        "Precision": precision_score(
            y_test, predictions, zero_division=0
        ),
        "Recall": recall_score(
            y_test, predictions, zero_division=0
        ),
        "F1 Score": f1_score(
            y_test, predictions, zero_division=0
        ),
        "ROC-AUC": roc_auc_score(y_test, probabilities)
    }

    results.append(metrics)

    print("\n", name)

    for key, value in metrics.items():
        if key != "Model":
            print(f"{key}: {value:.4f}")


# 6. Logistic Regression
def logistic_model():
    return Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(
            max_iter=2000,
            class_weight="balanced",
            random_state=42
        ))
    ])


# 7. Random Forest
def random_forest_model():
    return Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("model", RandomForestClassifier(
            n_estimators=200,
            class_weight="balanced",
            random_state=42,
            n_jobs=-1
        ))
    ])


# 8. Compare four models
evaluate_model(
    "5 Features - Logistic Regression",
    features_5,
    logistic_model()
)

evaluate_model(
    "5 Features - Random Forest",
    features_5,
    random_forest_model()
)

evaluate_model(
    "8 Features - Logistic Regression",
    features_8,
    logistic_model()
)

evaluate_model(
    "8 Features - Random Forest",
    features_8,
    random_forest_model()
)


# 9. Display final comparison
comparison = pd.DataFrame(results)

print("\nFINAL MODEL COMPARISON")
print(comparison.to_string(index=False))

# 10. Save results
comparison.to_csv(
    "feature_comparison_metrics.csv",
    index=False
)

print("\nComparison completed successfully!")
print("Results saved in feature_comparison_metrics.csv")