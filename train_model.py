import pandas as pd
import joblib
from sklearn.metrics.pairwise import cosine_similarity

# Load datasets
movies = pd.read_csv("Dataset/movies.csv")
ratings = pd.read_csv("Dataset/ratings.csv")

# Create user-movie matrix
movie_matrix = ratings.pivot_table(
    index="movieId",
    columns="userId",
    values="rating"
).fillna(0)

# Calculate similarity
movie_similarity = cosine_similarity(movie_matrix)

# Save similarity matrix
joblib.dump(movie_similarity, "Models/movie_similarity.pkl")
joblib.dump(movie_matrix.index.tolist(), "Models/movie_ids.pkl")
joblib.dump(movies, "Models/movies.pkl")

print("Model created successfully!")