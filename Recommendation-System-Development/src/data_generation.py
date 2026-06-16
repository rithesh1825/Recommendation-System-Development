import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Reproducibility
random.seed(42)
np.random.seed(42)

# -----------------------------
# Users
# -----------------------------
users = [f"U{str(i).zfill(3)}" for i in range(1, 101)]

# -----------------------------
# Learning Modules
# -----------------------------
modules = [
    ("M001", "Python Fundamentals", "Data Science", "Python"),
    ("M002", "Advanced Python", "Data Science", "Python"),
    ("M003", "SQL for Analytics", "Data Science", "SQL"),
    ("M004", "Machine Learning Basics", "Machine Learning", "Machine Learning"),
    ("M005", "Deep Learning Essentials", "Artificial Intelligence", "Deep Learning"),
    ("M006", "AWS Cloud Practitioner", "Cloud Computing", "AWS"),
    ("M007", "Docker Fundamentals", "DevOps", "Docker"),
    ("M008", "Kubernetes Essentials", "DevOps", "Kubernetes"),
    ("M009", "Cyber Security Basics", "Cyber Security", "Cyber Security"),
    ("M010", "React Development", "Web Development", "React"),
    ("M011", "JavaScript Essentials", "Web Development", "JavaScript"),
    ("M012", "Data Visualization", "Data Science", "Data Analysis"),
    ("M013", "Statistics for Data Science", "Data Science", "Data Analysis"),
    ("M014", "Natural Language Processing", "Artificial Intelligence", "Python"),
    ("M015", "Computer Vision", "Artificial Intelligence", "Deep Learning"),
    ("M016", "Azure Fundamentals", "Cloud Computing", "AWS"),
    ("M017", "Linux Administration", "DevOps", "Docker"),
    ("M018", "Network Security", "Cyber Security", "Cyber Security"),
    ("M019", "Ethical Hacking", "Cyber Security", "Cyber Security"),
    ("M020", "Frontend Development", "Web Development", "JavaScript"),
    ("M021", "Backend APIs", "Web Development", "Python"),
    ("M022", "Android Development", "Mobile Development", "Android"),
    ("M023", "Data Engineering", "Data Science", "SQL"),
    ("M024", "MLOps Fundamentals", "Machine Learning", "Docker"),
    ("M025", "Recommender Systems", "Machine Learning", "Machine Learning"),
    ("M026", "Prompt Engineering", "Artificial Intelligence", "Python"),
    ("M027", "Cloud Security", "Cloud Computing", "AWS"),
    ("M028", "CI/CD Pipelines", "DevOps", "Kubernetes"),
    ("M029", "Advanced SQL", "Data Science", "SQL"),
    ("M030", "Generative AI", "Artificial Intelligence", "Deep Learning")
]

# -----------------------------
# Module Descriptions
# -----------------------------
descriptions = {
    "Python": "Learn Python programming and automation.",
    "SQL": "Database querying and data management.",
    "Machine Learning": "Supervised and unsupervised learning techniques.",
    "Deep Learning": "Neural networks and AI applications.",
    "AWS": "Cloud computing concepts and services.",
    "Docker": "Containerization and deployment.",
    "Kubernetes": "Container orchestration and scaling.",
    "Cyber Security": "Security principles and risk management.",
    "React": "Frontend application development.",
    "JavaScript": "Modern web development.",
    "Android": "Mobile application development.",
    "Data Analysis": "Data exploration and visualization."
}

# -----------------------------
# Generate User Interests
# -----------------------------
user_interests = {}

skills = list(descriptions.keys())

for user in users:
    user_interests[user] = random.sample(skills, k=3)

# -----------------------------
# Generate Interactions
# -----------------------------
records = []

today = datetime.today()

for user in users:

    interested_skills = user_interests[user]

    num_interactions = random.randint(8, 20)

    selected_modules = random.sample(modules, num_interactions)

    for module in selected_modules:

        module_id = module[0]
        module_name = module[1]
        category = module[2]
        skill = module[3]

        # Ratings influenced by user interests
        if skill in interested_skills:
            rating = random.randint(4, 5)
            time_spent = random.randint(120, 300)
            completion = np.random.choice(
                ["Completed", "In Progress"],
                p=[0.85, 0.15]
            )
        else:
            rating = random.randint(2, 5)
            time_spent = random.randint(20, 180)
            completion = np.random.choice(
                ["Completed", "In Progress"],
                p=[0.60, 0.40]
            )

        last_access = today - timedelta(
            days=random.randint(1, 365)
        )

        records.append({
            "User_ID": user,
            "Module_ID": module_id,
            "Module_Name": module_name,
            "Module_Category": category,
            "Skill_Name": skill,
            "Module_Description": descriptions[skill],
            "Time_Spent_Minutes": time_spent,
            "Completion_Status": completion,
            "Rating": rating,
            "Last_Access_Date": last_access.strftime("%Y-%m-%d")
        })

# -----------------------------
# Create DataFrame
# -----------------------------
df = pd.DataFrame(records)

print("Dataset Shape:", df.shape)
print("Unique Users:", df["User_ID"].nunique())
print("Unique Modules:", df["Module_ID"].nunique())

# -----------------------------
# Save Dataset
# -----------------------------
df.to_csv("dataset/dataset.csv", index=False)

print("\nDataset saved successfully.")