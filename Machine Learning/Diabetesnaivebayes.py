# Step 1: Install scikit-learn (if needed, for Google Colab or Jupyter Notebook)
#!pip install scikit-learn

# Step 2: Import necessary libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score

# Step 3: Load the dataset
df = pd.read_csv(r"D:\Machine Learning\diabetes.csv")  # Replace with your actual file path

# Step 4: Split the data into features (X) and target (y)
X = df.drop('Outcome', axis=1)  # Features (everything except the 'Outcome' column)
y = df['Outcome']               # Target (the 'Outcome' column)

# Step 5: Split the data into training and test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 6: Create the Naive Bayes classifier
nb_model = GaussianNB()

# Step 7: Train the model on the training data
nb_model.fit(X_train, y_train)

# Step 8: Make predictions on the test data
y_pred = nb_model.predict(X_test)

# Step 9: Calculate the accuracy of the predictions
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy * 100:.2f}%")
