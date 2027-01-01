
import streamlit as st
import pandas as pd
from pathlib import Path
from setup_data import prepare_data

prepare_data()

from improved_recommender import movies, recommend
from movie_api import fetch_movie_details

# Page configuration
st.set_page_config(
    page_title="CineMatch",
    page_icon="🎀",
    layout="wide"
)

# Load original movie metadata
DATA_DIR = Path(__file__).resolve().parent / "data"

@st.cache_data
def load_metadata():
    data = pd.read_csv(DATA_DIR / "tmdb_5000_movies.csv")
    data["year"] = pd.to_datetime(
        data["release_date"], errors="coerce"
    ).dt.year
    return data.set_index("id")

metadata = load_metadata()

# Custom website styling
st.markdown("""
<style>
[class*="st-key-movie_card"] {
    background-color: #FFF7FA;
    border-radius: 18px;
    border: 1px solid #F5B8CE;
    box-shadow: 0 4px 12px rgba(201, 79, 124, 0.08);
}

.stApp {
    background-color: #FCE4EC;
}

.hero-title {
    text-align: center;
    font-family: Georgia, serif;
    font-size: 65px;
    font-weight: bold;
    color: #482B3A;
    margin-bottom: 0px;
}

.hero-subtitle {
    text-align: center;
    font-family: Georgia, serif;
    font-size: 24px;
    color: #A43D64;
}

.hero-description {
    text-align: center;
    color: #80576A;
    margin-bottom: 35px;
}

.stButton > button {
    background-color: #C94F7C;
    color: white;
    border: none;
    border-radius: 25px;
    min-height: 45px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #A43D64;
    color: white;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFF7FA;
    border-radius: 18px;
}

[data-testid="stImage"] img {
    border-radius: 12px;
}

.footer {
    text-align: center;
    color: #80576A;
    font-size: 13px;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)

# Website heading
st.markdown("""
<div class="hero-title">CineMatch ♡</div>
<div class="hero-subtitle">
    Your next favourite movie awaits.
</div>
<div class="hero-description">
    Because every movie lover deserves a perfect match.
</div>
""", unsafe_allow_html=True)

# Movie selection
movie_titles = sorted(
    movies["title"].dropna().unique().tolist()
)

left, center, right = st.columns([1, 3, 1])

with center:

    selected_movie = st.selectbox(
        "Find a movie you love",
        movie_titles,
        index=None,
        placeholder="Search for a movie..."
    )

    discover = st.button(
        "Discover my next movie ♡",
        width="stretch",
        type="primary"
    )

# Generate recommendations
if discover:

    if selected_movie is None:
        st.warning("Please select a movie first.")

    else:
        with st.spinner("Finding your perfect movie matches..."):
            results = recommend(selected_movie)

        st.session_state["results"] = results
        st.session_state["selected_title"] = selected_movie

# Display recommendations
if st.session_state.get("results"):

    st.divider()

    st.subheader("♡ Picked just for you")

    st.write(
        f"Because you love "
        f"**{st.session_state['selected_title']}**"
    )

    results = st.session_state["results"]
    columns = st.columns(len(results))

    for column, movie in zip(columns, results):

        # Get the original release year
        movie_id = movie["id"]
        year = None

        if movie_id in metadata.index:
            release_year = metadata.loc[movie_id, "year"]

            if pd.notna(release_year):
                year = str(int(release_year))

        # Retrieve movie details
        details = fetch_movie_details(
            movie["title"], year
        )

        with column:
            with st.container(border=True, key=f"movie_card_{movie_id}"):

                if details:

                    poster = details.get("poster")

                    if poster not in (None, "", "N/A"):
                        st.image(
                            poster,
                            width="stretch"
                        )
                    else:
                        st.info("Poster unavailable")

                    st.markdown(f"**{movie['title']}**")

                    st.caption(
                        f"{details['year']} · "
                        f"{details['runtime']}"
                    )

                    st.write(
                        f"⭐ IMDb: {details['rating']}/10"
                        if details["rating"] not in (None, "N/A", "")
                        else "IMDb rating unavailable"
                    )

                    st.caption(details["genre"])

                    with st.expander("About this movie"):
                        st.write(details["plot"])
                        st.write(
                            f"Director: {details['director']}"
                        )

                else:
                    st.markdown(f"**{movie['title']}**")
                    st.caption(year or "Year unavailable")
                    st.info("Additional details unavailable")

                    if movie_id in metadata.index:
                        overview = metadata.loc[
                            movie_id, "overview"
                        ]

                        if pd.notna(overview):
                            with st.expander("About this movie"):
                                st.write(overview)

                st.caption(
                    f"Content similarity: "
                    f"{movie['similarity']:.4f}"
                )

# Footer
st.divider()

st.markdown("""
<div class="footer">
    CineMatch ♡ Made for movie lovers<br>
    Powered by Machine Learning and OMDb API
</div>
""", unsafe_allow_html=True)
