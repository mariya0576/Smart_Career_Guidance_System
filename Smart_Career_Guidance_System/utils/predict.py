import pickle
import os

current_dir = os.path.dirname(os.path.abspath(__file__))

model_path = os.path.join(current_dir, "..", "models", "career_model.pkl")
vectorizer_path = os.path.join(current_dir, "..", "models", "vectorizer.pkl")

with open(model_path, "rb") as file:
    model = pickle.load(file)

with open(vectorizer_path, "rb") as file:
    vectorizer = pickle.load(file)


def predict_career(skills, interests):

    user_input = skills + " " + interests

    vectorized_input = vectorizer.transform([user_input])

    prediction = model.predict(vectorized_input)

    probabilities = model.predict_proba(vectorized_input)

    confidence = max(probabilities[0]) * 100

    return prediction[0], round(confidence, 2)