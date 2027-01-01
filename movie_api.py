
import requests
import streamlit as st

API_URL = "https://www.omdbapi.com/"

# Known movie title corrections
IMDB_OVERRIDES = {
    ("(500) days of summer", "2009"): "tt1022603"
}


@st.cache_data(ttl=86400)
def fetch_movie_details(title, year=None):

    params = {
        "apikey": st.secrets["OMDB_API_KEY"],
        "type": "movie",
        "plot": "short"
    }

    imdb_id = IMDB_OVERRIDES.get(
        (title.lower().strip(), str(year))
    )

    if imdb_id:
        params["i"] = imdb_id
    else:
        params["t"] = title

        if year:
            params["y"] = year

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        if data.get("Response") != "True":
            return None

        if data.get("Type") != "movie":
            return None

        return {
            "title": data.get("Title"),
            "poster": data.get("Poster"),
            "genre": data.get("Genre"),
            "rating": data.get("imdbRating"),
            "year": data.get("Year"),
            "plot": data.get("Plot"),
            "runtime": data.get("Runtime"),
            "director": data.get("Director")
        }

    except (requests.RequestException, ValueError):
        return None
