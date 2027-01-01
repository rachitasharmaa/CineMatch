
import streamlit as st
from movie_api import fetch_movie_details

st.title("CineMatch API Test")

movie = fetch_movie_details("Interstellar", "2014")

if movie:
    st.success("API connection successful!")

    st.subheader(movie["title"])

    if movie["poster"] not in (None, "", "N/A"):
        st.image(movie["poster"], width=220)

    st.write("Year:", movie["year"])
    st.write("Genre:", movie["genre"])
    st.write("IMDb Rating:", movie["rating"])
    st.write("Runtime:", movie["runtime"])
    st.write("Director:", movie["director"])
    st.write("Description:", movie["plot"])

else:
    st.error("Unable to retrieve movie details.")
