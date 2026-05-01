from fastapi import FastAPI
from pydantic import BaseModel
import random

app = FastAPI()

# Movie recommendations based on mood and genre
movies_by_mood = {
    "happy": ["The Secret Life of Walter Mitty", "Paddington 2", "Zindagi Na Milegi Dobara"],
    "sad": ["The Pursuit of Happyness", "Grave of the Fireflies", "Blue Valentine"],
    "romantic": ["The Notebook", "Before Sunrise", "Yeh Jawaani Hai Deewani"],
    "comedy": ["Superbad", "Andaz Apna Apna", "The Hangover"],
    "thriller": ["Gone Girl", "Drishyam", "Prisoners"]
}

movies_by_genre = {
    "action": ["Mad Max: Fury Road", "Die Hard", "The Dark Knight"],
    "horror": ["The Conjuring", "A Quiet Place", "It"],
    "romance": ["Titanic", "The Fault in Our Stars", "Pride and Prejudice"],
}

class UserPreferences(BaseModel):
    mood: str
    genre: str

@app.get("/")
def home():
    return {"message": "Movie Recommender Chatbot API is live!"}

@app.post("/recommend")
def recommend_movie(data: UserPreferences):
    mood = data.mood.lower()
    genre = data.genre.lower()

    recommendations = []

    # Recommend based on mood
    if mood in movies_by_mood:
        recommendations += movies_by_mood[mood]
    else:
        recommendations.append("Mood not recognized.")

    # Recommend based on genre
    if genre in movies_by_genre:
        recommendations += movies_by_genre[genre]
    else:
        recommendations.append("Genre not recognized.")

    return {"recommendation": random.choice(recommendations)}