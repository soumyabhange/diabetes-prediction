import joblib
import pandas as pd

# Load trained model and feature names
model = joblib.load("five_feature_model.pkl")
features = joblib.load("five_feature_columns.pkl")


def predict_diabetes(input_data):

    if len(input_data) != 5:
        raise ValueError("Please provide exactly 5 input values.")

    # Convert input into DataFrame
    input_df = pd.DataFrame(
        [input_data],
        columns=features
    )

    # Predict
    prediction = model.predict(input_df)[0]

    probability = model.predict_proba(input_df)[0][1]

    result = {
        "prediction": int(prediction),
        "probability": round(float(probability) * 100, 2),
        "message": (
            "Higher predicted likelihood"
            if prediction == 1
            else "Lower predicted likelihood"
        )
    }

    return result


# Test the prediction function
if __name__ == "__main__":

    sample_input = [2, 120, 70, 28.5, 35]

    result = predict_diabetes(sample_input)

    print("\nDIABETES PREDICTION RESULT")
    print("Prediction:", result["prediction"])
    print("Estimated Probability:", result["probability"], "%")
    print("Result:", result["message"])