
import pandas as pd
from pathlib import Path

# Locate the data folder
DATA_DIR = Path(__file__).resolve().parent / "data"

# Load both datasets
movies = pd.read_csv(DATA_DIR / "tmdb_5000_movies.csv")
credits = pd.read_csv(DATA_DIR / "tmdb_5000_credits.csv")

# Display dataset dimensions
print("Movies dataset shape:", movies.shape)
print("Credits dataset shape:", credits.shape)

# Display column names
print("\nMovies columns:")
print(movies.columns.tolist())

print("\nCredits columns:")
print(credits.columns.tolist())

# Display the first five movies
print("\nFirst five movies:")
print(movies[["id", "title"]].head())
# Merge movies and credits using movie ID
movies = movies.merge(
    credits[["movie_id", "cast", "crew"]],
    left_on="id",
    right_on="movie_id",
    how="inner",
    validate="one_to_one"
)

print("\nMerged dataset shape:", movies.shape)

# Select relevant features
movies = movies[
    [
        "id",
        "title",
        "overview",
        "genres",
        "keywords",
        "cast",
        "crew"
    ]
].copy()

print("\nSelected features:")
print(movies.columns.tolist())

# Check missing values
print("\nMissing values:")
print(movies.isnull().sum())

# Check duplicate rows
print("\nDuplicate rows:")
print(movies.duplicated().sum())
# Handle missing movie descriptions
movies["overview"] = movies["overview"].fillna("")

# Remove duplicate rows, if any
movies = movies.drop_duplicates()

# Reset the row index
movies = movies.reset_index(drop=True)

# Verify the cleaned dataset
print("\nMissing values after cleaning:")
print(movies.isnull().sum())

print("\nCleaned dataset shape:", movies.shape)
# Inspect the features of the first movie
print("\nMovie:", movies.iloc[0]["title"])

for column in ["overview", "genres", "keywords", "cast", "crew"]:
    print(f"\n{column.upper()}:")
    print(str(movies.iloc[0][column])[:500])
    import json

# Extract names from genres and keywords
def extract_names(text):
    items = json.loads(text)
    return [item["name"] for item in items]


# Extract the first three cast members
def extract_cast(text):
    items = json.loads(text)
    return [item["name"] for item in items[:3]]


# Extract the director
def extract_director(text):
    items = json.loads(text)
    return [
        item["name"]
        for item in items
        if item["job"] == "Director"
    ]


# Apply the functions to our dataset
movies["genres"] = movies["genres"].apply(extract_names)

movies["keywords"] = movies["keywords"].apply(extract_names)

movies["cast"] = movies["cast"].apply(extract_cast)

movies["crew"] = movies["crew"].apply(extract_director)

# Rename crew column to director
movies = movies.rename(columns={"crew": "director"})

# Verify extracted features
print("\nExtracted features for Avatar:")

for column in ["genres", "keywords", "cast", "director"]:
    print(f"\n{column.upper()}:")
    print(movies.iloc[0][column])
    # Convert movie descriptions into lists of words
movies["overview"] = movies["overview"].apply(
    lambda text: text.split()
)

# Remove spaces within names and multi-word features
for column in ["genres", "keywords", "cast", "director"]:
    movies[column] = movies[column].apply(
        lambda items: [item.replace(" ", "") for item in items]
    )

# Combine all features into a single tags column
movies["tags"] = (
    movies["overview"]
    + movies["genres"]
    + movies["keywords"]
    + movies["cast"]
    + movies["director"]
)

# Convert lists into lowercase text
movies["tags"] = movies["tags"].apply(
    lambda items: " ".join(items).lower()
)

# Create the final dataset
final_movies = movies[["id", "title", "tags"]].copy()

# Display the results
print("\nFinal dataset shape:", final_movies.shape)

print("\nFinal dataset:")
print(final_movies.head())

print("\nAvatar tags:")
print(final_movies.iloc[0]["tags"])

# Save the processed dataset
final_movies.to_csv(
    DATA_DIR / "processed_movies.csv",
    index=False
)

print("\nProcessed dataset saved successfully!")