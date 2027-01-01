
from recommender import recommend

# Movies from different genres
test_movies = [
    "Interstellar",
    "Titanic",
    "The Dark Knight",
    "The Conjuring",
    "The Notebook",
    "Toy Story",
    "2012",
    "avatar",
    "  Avatar  ",
    "InvalidMovie123"
]

for title in test_movies:

    print("\n" + "=" * 60)
    print(f"Testing: {title}")
    print("=" * 60)

    results = recommend(title)

    if not results:
        print("No recommendations found.")
        continue

    for number, movie in enumerate(results, start=1):
        print(
            f"{number}. {movie['title']} "
            f"| Similarity: {movie['similarity']:.4f}"
        )

    # Verify that five movies are returned
    assert len(results) == 5

    # Verify that scores are in descending order
    scores = [movie["similarity"] for movie in results]

    assert scores == sorted(scores, reverse=True)

    # Verify that the selected movie is not recommended
    assert all(
        movie["title"].lower() != title.lower().strip()
        for movie in results
    )

    print("Basic checks passed.")

# Test invalid movie handling
assert recommend("InvalidMovie123") == []

print("\nAll automated checks passed!")
