import joblib
import pandas as pd
import shap
import matplotlib.pyplot as plt

model = joblib.load("five_feature_model.pkl")
features = joblib.load("five_feature_columns.pkl")

print("\nDIABETES PREDICTION - SHAP EXPLANATION")

input_data = []

for feature in features:
    value = float(input(f"Enter {feature}: "))
    input_data.append(value)

input_df = pd.DataFrame([input_data], columns=features)

imputer = model.named_steps["imputer"]
classifier = model.named_steps["classifier"]

transformed_input = imputer.transform(input_df)

explainer = shap.TreeExplainer(classifier)
shap_values = explainer.shap_values(transformed_input)

if isinstance(shap_values, list):
    values = shap_values[1][0]
elif shap_values.ndim == 3:
    values = shap_values[0, :, 1]
else:
    values = shap_values[0]

print("\nFEATURE CONTRIBUTIONS")

for feature, value in zip(features, values):
    print(f"{feature}: {value:.4f}")

plt.figure(figsize=(9, 5))
plt.barh(features, values)
plt.axvline(0, color="black")
plt.xlabel("SHAP Value")
plt.title("Feature Contributions to Prediction")
plt.tight_layout()
plt.savefig("shap_explanation.png")
plt.show()

print("\nExplanation completed!")