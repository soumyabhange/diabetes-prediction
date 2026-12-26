from predict import predict_diabetes

# Different input from the application
user_input = [2,120,70,28.5,35]

# Get prediction
result = predict_diabetes(user_input)

# Display result
print("Application Input:", user_input)
print("Prediction:", result["prediction"])
print("Estimated Probability:", result["probability"], "%")
print("Result:", result["message"])