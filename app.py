# import streamlit as st
# import pickle
# import pandas as pd
# import requests
#
# def fetch_poster(movie_id):
#     response=requests.get("https://api.themoviedb.org/3/movie/{}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US".format(movie_id))
#
#     data=response.json()
#
#     return "https://image.tmdb.org/t/p/w500/" + data['poster_path']
#
# #     data = requests.get(url)
# #     data = data.json()
# #     poster_path = data['poster_path']
# #     full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
# #     return full_path
#
#
#
#
# def recommend(movie):
#     movie_index = movies[movies['title'] == movie].index[0]
#     distances=similarity[movie_index]
#     # distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
#     # recommended_movie_names = []
#     # recommended_movie_posters = []
#
#     movie_list=sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
#
#
#     recommended_movies=[]
#     recommended_movies_poster=[]
#     for i in movie_list:
#
#         movie_id=movies.iloc[i[0]].movie_id
#         # fetch the movie poster
#         # movie_id = movies.iloc[i[0]].movie_id
#         # recommended_movie_posters.append(fetch_poster(movie_id))
#         recommended_movies.append(movies.iloc[i[0]].title)
#         recommended_movies_poster.append(fetch_poster(i[movie_id]))
#
#     return recommended_movies
#
# movies_dict = pickle.load(open('movie_dict.pkl','rb'))
# movies=pd.DataFrame(movies_dict)
#
#
# similarity = pickle.load(open('similarity.pkl','rb'))
#
#
# st.title('Movie Recommender System')
#
# selected_movie_name=st.selectbox(
# 'How Would you like to be contactd?',
# movies['title'].values
# )
#
# if st.button('Recommend'):
#     names,posters = recommend(selected_movie_name)
#     col1, col2, col3, col4, col5 = st.beta_columns(5)
#     with col1:
#         st.text(names[0])
#         st.image(posters[0])
#     with col2:
#         st.text(names[1])
#         st.image(posters[1])
#
#     with col3:
#         st.text(names[2])
#         st.image(posters[2])
#     with col4:
#         st.text(names[3])
#         st.image(posters[3])
#     with col5:
#         st.text(names[4])
#         st.image(posters[4])
import streamlit as st
import pickle
import pandas as pd
import requests

def fetch_poster(movie_id):
    try:
        response = requests.get(
            f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US",
            timeout=5
        )
        response.raise_for_status()
        data = response.json()

        poster_path = data.get('poster_path')
        if poster_path:
            return f"https://image.tmdb.org/t/p/w500/{poster_path}"
        else:
            return None
    except requests.exceptions.RequestException as e:
        st.error(f"Failed to fetch poster: {e}")
        return None


def recommend(movie):
    try:
        movie_index = movies[movies['title'] == movie].index[0]
        distances = similarity[movie_index]
        movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

        recommended_movies = []
        recommended_posters = []

        for i in movie_list:
            movie_id = movies.iloc[i[0]].movie_id
            title = movies.iloc[i[0]].title
            poster = fetch_poster(movie_id)
            recommended_movies.append(title)
            recommended_posters.append(poster)

        return recommended_movies, recommended_posters
    except Exception as e:
        st.error(f"Error in recommendation logic: {e}")
        return [], []

# Load data
movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open('similarity.pkl', 'rb'))

st.title('🎬 Movie Recommender System')

selected_movie_name = st.selectbox('Select a movie:', movies['title'].values)

if st.button('Recommend'):
    names, posters = recommend(selected_movie_name)
    cols = st.columns(5)
    for col, name, poster in zip(cols, names, posters):
        col.text(name)
        if poster:
            col.image(poster)
        else:
            col.markdown("🚫 Poster not available")
