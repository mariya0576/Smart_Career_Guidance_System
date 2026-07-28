import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
import pickle
import os

# Get project root folder
current_dir = os.path.dirname(os.path.abspath(__file__))

# Dataset path
csv_path = os.path.join(current_dir, "..", "data", "career_dataset.csv")

# Read dataset
df = pd.read_csv(csv_path)

# Combine skills and interests
df["combined"] = df["skills"] + " " + df["interests"]

# Features and target
X = df["combined"]
y = df["career"]

# Convert text to numbers
vectorizer = TfidfVectorizer()
X_vectorized = vectorizer.fit_transform(X)

# Train model
model = RandomForestClassifier(random_state=42)
model.fit(X_vectorized, y)

# Save model inside models folder
model_path = os.path.join(current_dir, "career_model.pkl")
vectorizer_path = os.path.join(current_dir, "vectorizer.pkl")

with open(model_path, "wb") as file:
    pickle.dump(model, file)

with open(vectorizer_path, "wb") as file:
    pickle.dump(vectorizer, file)

print("Model trained successfully!")