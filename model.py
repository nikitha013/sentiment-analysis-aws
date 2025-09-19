# model.py
import joblib
import os

BASE_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.join(BASE_DIR, "model", "sentiment_model.pkl")
VECT_PATH = os.path.join(BASE_DIR, "model", "vectorizer.pkl")

# Load at import time so predictions are fast
model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VECT_PATH)

def predict_sentiment(text: str) -> str:
    X = vectorizer.transform([text])
    return model.predict(X)[0]

