"""
Create a sample movie dataset with poster images for the recommendation system
"""
import pandas as pd
import numpy as np
import os

def create_sample_dataset():
    """Create a sample movie dataset with poster images"""
    
    # Create data directory
    os.makedirs('data', exist_ok=True)
    
    # Sample movie data with real movies and their poster URLs
    movies_data = [
        # Action Movies
        {"movieId": 1, "title": "The Dark Knight", "genres": "Action|Crime|Drama", "tmdbId": "155", "poster_url": "https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haRef0WH.jpg"},
        {"movieId": 2, "title": "Inception", "genres": "Action|Sci-Fi|Thriller", "tmdbId": "27205", "poster_url": "https://image.tmdb.org/t/p/w500/9gk7adHYeDvHkCSEqAvQNLV5Uge.jpg"},
        {"movieId": 3, "title": "The Matrix", "genres": "Action|Sci-Fi", "tmdbId": "603", "poster_url": "https://image.tmdb.org/t/p/w500/f89U3ADr1oiB1s9GkdPOEpXUk5H.jpg"},
        {"movieId": 4, "title": "Mad Max: Fury Road", "genres": "Action|Adventure|Sci-Fi", "tmdbId": "76341", "poster_url": "https://image.tmdb.org/t/p/w500/hA2ple9q4qnwxp3hKVNhroipsir.jpg"},
        {"movieId": 5, "title": "John Wick", "genres": "Action|Crime|Thriller", "tmdbId": "245891", "poster_url": "https://image.tmdb.org/t/p/w500/fZPSd91yGE9fCcCe6OoQr6E3Bev.jpg"},
        
        # Comedy Movies
        {"movieId": 6, "title": "The Hangover", "genres": "Comedy", "tmdbId": "18785", "poster_url": "https://image.tmdb.org/t/p/w500/is4lwV2NyqYqLqUfUc0bCCkyu9s.jpg"},
        {"movieId": 7, "title": "Superbad", "genres": "Comedy", "tmdbId": "8363", "poster_url": "https://image.tmdb.org/t/p/w500/ek8e8XTUwxcxCy7Yt6QeLv4aSbb.jpg"},
        {"movieId": 8, "title": "Anchorman", "genres": "Comedy", "tmdbId": "8699", "poster_url": "https://image.tmdb.org/t/p/w500/2gvbZMtV1Zsl7FedJa5ysbpBx2G.jpg"},
        {"movieId": 9, "title": "Step Brothers", "genres": "Comedy", "tmdbId": "12153", "poster_url": "https://image.tmdb.org/t/p/w500/8Vt6mWEReuy4Of61Lnj5Xj704m8.jpg"},
        {"movieId": 10, "title": "Dumb and Dumber", "genres": "Comedy", "tmdbId": "771", "poster_url": "https://image.tmdb.org/t/p/w500/lpg8w2kG9sykSFk9By6CtgLi8Ls.jpg"},
        
        # Horror Movies
        {"movieId": 11, "title": "The Exorcist", "genres": "Horror", "tmdbId": "9552", "poster_url": "https://image.tmdb.org/t/p/w500/4ucLGcXVVSVnsfkGtbLY4XAius8.jpg"},
        {"movieId": 12, "title": "Halloween", "genres": "Horror|Thriller", "tmdbId": "948", "poster_url": "https://image.tmdb.org/t/p/w500/aO9Nnv9Rmdk3ODtU9iKBP4LVYyZ.jpg"},
        {"movieId": 13, "title": "A Nightmare on Elm Street", "genres": "Horror", "tmdbId": "377", "poster_url": "https://image.tmdb.org/t/p/w500/9W2V2l8a7V8t2C8o7c8e8f8g8h8i.jpg"},
        {"movieId": 14, "title": "The Shining", "genres": "Horror|Mystery|Thriller", "tmdbId": "694", "poster_url": "https://image.tmdb.org/t/p/w500/9fgh3Ns1iRzlQNYuJyK0ARQZU7w.jpg"},
        {"movieId": 15, "title": "Scream", "genres": "Horror|Mystery|Thriller", "tmdbId": "4232", "poster_url": "https://image.tmdb.org/t/p/w500/3O3klyyYpAZBBE4n7IngzTomRDp.jpg"},
        
        # Drama Movies
        {"movieId": 16, "title": "The Shawshank Redemption", "genres": "Drama", "tmdbId": "278", "poster_url": "https://image.tmdb.org/t/p/w500/q6y0Go1tsGEsmtFryDOJo3dEmqu.jpg"},
        {"movieId": 17, "title": "Forrest Gump", "genres": "Drama|Romance", "tmdbId": "13", "poster_url": "https://image.tmdb.org/t/p/w500/arw2vcBveWOVZr6pxd9XTd1TdQa.jpg"},
        {"movieId": 18, "title": "The Godfather", "genres": "Crime|Drama", "tmdbId": "238", "poster_url": "https://image.tmdb.org/t/p/w500/3bhkrj58Vtu7enYsRolD1fZdja1.jpg"},
        {"movieId": 19, "title": "Pulp Fiction", "genres": "Crime|Drama", "tmdbId": "680", "poster_url": "https://image.tmdb.org/t/p/w500/d5iIlFn5s0ImszYzBPb8JPIfbXD.jpg"},
        {"movieId": 20, "title": "Goodfellas", "genres": "Crime|Drama", "tmdbId": "769", "poster_url": "https://image.tmdb.org/t/p/w500/aKuFiU82s5ISJpGZp7YkIr3kCUd.jpg"},
        
        # Sci-Fi Movies
        {"movieId": 21, "title": "Blade Runner", "genres": "Sci-Fi|Thriller", "tmdbId": "78", "poster_url": "https://image.tmdb.org/t/p/w500/63N9uy8nd9j7Eog2axPQ8lbr3Wj.jpg"},
        {"movieId": 22, "title": "Alien", "genres": "Horror|Sci-Fi|Thriller", "tmdbId": "348", "poster_url": "https://image.tmdb.org/t/p/w500/vfrQk5IPloGg1v9Rzbh2Eg3VGyM.jpg"},
        {"movieId": 23, "title": "Star Wars", "genres": "Action|Adventure|Sci-Fi", "tmdbId": "11", "poster_url": "https://image.tmdb.org/t/p/w500/6FfCtAuVAW8XJjZ7eWeLibRLWTw.jpg"},
        {"movieId": 24, "title": "Interstellar", "genres": "Adventure|Drama|Sci-Fi", "tmdbId": "157336", "poster_url": "https://image.tmdb.org/t/p/w500/rAiYTfKGqDCRIIqo664sY9XZIvQ.jpg"},
        {"movieId": 25, "title": "Avatar", "genres": "Action|Adventure|Fantasy|Sci-Fi", "tmdbId": "19995", "poster_url": "https://image.tmdb.org/t/p/w500/kyeqWdyUXW608qlYkRqosgbbJyK.jpg"},
        
        # Romance Movies
        {"movieId": 26, "title": "Titanic", "genres": "Drama|Romance", "tmdbId": "597", "poster_url": "https://image.tmdb.org/t/p/w500/9xjZS2rlVxm8SFx8kPC3aIGCOYQ.jpg"},
        {"movieId": 27, "title": "The Notebook", "genres": "Drama|Romance", "tmdbId": "11036", "poster_url": "https://image.tmdb.org/t/p/w500/rNzQyW4f8B8cQeg7Dgj3n6eTUXk.jpg"},
        {"movieId": 28, "title": "Casablanca", "genres": "Drama|Romance", "tmdbId": "289", "poster_url": "https://image.tmdb.org/t/p/w500/5K7cOHoay2mZusSLezBOY0Qxh8a.jpg"},
        {"movieId": 29, "title": "When Harry Met Sally", "genres": "Comedy|Romance", "tmdbId": "639", "poster_url": "https://image.tmdb.org/t/p/w500/2eA2nTlmQkLqoXTaR0lKMRqX8u2.jpg"},
        {"movieId": 30, "title": "Pretty Woman", "genres": "Comedy|Romance", "tmdbId": "489", "poster_url": "https://image.tmdb.org/t/p/w500/f4px0q4gl7uWxblbWzPyOImc3hN.jpg"},
        
        # Thriller Movies
        {"movieId": 31, "title": "Se7en", "genres": "Crime|Mystery|Thriller", "tmdbId": "807", "poster_url": "https://image.tmdb.org/t/p/w500/69Sns8WoET6CfaYlIkHbla4l7nC.jpg"},
        {"movieId": 32, "title": "The Silence of the Lambs", "genres": "Crime|Drama|Thriller", "tmdbId": "274", "poster_url": "https://image.tmdb.org/t/p/w500/uS9m8OBk1A8eM9I042bx8XXpqAq.jpg"},
        {"movieId": 33, "title": "Gone Girl", "genres": "Drama|Mystery|Thriller", "tmdbId": "210577", "poster_url": "https://image.tmdb.org/t/p/w500/gdiLTof3rbPDAmPaCf4g6op46bj.jpg"},
        {"movieId": 34, "title": "Zodiac", "genres": "Crime|Drama|Mystery|Thriller", "tmdbId": "1949", "poster_url": "https://image.tmdb.org/t/p/w500/4V4nY1as5lS68SLzFvE7w5prrEb.jpg"},
        {"movieId": 35, "title": "No Country for Old Men", "genres": "Crime|Drama|Thriller", "tmdbId": "6977", "poster_url": "https://image.tmdb.org/t/p/w500/4mW41E1YbvYtvrwNXrDH1X3T37V.jpg"},
        
        # Adventure Movies
        {"movieId": 36, "title": "Indiana Jones", "genres": "Action|Adventure", "tmdbId": "85", "poster_url": "https://image.tmdb.org/t/p/w500/ceG9VzoRAVGwivFU403Wc3AHRys.jpg"},
        {"movieId": 37, "title": "The Lord of the Rings", "genres": "Action|Adventure|Drama|Fantasy", "tmdbId": "120", "poster_url": "https://image.tmdb.org/t/p/w500/6oom5QYQ2yQTMJIbnvbkBL9cHo6.jpg"},
        {"movieId": 38, "title": "Jurassic Park", "genres": "Adventure|Sci-Fi|Thriller", "tmdbId": "329", "poster_url": "https://image.tmdb.org/t/p/w500/oU7Oq2kFAAlGqbU4VoAE36g4hoI.jpg"},
        {"movieId": 39, "title": "Pirates of the Caribbean", "genres": "Action|Adventure|Fantasy", "tmdbId": "22", "poster_url": "https://image.tmdb.org/t/p/w500/8uW0DsuHPb8Fv10nBK6a6uFJnVR.jpg"},
        {"movieId": 40, "title": "The Mummy", "genres": "Action|Adventure|Fantasy|Horror", "tmdbId": "564", "poster_url": "https://image.tmdb.org/t/p/w500/h6a6r0qy6yq8y8y8y8y8y8y8y8y8y.jpg"},
    ]
    
    # Create movies DataFrame
    movies_df = pd.DataFrame(movies_data)
    
    # Generate sample ratings data
    np.random.seed(42)
    ratings_data = []
    
    # Generate ratings for each movie (simulating user ratings)
    for movie_id in range(1, 41):
        # Generate 20-100 ratings per movie
        num_ratings = np.random.randint(20, 101)
        for _ in range(num_ratings):
            user_id = np.random.randint(1, 1001)  # 1000 users
            rating = np.random.choice([1, 2, 3, 4, 5], p=[0.1, 0.1, 0.2, 0.3, 0.3])  # Weighted towards higher ratings
            ratings_data.append({
                'userId': user_id,
                'movieId': movie_id,
                'rating': rating,
                'timestamp': np.random.randint(1000000000, 1600000000)
            })
    
    ratings_df = pd.DataFrame(ratings_data)
    
    # Calculate average ratings
    avg_ratings = ratings_df.groupby('movieId')['rating'].agg(['mean', 'count']).reset_index()
    avg_ratings.columns = ['movieId', 'avg_rating', 'rating_count']
    
    # Merge with movies data
    final_movies = movies_df.merge(avg_ratings, on='movieId', how='left')
    
    # Round average ratings to 2 decimal places
    final_movies['avg_rating'] = final_movies['avg_rating'].round(2)
    
    # Save the datasets
    final_movies.to_csv('data/processed_movies.csv', index=False)
    ratings_df.to_csv('data/processed_ratings.csv', index=False)
    
    print(f"✓ Sample dataset created:")
    print(f"  - {len(final_movies)} movies with ratings and poster URLs")
    print(f"  - {len(ratings_df)} ratings")
    print(f"  - Genres: {', '.join(set('|'.join(final_movies['genres']).split('|')))}")
    
    return final_movies, ratings_df

if __name__ == "__main__":
    create_sample_dataset()


