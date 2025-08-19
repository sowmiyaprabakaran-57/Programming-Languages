import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from statsmodels.stats.outliers_influence import variance_inflation_factor

# Sample dataset creation
data = {
    'YearsExperience': [1, 2, 3, 4, 5],
    'EducationLevel': [1, 2, 2, 3, 3],  # Assume education levels are encoded numerically
    'TrainingHours': [10, 20, 30, 40, 50],
    'PerformanceRating': [1, 0, 1, 0, 1]  # Binary outcome variable (0 = Not High Performance, 1 = High Performance)
}

df = pd.DataFrame(data)

# Step 1: Compute the correlation matrix
correlation_matrix = df.corr()

# Step 2: Visualize the correlation matrix using a heatmap
sns.heatmap(correlation_matrix, annot=True)
plt.show()

# Step 3: Identify highly correlated features (threshold = 0.8)
threshold = 0.8
high_corr_pairs = np.where(np.abs(correlation_matrix) > threshold)

# Create a set of features to drop
features_to_drop = set()
for i in range(len(high_corr_pairs[0])):
    if high_corr_pairs[0][i] != high_corr_pairs[1][i]:
        features_to_drop.add(df.columns[high_corr_pairs[1][i]])

# Drop one feature from each pair of highly correlated features
df_reduced = df.drop(columns=features_to_drop)

# Step 4: Fit logistic regression model with reduced dataset
X = df_reduced.drop('PerformanceRating', axis=1)
y = df_reduced['PerformanceRating']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression()
model.fit(X_train, y_train)

# Output model coefficients or performance metrics as needed
print("Model coefficients:", model.coef_)