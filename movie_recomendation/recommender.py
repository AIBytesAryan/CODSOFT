
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

movies = pd.read_csv('movies.csv')

movies['features'] = movies['genre']

cv = CountVectorizer()
count_matrix = cv.fit_transform(movies['features'])

similarity = cosine_similarity(count_matrix)

def recommend(movie_name):
    movie_name = movie_name.lower()
    if movie_name not in movies['title'].str.lower().values:
        print("Sorry, movie not found in the database.")
        return

    idx = movies[movies['title'].str.lower() == movie_name].index[0]

    sim_scores = list(enumerate(similarity[idx]))

    sorted_movies = sorted(sim_scores, key=lambda x: x[1], reverse=True)[1:4]

    print(f"\nMovies similar to '{movies.iloc[idx]['title']}':")
    for i in sorted_movies:
        print(f" - {movies.iloc[i[0]]['title']}")

print("Welcome to the Movie Recommender System!")
user_movie = input("Enter a movie name: ")
recommend(user_movie)
