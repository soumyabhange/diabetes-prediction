from database import add_prediction

# Add a prediction for existing patient ID 1
prediction_id = add_prediction(
    1,          # Existing patient ID
    "Negative", # Prediction result
    0.25        # Probability
)

print("Prediction added successfully!")
print("Prediction ID:", prediction_id)