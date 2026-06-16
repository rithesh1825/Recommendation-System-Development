import pandas as pd

from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import MinMaxScaler


# -----------------------------
# Load Dataset
# -----------------------------

df = pd.read_csv("dataset/dataset.csv")

print("Original Shape:", df.shape)


# -----------------------------
# Missing Value Handling
# -----------------------------

print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing values if any

df["Module_Description"] = df["Module_Description"].fillna(
    "No Description"
)

df["Completion_Status"] = df["Completion_Status"].fillna(
    "In Progress"
)

df["Rating"] = df["Rating"].fillna(
    df["Rating"].median()
)


# -----------------------------
# Duplicate Removal
# -----------------------------

duplicates = df.duplicated().sum()

print("\nDuplicate Records:", duplicates)

df = df.drop_duplicates()

print("Shape After Removing Duplicates:", df.shape)


# -----------------------------
# Date Conversion
# -----------------------------

df["Last_Access_Date"] = pd.to_datetime(
    df["Last_Access_Date"]
)


# -----------------------------
# Feature Encoding
# -----------------------------

label_encoder = LabelEncoder()

df["Category_Encoded"] = label_encoder.fit_transform(
    df["Module_Category"]
)

df["Skill_Encoded"] = label_encoder.fit_transform(
    df["Skill_Name"]
)

df["Completion_Encoded"] = label_encoder.fit_transform(
    df["Completion_Status"]
)


# -----------------------------
# Data Normalization
# -----------------------------

scaler = MinMaxScaler()

df["Time_Spent_Normalized"] = scaler.fit_transform(
    df[["Time_Spent_Minutes"]]
)

df["Rating_Normalized"] = scaler.fit_transform(
    df[["Rating"]]
)


# -----------------------------
# User-Module Interaction Matrix
# -----------------------------

interaction_matrix = df.pivot_table(
    index="User_ID",
    columns="Module_ID",
    values="Rating",
    fill_value=0
)

print("\nInteraction Matrix Shape:")
print(interaction_matrix.shape)


# -----------------------------
# Save Processed Data
# -----------------------------

df.to_csv(
    "dataset/processed_dataset.csv",
    index=False
)

interaction_matrix.to_csv(
    "dataset/user_module_matrix.csv"
)

print("\nProcessed dataset saved.")
print("Interaction matrix saved.")