import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ------------------------------------
# Load Processed Dataset
# ------------------------------------

df = pd.read_csv("dataset/processed_dataset.csv")

print("Dataset Shape:", df.shape)

# ------------------------------------
# Create Visualizations Folder
# ------------------------------------

import os

os.makedirs("visualizations", exist_ok=True)

# ------------------------------------
# Dataset Overview
# ------------------------------------

print("\nDataset Summary")
print("-" * 40)

print("Total Records :", len(df))
print("Unique Users :", df["User_ID"].nunique())
print("Unique Modules :", df["Module_ID"].nunique())
print("Unique Skills :", df["Skill_Name"].nunique())

# ------------------------------------
# Visualization 1
# Top Accessed Learning Modules
# ------------------------------------

top_modules = (
    df["Module_Name"]
    .value_counts()
    .head(10)
)

plt.figure(figsize=(12,6))

sns.barplot(
    x=top_modules.values,
    y=top_modules.index
)

plt.title("Top 10 Accessed Learning Modules")
plt.xlabel("Access Count")
plt.ylabel("Module Name")

plt.tight_layout()

plt.savefig(
    "visualizations/top_accessed_modules.png"
)

plt.show()

# ------------------------------------
# Q1 Answer
# ------------------------------------

print("\nTop Accessed Modules")

print(top_modules)

# ------------------------------------
# Visualization 2
# User Activity Distribution
# ------------------------------------

plt.figure(figsize=(10,6))

sns.histplot(
    df["Time_Spent_Minutes"],
    bins=25,
    kde=True
)

plt.title("User Activity Distribution")
plt.xlabel("Time Spent (Minutes)")
plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig(
    "visualizations/user_activity_distribution.png"
)

plt.show()

# ------------------------------------
# Completion Status Analysis
# ------------------------------------

print("\nCompletion Status")

print(
    df["Completion_Status"]
    .value_counts()
)

# ------------------------------------
# Rating Distribution
# ------------------------------------

plt.figure(figsize=(8,5))

sns.countplot(
    data=df,
    x="Rating"
)

plt.title("Rating Distribution")

plt.tight_layout()

plt.show()

# ------------------------------------
# Q4
# Skill Co-occurrence Analysis
# ------------------------------------

user_skill_matrix = pd.crosstab(
    df["User_ID"],
    df["Skill_Name"]
)

skill_corr = user_skill_matrix.corr()

# ------------------------------------
# Visualization 3
# Skill Co-occurrence Heatmap
# ------------------------------------

plt.figure(figsize=(12,8))

sns.heatmap(
    skill_corr,
    annot=True,
    cmap="Blues"
)

plt.title("Skill Co-occurrence Heatmap")

plt.tight_layout()

plt.savefig(
    "visualizations/skill_cooccurrence_heatmap.png"
)

plt.show()

# ------------------------------------
# Top Correlated Skills
# ------------------------------------

print("\nSkill Correlation Matrix")

print(skill_corr.round(2))

print("\nEDA Completed Successfully")