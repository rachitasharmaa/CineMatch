
# 🎀 CineMatch

### Your next favourite movie awaits.

CineMatch is a content-based movie recommendation system
that recommends movies based on textual similarity and
genre alignment.

Built using Python, Natural Language Processing,
scikit-learn and Streamlit, CineMatch combines machine
learning techniques with an interactive user interface.

## Live Deployment

CineMatch is deployed using Streamlit Community Cloud.

- Live application: https://cinematch-rachita.streamlit.app
- Hosting platform: Streamlit Community Cloud
- Python version: 3.14
- Dataset preparation: Automated using KaggleHub
- API credentials: Secured using Streamlit Secrets
- Deployment status: Successfully deployed and functionally tested
- Access: Private pending data usage permissions


## Features

- Searchable catalogue of 4,803 movies
- Top five personalised-to-selection movie recommendations
- TF-IDF text vectorization
- Cosine similarity for textual matching
- Jaccard similarity for genre matching
- Real-time movie metadata through the OMDb API
- Movie posters, IMDb ratings, genres and descriptions
- API response caching
- Secure API credential management
- Custom baby-pink user interface
- Comparative model evaluation

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data preprocessing |
| NumPy | Numerical operations |
| Scikit-learn | Text vectorization and similarity |
| Streamlit | Web application |
| Requests | REST API integration |
| OMDb API | Movie posters and metadata |
| HTML and CSS | Interface customization |
| Git and GitHub | Version control |

## Dataset

The project uses the TMDB 5000 Movie Dataset.

- Total movies: 4,803
- Text vocabulary: 10,000 features
- Features used: movie overview, genres, keywords,
  top three cast members and directors

Dataset source:
https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata

## System Architecture

```mermaid
flowchart TD
    A[TMDB Movie Dataset] --> B[Data Preprocessing]
    B --> C[Feature Engineering]
    C --> D[TF-IDF Vectorization]
    C --> E[Genre Extraction]
    D --> F[Cosine Similarity]
    E --> G[Jaccard Similarity]
    F --> H[Weighted Similarity Score]
    G --> H
    H --> I[Top 5 Recommendations]
    I --> J[OMDb API]
    J --> K[Streamlit Interface]
```

## Recommendation Methodology

### 1. Data Preprocessing

- Merge movie and credits datasets
- Handle missing values
- Check for duplicate records
- Parse JSON metadata
- Extract relevant movie features
- Normalize and combine features into textual tags

### 2. Feature Engineering

Movie overviews, genres, keywords, cast members
and directors are combined into a single textual
representation for each movie.

### 3. TF-IDF Vectorization

Term Frequency-Inverse Document Frequency converts
movie tags into numerical feature vectors while
reducing the influence of frequently occurring words.

### 4. Cosine Similarity

Measures the similarity between movie feature vectors.

### 5. Jaccard Similarity

Measures the overlap between the genre sets of
two movies.

### 6. Weighted Recommendation Score

The final recommendation score combines:

- 85% TF-IDF cosine similarity
- 15% Jaccard genre similarity

Final Score = 0.85 × Cosine Similarity
            + 0.15 × Jaccard Similarity

Movies are ranked by their final scores, and the
five highest-ranked movies, excluding the selected
movie, are recommended.

## Model Evaluation

Three configurations were evaluated using ten
selected movies across different genres.

| Model | Average Genre Overlap |
|---|---:|
| CountVectorizer + Cosine Similarity | 62.03% |
| TF-IDF + 30% Genre Weighting | 98.00% |
| TF-IDF + 15% Genre Weighting | 86.53% |

The final model achieved a 24.50 percentage-point
improvement in average genre overlap over the baseline.

Although the 70:30 configuration achieved higher
genre overlap, the 85:15 configuration was selected
because qualitative inspection indicated a better
balance between thematic relevance and genre matching.

These results represent genre alignment on a small
development evaluation set, not prediction accuracy
or independently validated user satisfaction.

## Project Structure

```text
CineMatch/
├── .streamlit/
│   └── config.toml
├── data/
│   ├── tmdb_5000_movies.csv
│   ├── tmdb_5000_credits.csv
│   └── processed_movies.csv
├── app.py
├── preprocessing.py
├── recommender.py
├── improved_recommender.py
├── compare_models.py
├── movie_api.py
├── test_api.py
├── test_recommender.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository and navigate to the project folder.

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Download the original dataset from the linked Kaggle
page and place both CSV files inside the data folder.

Generate the processed dataset:

```bash
python preprocessing.py
```

## API Configuration

Obtain an OMDb API key from:

https://www.omdbapi.com/apikey.aspx

Create a local file named:

.streamlit/secrets.toml

Add the following configuration:

```toml
OMDB_API_KEY = "your_api_key"
```

Never commit or publicly share this file.

## Run the Application

```bash
python -m streamlit run app.py
```

## Testing and Evaluation

Run the baseline functionality tests:

```bash
python test_recommender.py
```

Compare the recommendation models:

```bash
python compare_models.py
```

Test the OMDb API connection:

```bash
python -m streamlit run test_api.py
```

## Limitations

- Limited to movies available in the original dataset.
- Does not learn individual user preferences.
- Does not use collaborative filtering.
- Movie metadata depends on external API availability.
- Title-based API matching can produce incorrect matches.
- Genre overlap does not fully measure recommendation quality.
- Evaluation is limited to ten selected movies.

## Future Improvements

- Expand the movie catalogue
- Add user accounts and watchlists
- Introduce collaborative filtering
- Explore semantic embeddings
- Improve movie identifier matching
- Conduct larger independent relevance evaluations
- Introduce personalised recommendations

## Acknowledgements

- TMDB 5000 Movie Dataset
- OMDb API
- Scikit-learn
- Streamlit

---

Made for movie lovers ♡
## Data Attribution

Movie dataset sourced from The Movie Database (TMDB).

This product uses TMDB data but is not endorsed
or certified by TMDB.

Additional movie metadata is provided by OMDb API.

OMDb content is licensed under CC BY-NC 4.0.

CineMatch is a non-commercial educational project
developed for learning and portfolio demonstration.