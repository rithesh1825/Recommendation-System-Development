# Recommendation System Development & User Behavior Analytics

## Overview

This project focuses on building a recommendation system for an online learning platform using user behavior data. The system analyzes learning activities and generates personalized recommendations using both Content-Based Filtering and Collaborative Filtering techniques.

## Objectives

* Analyze user learning behavior
* Identify popular learning modules
* Find similar users based on activity patterns
* Recommend personalized learning content
* Compare recommendation approaches
* Evaluate recommendation performance

## Dataset Features

* User_ID
* Module_ID
* Module_Name
* Module_Category
* Skill_Name
* Module_Description
* Time_Spent_Minutes
* Completion_Status
* Rating
* Last_Access_Date

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn
* Jupyter Notebook

## Project Structure

```text
Recommendation-System-Development/

├── recommendation_system.ipynb
├── dataset.csv
├── README.md
├── REPORT.md
├── requirements.txt

├── src/
│   ├── data_generation.py
│   ├── data_preprocessing.py
│   ├── eda.py
│   ├── content_based.py
│   ├── collaborative_filtering.py
│   └── evaluation.py

└── visualizations/
    ├── top_accessed_modules.png
    ├── user_activity_distribution.png
    ├── skill_cooccurrence_heatmap.png
    ├── top_recommendations.png
    └── model_comparison.png
```

## Recommendation Models

### Content-Based Filtering

Recommends modules based on module category, skill name, and module descriptions using TF-IDF and cosine similarity.

### Collaborative Filtering

Identifies similar users using interaction history and ratings to generate personalized recommendations.

## Evaluation Metrics

* Precision@K
* Recall@K
* Recommendation Accuracy
* Similarity Scores

## Visualizations

* Top Accessed Learning Modules
* User Activity Distribution
* Skill Co-occurrence Heatmap
* Top Recommended Modules
* Recommendation Model Comparison

## Key Outcomes

* Built personalized recommendation models
* Analyzed user engagement patterns
* Identified similar learner groups
* Compared recommendation techniques
* Generated actionable business insights

## Author

AI/ML Developer Internship Assessment Project
