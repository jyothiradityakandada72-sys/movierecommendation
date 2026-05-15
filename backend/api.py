from fastapi import FastAPI
from recommender import recommend_by_genre

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Movie Recommender API running"}

@app.get("/recommend")
def get_recommendations(genre: str):
    return {
        "genre": genre,
        "recommendations": recommend_by_genre(genre)
    }