import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB

# Load the dataset
df = pd.read_csv(r"D:\Machine Learning\diabetes.csv")  # Replace with your actual file path

# Prepare the features and target variable
X = df.drop('Outcome', axis=1)  # Features
y = df['Outcome']  # Target variable

# Train the Naive Bayes model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = GaussianNB()
model.fit(X_train, y_train)

def get_input(prompt, input_type):
    """Function to get validated input from the user."""
    while True:
        user_input = input(prompt).strip()  # Get input and remove whitespace
        if not user_input:  # Check for empty input
            print("Input cannot be empty. Please enter a value.")
            continue  # Re-prompt for input
        try:
            return input_type(user_input)  # Convert to the desired input type
        except ValueError:
            print(f"Invalid input. Please enter a valid {input_type.__name__}.")

# Loop to continuously ask for input
while True:
    # Get user input for prediction
    print("Please enter the following details for diabetes prediction:")
    pregnancies = get_input("Number of Pregnancies: ", int)
    glucose = get_input("Glucose Level: ", float)
    blood_pressure = get_input("Blood Pressure: ", float)
    skin_thickness = get_input("Skin Thickness: ", float)
    insulin = get_input("Insulin Level: ", float)
    bmi = get_input("BMI: ", float)
    diabetes_pedigree_function = get_input("Diabetes Pedigree Function: ", float)
    age = get_input("Age: ", int)

    # Create a DataFrame for the input
    user_input = pd.DataFrame(np.array([[pregnancies, glucose, blood_pressure, skin_thickness,
                                          insulin, bmi, diabetes_pedigree_function, age]]),
                              columns=X.columns)

    # Predict the probability of diabetes
    probability = model.predict_proba(user_input)[:, 1]  # Probability of class 1 (diabetes)
    percentage = probability[0] * 100  # Convert to percentage

    # Determine if affected
    affected_status = "affected by diabetes" if percentage >= 50 else "not affected by diabetes"

    # Display the result
    print(f"\nEstimated likelihood of diabetes: {percentage:.2f}%")
    print(f"The individual is {affected_status}.")

    # Optional: Predict future risk based on hypothetical conditions (e.g., increase in age)
    future_age = age + 5  # Example: predicting for 5 years into the future
    future_input = user_input.copy()
    future_input['Age'] = future_age  # Update the age in the future input
    future_probability = model.predict_proba(future_input)[:, 1]
    future_percentage = future_probability[0] * 100

    # Determine future affected status
    future_affected_status = "affected by diabetes" if future_percentage >= 50 else "not affected by diabetes"

    print(f"Projected likelihood of developing diabetes within the next 5 years (age {future_age}): {future_percentage:.2f}%")
    print(f"In 5 years, the individual is expected to be {future_affected_status}.")

    # Ask if the user wants to check again
    while True:  # Loop until valid input is received
        check_again = input("\nWould you like to verify again? (yes/no): ").strip().lower()
        if check_again == 'yes':
            break  # Exit the inner loop to prompt for input again
        elif check_again == 'no':
            print("Thank you for utilizing the diabetes prediction tool. We appreciate your engagement and wish you all the best. Goodbye!")
            exit()  # Exit the program
        else:
            print("Invalid input. Please enter 'yes' for yes or 'no' for nope.")
