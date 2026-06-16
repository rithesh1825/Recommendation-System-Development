import pandas as pd
import numpy as np

from sklearn.metrics.pairwise import cosine_similarity

import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------------
# Load Data
# ----------------------------------

df = pd.read_csv(
    "dataset/processed_dataset.csv"
)

# ----------------------------------
# User-Module Matrix
# ----------------------------------

interaction_matrix = pd.pivot_table(
    df,
    index="User_ID",
    columns="Module_ID",
    values="Rating",
    fill_value=0
)

print("Interaction Matrix Shape:")
print(interaction_matrix.shape)

# ----------------------------------
# User Similarity Matrix
# ----------------------------------

user_similarity = cosine_similarity(
    interaction_matrix
)

user_similarity_df = pd.DataFrame(
    user_similarity,
    index=interaction_matrix.index,
    columns=interaction_matrix.index
)

# ----------------------------------
# Similar Users Function
# ----------------------------------

def get_similar_users(user_id, top_n=5):

    similarities = user_similarity_df[user_id]

    similarities = similarities.sort_values(
        ascending=False
    )

    return similarities.iloc[1:top_n+1]

# ----------------------------------
# Example
# ----------------------------------

selected_user = "U001"

similar_users = get_similar_users(
    selected_user
)

print("\nMost Similar Users")

print(similar_users)

# ----------------------------------
# Q2 Answer
# Similar Users
# ----------------------------------

similar_users.to_csv(
    "dataset/similar_users.csv"
)

# ----------------------------------
# Recommendation Function
# ----------------------------------

def recommend_modules(user_id, top_n=10):

    user_ratings = interaction_matrix.loc[user_id]

    watched_modules = set(
        user_ratings[user_ratings > 0].index
    )

    similar_users = get_similar_users(
        user_id,
        top_n=5
    )

    recommendation_scores = {}

    for sim_user in similar_users.index:

        sim_user_ratings = interaction_matrix.loc[
            sim_user
        ]

        for module, rating in sim_user_ratings.items():

            if (
                module not in watched_modules
                and rating > 3
            ):

                recommendation_scores[module] = (
                    recommendation_scores.get(
                        module,
                        0
                    )
                    + rating
                )

    recommendations = sorted(
        recommendation_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    recommendations = recommendations[:top_n]

    result = pd.DataFrame(
        recommendations,
        columns=[
            "Module_ID",
            "Recommendation_Score"
        ]
    )

    return result

# ----------------------------------
# Generate Recommendations
# ----------------------------------

recommended_modules = recommend_modules(
    selected_user
)

print("\nRecommended Modules")

print(recommended_modules)

# ----------------------------------
# Save Recommendations
# ----------------------------------

recommended_modules.to_csv(
    "dataset/collaborative_recommendations.csv",
    index=False
)

# ----------------------------------
# Engagement Analysis
# ----------------------------------

avg_time_spent = df[
    "Time_Spent_Minutes"
].mean()

completion_rate = (
    df["Completion_Status"]
    .eq("Completed")
    .mean()
    * 100
)

engagement_summary = pd.DataFrame({
    "Metric": [
        "Average Time Spent",
        "Completion Rate"
    ],
    "Value": [
        round(avg_time_spent,2),
        round(completion_rate,2)
    ]
})

engagement_summary.to_csv(
    "dataset/engagement_summary.csv",
    index=False
)

print("\nEngagement Summary")
print(engagement_summary)

# ----------------------------------
# Similar User Heatmap
# ----------------------------------

plt.figure(figsize=(10,8))

sns.heatmap(
    user_similarity_df.iloc[:20,:20],
    cmap="Blues"
)

plt.title(
    "User Similarity Heatmap"
)

plt.tight_layout()

plt.savefig(
    "visualizations/user_similarity_heatmap.png"
)

plt.show()

print("\nCollaborative Filtering Completed")