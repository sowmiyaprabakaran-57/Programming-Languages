import pandas as pd

# Load the Dataset
df = pd.read_csv(r"D:\Machine Learning\diabetes.csv")  # Replace with your actual file path

# Print original dataset shape and head
print("Original Dataset shape:", df.shape)
print("Original Dataset head:\n", df.head())

# Drop the last 10 rows
df_dropped = df[:-10]

# Print new dataset shape and head to verify
print("New Dataset shape after dropping last 10 rows:", df_dropped.shape)
print("New Dataset head:\n", df_dropped.head())
