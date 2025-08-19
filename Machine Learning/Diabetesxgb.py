# Step 1: Install XGBoost (in Google Colab or Jupyter Notebook)

# Step 2: Import necessary libraries
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import xgboost as xgb

# Step 3: Load the dataset
df = pd.read_csv(r"D:\Machine Learning\diabetes.csv")  # Replace with your actual file path

# Step 4: Split the data into features (X) and target (y)
X = df.drop('Outcome', axis=1)  # Features (everything except the 'Outcome' column)
y = df['Outcome']               # Target (the 'Outcome' column)

# Step 5: Split the data into training and test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 6: Create the XGBoost classifier model
xgb_model = xgb.XGBClassifier(use_label_encoder=False, eval_metric='logloss')

# Step 7: Train the model on the training data
xgb_model.fit(X_train, y_train)

# Step 8: Make predictions on the test data
y_pred = xgb_model.predict(X_test)

# Step 9: Calculate the accuracy of the predictions
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy * 100:.2f}%")
