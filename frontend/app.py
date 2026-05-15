import streamlit as st
import requests

st.title("🎬 Movie Recommendation System (Genre Based)")

genre = st.text_input("Enter Genre (e.g. action, fantasy, sci-fi, comedy)")

if st.button("Get Recommendations"):
    response = requests.get(f"http://127.0.0.1:8000/recommend?genre={genre}")

    if response.status_code == 200:
        data = response.json()
        st.subheader("Recommended Movies:")
        
        for movie in data["recommendations"]:
            st.write("🎥", movie)
    else:
        st.error("API Error")