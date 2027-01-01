
from recommender import recommend as baseline
from improved_recommender import recommend as improved
from improved_recommender import movies, genre_map

test_movies = [
    "10 Things I Hate About You",
    "Interstellar",
    "Titanic",
    "The Dark Knight",
    "The Conjuring",
    "The Notebook",
    "Toy Story",
    "2012",
    "Avatar",
    "13 Going on 30"
]


# Measure average genre overlap
def evaluate_genres(title, recommendations):

    matches = movies[
        movies["title"].str.lower() == title.lower()
    ]

    if matches.empty or not recommendations:
        return 0.0

    movie_id = matches.iloc[0]["id"]
    selected_genres = genre_map.get(movie_id, set())

    scores = []

    for movie in recommendations:

        genres = genre_map.get(movie["id"], set())

        intersection = selected_genres & genres
        union = selected_genres | genres

        score = (
            len(intersection) / len(union)
            if union else 0
        )

        scores.append(score)

    return sum(scores) / len(scores)


baseline_total = 0
improved_total = 0

for title in test_movies:

    print("\n" + "=" * 65)
    print("MOVIE:", title)
    print("=" * 65)

    old_results = baseline(title)
    new_results = improved(title)

    print("\nBASELINE MODEL:")

    for movie in old_results:
        print("-", movie["title"])

    print("\nIMPROVED MODEL:")

    for movie in new_results:
        print("-", movie["title"])

    old_score = evaluate_genres(title, old_results)
    new_score = evaluate_genres(title, new_results)

    baseline_total += old_score
    improved_total += new_score

    print(f"\nBaseline genre overlap: {old_score:.4f}")
    print(f"Improved genre overlap: {new_score:.4f}")


print("\n" + "=" * 65)
print("FINAL EVALUATION RESULTS")
print("=" * 65)

print(
    f"Baseline average genre overlap: "
    f"{baseline_total / len(test_movies):.4f}"
)

print(
    f"Improved average genre overlap: "
    f"{improved_total / len(test_movies):.4f}"
)
