
import pandas as pd
import numpy as np
import json

from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DATA_DIR = Path(__file__).resolve().parent / "data"

# Model configuration
TEXT_WEIGHT = 0.85
GENRE_WEIGHT = 0.15

# Load processed dataset
movies = pd.read_csv(DATA_DIR / "processed_movies.csv")
movies["tags"] = movies["tags"].fillna("")

# Load original genres
original = pd.read_csv(DATA_DIR / "tmdb_5000_movies.csv")

genre_map = {
    row["id"]: {
        genre["name"]
        for genre in json.loads(row["genres"])
    }
    for _, row in original.iterrows()
}

movie_genres = [
    genre_map.get(movie_id, set())
    for movie_id in movies["id"]
]

# TF-IDF vectorization
tfidf = TfidfVectorizer(
    max_features=10000,
    stop_words="english",
    sublinear_tf=True
)

vectors = tfidf.fit_transform(movies["tags"])

print("Improved model loaded successfully!")
print(f"Vector shape: {vectors.shape}")
print(
    f"Active model: {TEXT_WEIGHT:.0%} text "
    f"+ {GENRE_WEIGHT:.0%} genre"
)


def recommend(movie_title, top_n=5):

    matches = movies[
        movies["title"].str.lower()
        == movie_title.lower().strip()
    ]

    if matches.empty or top_n <= 0:
        return []

    movie_index = matches.index[0]

    # Calculate cosine similarity
    text_scores = cosine_similarity(
        vectors[movie_index], vectors
    ).flatten()

    # Calculate Jaccard genre similarity
    selected_genres = movie_genres[movie_index]

    genre_scores = []

    for genres in movie_genres:

        intersection = selected_genres & genres
        union = selected_genres | genres

        score = (
            len(intersection) / len(union)
            if union else 0
        )

        genre_scores.append(score)

    genre_scores = np.array(genre_scores)

    # Combine both similarity scores
    final_scores = (
        TEXT_WEIGHT * text_scores
        + GENRE_WEIGHT * genre_scores
    )

    # Rank movies
    ranked = np.argsort(-final_scores)

    recommendations = []

    for index in ranked:

        if index == movie_index:
            continue

        recommendations.append({
            "id": int(movies.iloc[index]["id"]),
            "title": movies.iloc[index]["title"],
            "similarity": float(final_scores[index])
        })

        if len(recommendations) == top_n:
            break

    return recommendations


if __name__ == "__main__":

    title = input("Enter a movie name: ")

    results = recommend(title)

    if not results:
        print("Movie not found or no recommendations available.")

    else:
        print(f"\nRecommendations for {title}:")

        for number, movie in enumerate(results, 1):
            print(
                f"{number}. {movie['title']} "
                f"| Score: {movie['similarity']:.4f}"
            )
