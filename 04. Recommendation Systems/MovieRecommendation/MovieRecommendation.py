""" Movie Recommendation System Using Cosine Similarity """

import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer

data = {'movie_id' : [1, 2, 3, 4, 5],
        'title' : ['The Matrix', 'John Wick', 'The Godfather', 'Pulp Fiction', 'The Dark Knight'],
        'genre' : ['Action, Sci-Fi', 'Action, Thriller', 'Crime, Drama', 'Crime, Drama', 'Action, Crime, Drama']}

df = pd.DataFrame(data)
print("Movie Data :")
print(df)

# Define TF-IDF
tfidf = TfidfVectorizer(stop_words='english')
tfidf_metrix = tfidf.fit_transform(df['genre'])

cosine_sim = cosine_similarity(tfidf_metrix, tfidf_metrix)


# Function to Recommendation based on similarity
def get_recommendation(title, cosine_sim=cosine_sim):
    idx = df[df['title'] == title].index[0]

    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

    sim_scores = sim_scores[1:3]

    movie_indices = [i[0] for i in sim_scores]

    return df['title'].iloc[movie_indices]

movie_title = 'The Matrix'
recommended_movies = get_recommendation(movie_title)

print(f"Movie recommended for '{movie_title}' :")
for movie in recommended_movies:
    print(movie)