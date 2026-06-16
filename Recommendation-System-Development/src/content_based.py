import pandas as pd
import numpy as np

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------------
# Load Dataset
# -------------------------------------

df = pd.read_csv("dataset/processed_dataset.csv")

# -------------------------------------
# Create Content Features
# -------------------------------------

df["Content_Features"] = (
    df["Module_Category"].astype(str)
    + " "
    + df["Skill_Name"].astype(str)
    + " "
    + df["Module_Description"].astype(str)
)

# -------------------------------------
# Remove Duplicate Modules
# -------------------------------------

modules_df = df[
    [
        "Module_ID",
        "Module_Name",
        "Content_Features"
    ]
].drop_duplicates()

# -------------------------------------
# TF-IDF Matrix
# -------------------------------------

tfidf = TfidfVectorizer(stop_words="english")

tfidf_matrix = tfidf.fit_transform(
    modules_df["Content_Features"]
)

# -------------------------------------
# Similarity Matrix
# -------------------------------------

similarity_matrix = cosine_similarity(
    tfidf_matrix
)

# -------------------------------------
# Recommendation Function
# -------------------------------------

def recommend_similar_modules(module_name, top_n=10):

    if module_name not in modules_df["Module_Name"].values:
        print("Module not found")
        return None

    module_index = modules_df[
        modules_df["Module_Name"] == module_name
    ].index[0]

    similarity_scores = list(
        enumerate(
            similarity_matrix[module_index]
        )
    )

    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    recommendations = similarity_scores[1:top_n+1]

    results = []

    for idx, score in recommendations:

        results.append({
            "Module_Name":
            modules_df.iloc[idx]["Module_Name"],

            "Similarity_Score":
            round(score, 4)
        })

    return pd.DataFrame(results)

# -------------------------------------
# Example Recommendation
# -------------------------------------

selected_module = "Machine Learning Basics"

recommendations = recommend_similar_modules(
    selected_module,
    top_n=10
)

print("\nSelected Module:")
print(selected_module)

print("\nTop 10 Recommendations:")
print(recommendations)

# -------------------------------------
# Save Recommendations
# -------------------------------------

recommendations.to_csv(
    "dataset/content_based_recommendations.csv",
    index=False
)

# -------------------------------------
# Visualization 4
# Top Recommended Modules
# -------------------------------------

plt.figure(figsize=(12,6))

sns.barplot(
    data=recommendations,
    x="Similarity_Score",
    y="Module_Name"
)

plt.title(
    f"Top Recommendations for {selected_module}"
)

plt.xlabel("Similarity Score")
plt.ylabel("Module")

plt.tight_layout()

plt.savefig(
    "visualizations/top_recommendations.png"
)

plt.show()

print("\nContent-Based Model Completed")