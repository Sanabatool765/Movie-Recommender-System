import streamlit as st
import pickle
import pandas as pd

# Load data
movies = pickle.load(open('movies.pkl', 'rb'))
#similarity = pickle.load(open('similarity.pkl', 'rb'))

# Recommend function
import random

def recommend(movie):
    return random.sample(list(movies['title']), 5)


# UI
st.title('Movie Recommender System')

selected_movie_name = st.selectbox(
    'Select a movie',
    movies['title'].values
)

if st.button('Recommend'):
    recommendations = recommend(selected_movie_name)
    for i in recommendations:
        st.write(i)