import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

movies = pd.DataFrame({
    "title": [
        "Iron Man", "Thor", "Avengers", "Doctor Strange",
        "Captain America", "Black Panther", "Batman", "Superman"
    ],
    "genre": [
        "action sci-fi superhero",
        "action mythology superhero",
        "action superhero team",
        "fantasy magic superhero",
        "action war hero",
        "action africa king superhero",
        "dark action detective",
        "action alien superhero"
    ]
})

tfidf = TfidfVectorizer(stop_words="english")
tfidf_matrix = tfidf.fit_transform(movies["genre"])
similarity = cosine_similarity(tfidf_matrix)

def recommend_by_genre(genre):
    genre = genre.lower()

    scores = {}

    for i, row in movies.iterrows():
        if genre in row["genre"]:
            scores[row["title"]] = 1

    # fallback: if no exact match, use similarity
    if not scores:
        for i, row in movies.iterrows():
            if genre in row["genre"]:
                scores[row["title"]] = 1

    return list(scores.keys())[:5]