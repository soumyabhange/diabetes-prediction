
import sqlite3

# Connect to the database
def get_connection():
    connection = sqlite3.connect("diabetes.db")
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


# Create database tables
def create_tables():

    connection = get_connection()
    cursor = connection.cursor()

    # Create patients table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        age INTEGER,
        pregnancies INTEGER,
        glucose REAL,
        blood_pressure REAL,
        skin_thickness REAL,
        insulin REAL,
        bmi REAL,
        diabetes_pedigree REAL
    )
    """)

    # Create predictions table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id INTEGER,
        prediction TEXT,
        probability REAL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (patient_id) REFERENCES patients(id)
    )
    """)

    connection.commit()
    connection.close()

    print("Database tables created successfully!")


# Retrieve all patients
def get_patients():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM patients")

    patients = cursor.fetchall()

    connection.close()

    return patients

# Add a new patient
def add_patient(age, pregnancies, glucose, blood_pressure,
                skin_thickness, insulin, bmi, diabetes_pedigree):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
    INSERT INTO patients
    (age, pregnancies, glucose, blood_pressure,
     skin_thickness, insulin, bmi, diabetes_pedigree)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (age, pregnancies, glucose, blood_pressure,
          skin_thickness, insulin, bmi, diabetes_pedigree))

    connection.commit()
    patient_id = cursor.lastrowid
    connection.close()

    return patient_id
# Add a new prediction
def add_prediction(patient_id, prediction, probability):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
    INSERT INTO predictions
    (patient_id, prediction, probability)
    VALUES (?, ?, ?)
    """, (patient_id, prediction, probability))
    connection.commit()
    prediction_id = cursor.lastrowid
    connection.close()

    return prediction_id
# Retrieve all predictions
def get_predictions():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM predictions")

    predictions = cursor.fetchall()

    connection.close()

    return predictions


# Retrieve combined patient and prediction history
def get_patient_history():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT
        patients.id,
        patients.age,
        patients.glucose,
        patients.bmi,
        predictions.prediction,
        predictions.probability,
        predictions.created_at
    FROM patients
    JOIN predictions
    ON patients.id = predictions.patient_id
    """)

    history = cursor.fetchall()

    connection.close()

    return history


# Run this section when executing database.py directly
if __name__ == "__main__":

    create_tables()

    print("\nPatient Records:")
    for patient in get_patients():
        print(patient)

    print("\nPrediction History:")
    for prediction in get_predictions():
        print(prediction)

    print("\nCombined Patient and Prediction Details:")
    for record in get_patient_history():
        print(record)
