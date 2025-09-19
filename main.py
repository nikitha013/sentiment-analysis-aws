from fastapi import FastAPI
from pydantic import BaseModel
from preprocess import clean_text
from model import predict_sentiment

app = FastAPI()

class Review(BaseModel):
    text: str

@app.get("/")
def home():
    return {"message": "Sentiment Analysis API is running!"}

@app.post("/predict")
def predict(review: Review):
    cleaned_text = clean_text(review.text)
    sentiment = predict_sentiment(cleaned_text)
    return {"sentiment": sentiment}
