import joblib

from preprocessing import prepare_data
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, roc_auc_score, confusion_matrix,
    classification_report
)

# Load dataset
X, y = prepare_data()

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Cross-validation
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

# Logistic Regression pipeline
lr = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(max_iter=3000, random_state=42))
])

lr_params = {
    "model__C": [0.01, 0.1, 1, 10],
    "model__class_weight": [None, "balanced"]
}

# Random Forest pipeline
rf = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("model", RandomForestClassifier(random_state=42))
])

rf_params = {
    "model__n_estimators": [200, 400],
    "model__max_depth": [None, 5, 10],
    "model__min_samples_split": [2, 5],
    "model__min_samples_leaf": [1, 2],
    "model__class_weight": [None, "balanced"]
}

# Model tuning
models = {
    "Logistic Regression": (lr, lr_params),
    "Random Forest": (rf, rf_params)
}

best_score = -1
best_model = None
best_name = ""

metrics_text = ""

for name, (model, params) in models.items():

    print("\nTuning", name, "...")

    search = GridSearchCV(
        model,
        params,
        cv=cv,
        scoring="f1",
        refit=True,
        n_jobs=-1
    )

    search.fit(X_train, y_train)

    trained_model = search.best_estimator_

    print("Best Parameters:", search.best_params_)
    print("Cross-validation F1:", round(search.best_score_, 4))

    # Test predictions
    y_pred = trained_model.predict(X_test)
    y_prob = trained_model.predict_proba(X_test)[:, 1]

    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, zero_division=0)
    recall = recall_score(y_test, y_pred, zero_division=0)
    f1 = f1_score(y_test, y_pred, zero_division=0)
    auc = roc_auc_score(y_test, y_prob)

    result = f"""
{name}
Accuracy: {accuracy:.4f}
Precision: {precision:.4f}
Recall: {recall:.4f}
F1 Score: {f1:.4f}
ROC AUC: {auc:.4f}

Confusion Matrix:
{confusion_matrix(y_test, y_pred)}

Classification Report:
{classification_report(y_test, y_pred, zero_division=0)}
"""

    print(result)
    metrics_text += result + "\n"

    if search.best_score_ > best_score:
        best_score = search.best_score_
        best_model = trained_model
        best_name = name

# Save best model
joblib.dump(best_model, "diabetes_model.pkl")

# Save evaluation results
with open("model_metrics.txt", "w") as file:
    file.write("Best Model: " + best_name + "\n")
    file.write("Best Cross-validation F1: " + str(best_score) + "\n")
    file.write(metrics_text)

print("\nBest Model:", best_name)
print("Model saved successfully!")
print("Metrics saved successfully!")