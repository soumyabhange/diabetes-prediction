import joblib
import pandas as pd

# Load trained model
model = joblib.load("diabetes_model.pkl")

# Sample input data
data = {
    "Pregnancies": [2],
    "Glucose": [120],
    "BloodPressure": [70],
    "SkinThickness": [25],
    "Insulin": [80],
    "BMI": [28.5],
    "DiabetesPedigreeFunction": [0.5],
    "Age": [30]
}

# Convert input into DataFrame
input_data = pd.DataFrame(data)

# Make prediction
prediction = model.predict(input_data)

# Display result
if prediction[0] == 1:
    print("Predicted Class: 1")
    print("Diabetes-positive class predicted")
else:
    print("Predicted Class: 0")
    print("Diabetes-negative class predicted")