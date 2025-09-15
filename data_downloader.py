"""
Data downloader for MovieLens dataset with poster images
"""
import os
import requests
import pandas as pd
from urllib.parse import urljoin
import time

def download_movielens_data():
    """Download MovieLens dataset and prepare it with poster images"""
    
    # Create data directory
    os.makedirs('data', exist_ok=True)
    
    # URLs for MovieLens dataset
    base_url = "https://files.grouplens.org/datasets/movielens/"
    files = {
        'movies.csv': 'ml-latest/movies.csv',
        'ratings.csv': 'ml-latest/ratings.csv',
        'links.csv': 'ml-latest/links.csv'
    }
    
    print("Downloading MovieLens dataset...")
    
    # Download files
    for filename, path in files.items():
        url = urljoin(base_url, path)
        print(f"Downloading {filename}...")
        
        response = requests.get(url)
        if response.status_code == 200:
            with open(f'data/{filename}', 'wb') as f:
                f.write(response.content)
            print(f"✓ {filename} downloaded successfully")
        else:
            print(f"✗ Failed to download {filename}")
    
    # Load and process the data
    print("\nProcessing data...")
    
    # Load movies data
    movies_df = pd.read_csv('data/movies.csv')
    print(f"Loaded {len(movies_df)} movies")
    
    # Load ratings data
    ratings_df = pd.read_csv('data/ratings.csv')
    print(f"Loaded {len(ratings_df)} ratings")
    
    # Load links data (contains TMDB and IMDB IDs)
    links_df = pd.read_csv('data/links.csv')
    print(f"Loaded {len(links_df)} links")
    
    # Merge movies with links to get TMDB IDs
    movies_with_links = movies_df.merge(links_df, on='movieId', how='left')
    
    # Calculate average ratings
    avg_ratings = ratings_df.groupby('movieId')['rating'].agg(['mean', 'count']).reset_index()
    avg_ratings.columns = ['movieId', 'avg_rating', 'rating_count']
    
    # Merge with movies data
    final_movies = movies_with_links.merge(avg_ratings, on='movieId', how='left')
    
    # Filter movies with sufficient ratings (at least 10 ratings)
    final_movies = final_movies[final_movies['rating_count'] >= 10]
    
    # Create poster URLs using TMDB
    def create_poster_url(tmdb_id):
        if pd.isna(tmdb_id):
            return "https://via.placeholder.com/300x450?text=No+Poster"
        return f"https://image.tmdb.org/t/p/w500/{tmdb_id}"
    
    # For demo purposes, we'll use placeholder images since TMDB requires API key
    # In a real implementation, you would use TMDB API to get actual poster URLs
    final_movies['poster_url'] = "https://via.placeholder.com/300x450?text=Movie+Poster"
    
    # Save processed data
    final_movies.to_csv('data/processed_movies.csv', index=False)
    ratings_df.to_csv('data/processed_ratings.csv', index=False)
    
    print(f"\n✓ Processed data saved:")
    print(f"  - {len(final_movies)} movies with ratings and poster URLs")
    print(f"  - {len(ratings_df)} ratings")
    
    return final_movies, ratings_df

if __name__ == "__main__":
    download_movielens_data()


