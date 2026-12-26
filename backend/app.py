from flask import Flask, jsonify, request
from flask_cors import CORS
import math

from database import (
    add_patient,
    add_prediction,
    get_patients,
    get_predictions,
    get_patient_history
)

app = Flask(__name__)
CORS(app)


# Validate JSON input
def get_json_data():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return None

    return data


# Validate numeric values
def valid_number(value):

    if isinstance(value, bool):
        return False

    if not isinstance(value, (int, float)):
        return False

    return math.isfinite(value)


# Home route
@app.route("/", methods=["GET"])
def home():

    return jsonify({
        "message": "Diabetes Prediction API is running!",
        "status": "success"
    })


# Get all patients
@app.route("/patients", methods=["GET"])
def patients():

    records = get_patients()

    patient_list = []

    for record in records:

        patient_list.append({
            "id": record[0],
            "age": record[1],
            "pregnancies": record[2],
            "glucose": record[3],
            "blood_pressure": record[4],
            "skin_thickness": record[5],
            "insulin": record[6],
            "bmi": record[7],
            "diabetes_pedigree": record[8]
        })

    return jsonify(patient_list)


# Add a new patient
@app.route("/patients", methods=["POST"])
def create_patient():

    data = get_json_data()

    if data is None:
        return jsonify({"error": "Valid JSON object is required"}), 400

    required_fields = [
        "age",
        "pregnancies",
        "glucose",
        "blood_pressure",
        "skin_thickness",
        "insulin",
        "bmi",
        "diabetes_pedigree"
    ]

    for field in required_fields:

        if field not in data:
            return jsonify({
                "error": f"Missing field: {field}"
            }), 400

        if not valid_number(data[field]) or data[field] < 0:
            return jsonify({
                "error": f"{field} must be a non-negative number"
            }), 400

    for field in ["age", "pregnancies"]:

        if not isinstance(data[field], int):
            return jsonify({
                "error": f"{field} must be an integer"
            }), 400

    try:

        patient_id = add_patient(
            data["age"],
            data["pregnancies"],
            data["glucose"],
            data["blood_pressure"],
            data["skin_thickness"],
            data["insulin"],
            data["bmi"],
            data["diabetes_pedigree"]
        )

        return jsonify({
            "message": "Patient added successfully",
            "patient_id": patient_id
        }), 201

    except Exception:
        app.logger.exception("Patient creation failed")
        return jsonify({
            "error": "Unable to save patient"
        }), 500


# Get all predictions
@app.route("/predictions", methods=["GET"])
def predictions():

    records = get_predictions()

    prediction_list = []

    for record in records:

        prediction_list.append({
            "id": record[0],
            "patient_id": record[1],
            "prediction": record[2],
            "probability": record[3],
            "created_at": record[4]
        })

    return jsonify(prediction_list)


# Save a prediction
@app.route("/predictions", methods=["POST"])
def save_prediction():

    data = get_json_data()

    if data is None:
        return jsonify({"error": "Valid JSON object is required"}), 400

    required_fields = [
        "patient_id",
        "prediction",
        "probability"
    ]

    for field in required_fields:

        if field not in data:
            return jsonify({
                "error": f"Missing field: {field}"
            }), 400

    patient_id = data["patient_id"]
    prediction = data["prediction"]
    probability = data["probability"]

    if isinstance(patient_id, bool) or not isinstance(patient_id, int) or patient_id <= 0:
        return jsonify({
            "error": "Patient ID must be a positive integer"
        }), 400

    if prediction not in ["Positive", "Negative"]:
        return jsonify({
            "error": "Prediction must be Positive or Negative"
        }), 400

    if not valid_number(probability) or not 0 <= probability <= 1:
        return jsonify({
            "error": "Probability must be between 0 and 1"
        }), 400

    # Check whether the patient exists
    existing_patient_ids = [
        record[0] for record in get_patients()
    ]

    if patient_id not in existing_patient_ids:
        return jsonify({
            "error": "Patient not found"
        }), 404

    try:

        prediction_id = add_prediction(
            patient_id,
            prediction,
            probability
        )

        return jsonify({
            "message": "Prediction saved successfully",
            "prediction_id": prediction_id
        }), 201

    except Exception:
        app.logger.exception("Prediction saving failed")
        return jsonify({
            "error": "Unable to save prediction"
        }), 500


# Get complete prediction history
@app.route("/history", methods=["GET"])
def history():

    records = get_patient_history()

    history_list = []

    for record in records:

        history_list.append({
            "patient_id": record[0],
            "age": record[1],
            "glucose": record[2],
            "bmi": record[3],
            "prediction": record[4],
            "probability": record[5],
            "created_at": record[6]
        })

    return jsonify(history_list)


if __name__ == "__main__":

    app.run(debug=True, port=5000)