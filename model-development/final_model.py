import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    classification_report,
    confusion_matrix
)

# 1. Load dataset
df = pd.read_csv("diabetes.csv")

# 2. Handle invalid zero values
zero_columns = [
    "Glucose",
    "BloodPressure",
    "BMI"
]

for col in zero_columns:
    df[col] = df[col].replace(0, np.nan)

# 3. Select five features
features = [
    "Pregnancies",
    "Glucose",
    "BloodPressure",
    "BMI",
    "Age"
]

X = df[features]
y = df["Outcome"]

# 4. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 5. Create model pipeline
model = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("classifier", RandomForestClassifier(
        n_estimators=200,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    ))
])

# 6. Train model
model.fit(X_train, y_train)

# 7. Make predictions
predictions = model.predict(X_test)
probabilities = model.predict_proba(X_test)[:, 1]

# 8. Evaluate model
print("\nFINAL 5-FEATURE MODEL RESULTS")

print("Accuracy:", accuracy_score(y_test, predictions))
print("Precision:", precision_score(y_test, predictions, zero_division=0))
print("Recall:", recall_score(y_test, predictions, zero_division=0))
print("F1 Score:", f1_score(y_test, predictions, zero_division=0))
print("ROC-AUC:", roc_auc_score(y_test, probabilities))

print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

# 9. Save trained model
joblib.dump(model, "five_feature_model.pkl")

# 10. Save feature names
joblib.dump(features, "five_feature_columns.pkl")

print("\nModel saved successfully!")
print("Files: five_feature_model.pkl")
print("       five_feature_columns.pkl")