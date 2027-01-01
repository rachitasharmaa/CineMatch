
import pandas as pd
from pathlib import Path
from sklearn.feature_extraction.text import CountVectorizer

# Locate the processed dataset
DATA_DIR = Path(__file__).resolve().parent / "data"

# Load the processed movie dataset
movies = pd.read_csv(DATA_DIR / "processed_movies.csv")

movies["tags"] = movies["tags"].fillna("")

# Create the CountVectorizer
cv = CountVectorizer(
    max_features=5000,
    stop_words="english"
)

# Convert movie tags into numerical vectors
vectors = cv.fit_transform(movies["tags"])

# Display the vector dimensions
print("Movie dataset shape:", movies.shape)
print("Vector shape:", vectors.shape)

# Display sample vocabulary
print("\nSample vocabulary:")
print(cv.get_feature_names_out()[:30])

print("\nText vectorization completed successfully!")

from sklearn.metrics.pairwise import cosine_similarity

# Function to recommend similar movies
def recommend(movie_title, top_n=5):

    # Find the selected movie
    matches = movies[
        movies["title"].str.lower() == movie_title.lower().strip()
    ]

    # Handle movies that are not in the dataset
    if matches.empty:
        print("Movie not found in the dataset.")
        return []

    # Get the selected movie's index
    movie_index = matches.index[0]

    # Calculate similarity with all movies
    scores = cosine_similarity(
        vectors[movie_index], vectors
    ).flatten()

    # Sort movies by similarity score
    ranked_movies = sorted(
        enumerate(scores),
        key=lambda item: item[1],
        reverse=True
    )

    recommendations = []

    for index, score in ranked_movies:

        # Do not recommend the selected movie itself
        if index == movie_index:
            continue

        recommendations.append({
            "id": movies.iloc[index]["id"],
            "title": movies.iloc[index]["title"],
            "similarity": float(score)
        })

        if len(recommendations) == top_n:
            break

    return recommendations


# Test our recommendation system
if __name__ == "__main__":

    selected_movie = input("\nEnter a movie name: ")

    results = recommend(selected_movie)

    print(f"\nRecommendations for {selected_movie}:")

    for number, movie in enumerate(results, start=1):
        print(
            f"{number}. {movie['title']} "
            f"| Similarity: {movie['similarity']:.4f}"
        )
