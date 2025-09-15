"""
Movie Recommendation Engine with Content-Based and Collaborative Filtering
"""
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.decomposition import TruncatedSVD
import warnings
warnings.filterwarnings('ignore')

class MovieRecommendationEngine:
    def __init__(self, movies_path='data/processed_movies.csv', ratings_path='data/processed_ratings.csv'):
        """Initialize the recommendation engine"""
        self.movies_df = pd.read_csv(movies_path)
        self.ratings_df = pd.read_csv(ratings_path)
        
        # Prepare data for content-based filtering
        self._prepare_content_based_data()
        
        # Prepare data for collaborative filtering
        self._prepare_collaborative_data()
        
    def _prepare_content_based_data(self):
        """Prepare data for content-based filtering"""
        # Create a combined text feature from title and genres
        self.movies_df['combined_features'] = (
            self.movies_df['title'] + ' ' + 
            self.movies_df['genres'].str.replace('|', ' ')
        )
        
        # Create TF-IDF matrix
        self.tfidf_vectorizer = TfidfVectorizer(
            stop_words='english',
            max_features=1000,
            ngram_range=(1, 2)
        )
        self.tfidf_matrix = self.tfidf_vectorizer.fit_transform(self.movies_df['combined_features'])
        
        # Calculate cosine similarity matrix
        self.cosine_sim = cosine_similarity(self.tfidf_matrix)
        
    def _prepare_collaborative_data(self):
        """Prepare data for collaborative filtering"""
        # Create user-item matrix
        self.user_item_matrix = self.ratings_df.pivot_table(
            index='userId', 
            columns='movieId', 
            values='rating'
        ).fillna(0)
        
        # Apply SVD for dimensionality reduction
        n_components = min(20, min(self.user_item_matrix.shape) - 1)
        self.svd = TruncatedSVD(n_components=n_components, random_state=42)
        self.user_item_matrix_reduced = self.svd.fit_transform(self.user_item_matrix)
        
        # Create a simple collaborative filtering model using SVD
        # We'll use the user-item matrix for predictions
        self.user_item_matrix_normalized = self.user_item_matrix / (self.user_item_matrix.sum(axis=1).values.reshape(-1, 1) + 1e-8)
        
    def get_movie_by_title(self, title):
        """Find movie by title (case-insensitive partial match)"""
        title_lower = title.lower()
        matches = self.movies_df[
            self.movies_df['title'].str.lower().str.contains(title_lower, na=False)
        ]
        return matches
    
    def get_movies_by_genre(self, genre):
        """Find movies by genre (case-insensitive partial match)"""
        genre_lower = genre.lower()
        matches = self.movies_df[
            self.movies_df['genres'].str.lower().str.contains(genre_lower, na=False)
        ]
        return matches
    
    def content_based_recommendations(self, movie_title, n_recommendations=5):
        """Get content-based recommendations for a movie"""
        # Find the movie
        movie_matches = self.get_movie_by_title(movie_title)
        
        if movie_matches.empty:
            return pd.DataFrame()
        
        # Get the first match
        movie_idx = movie_matches.index[0]
        
        # Get similarity scores
        similarity_scores = list(enumerate(self.cosine_sim[movie_idx]))
        
        # Sort by similarity score
        similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)
        
        # Get top recommendations (excluding the movie itself)
        top_recommendations = similarity_scores[1:n_recommendations+1]
        
        # Get movie details for recommendations
        recommended_movies = []
        for idx, score in top_recommendations:
            movie = self.movies_df.iloc[idx]
            recommended_movies.append({
                'movieId': movie['movieId'],
                'title': movie['title'],
                'genres': movie['genres'],
                'avg_rating': movie['avg_rating'],
                'poster_url': movie['poster_url'],
                'similarity_score': score
            })
        
        return pd.DataFrame(recommended_movies)
    
    def genre_based_recommendations(self, genre, n_recommendations=5):
        """Get recommendations based on genre"""
        # Find movies in the genre
        genre_movies = self.get_movies_by_genre(genre)
        
        if genre_movies.empty:
            return pd.DataFrame()
        
        # Sort by average rating and return top movies
        top_movies = genre_movies.nlargest(n_recommendations, 'avg_rating')
        
        recommended_movies = []
        for _, movie in top_movies.iterrows():
            recommended_movies.append({
                'movieId': movie['movieId'],
                'title': movie['title'],
                'genres': movie['genres'],
                'avg_rating': movie['avg_rating'],
                'poster_url': movie['poster_url'],
                'similarity_score': 1.0  # All have same relevance for genre search
            })
        
        return pd.DataFrame(recommended_movies)
    
    def collaborative_recommendations(self, user_id, n_recommendations=5):
        """Get collaborative filtering recommendations for a user"""
        # Get all movies the user hasn't rated
        user_ratings = self.ratings_df[self.ratings_df['userId'] == user_id]['movieId'].tolist()
        unrated_movies = self.movies_df[~self.movies_df['movieId'].isin(user_ratings)]
        
        if unrated_movies.empty:
            return pd.DataFrame()
        
        # Simple collaborative filtering using user similarity
        if user_id in self.user_item_matrix.index:
            user_vector = self.user_item_matrix.loc[user_id]
            # Find similar users
            user_similarities = cosine_similarity([user_vector], self.user_item_matrix)[0]
            similar_users = np.argsort(user_similarities)[-10:]  # Top 10 similar users
            
            # Predict ratings based on similar users
            predictions = []
            for _, movie in unrated_movies.iterrows():
                movie_id = movie['movieId']
                if movie_id in self.user_item_matrix.columns:
                    # Get ratings from similar users for this movie
                    similar_user_indices = [self.user_item_matrix.index[i] for i in similar_users]
                    similar_user_ratings = self.user_item_matrix.loc[similar_user_indices, movie_id]
                    predicted_rating = similar_user_ratings[similar_user_ratings > 0].mean()
                    
                    if not np.isnan(predicted_rating):
                        predictions.append({
                            'movieId': movie['movieId'],
                            'title': movie['title'],
                            'genres': movie['genres'],
                            'avg_rating': movie['avg_rating'],
                            'poster_url': movie['poster_url'],
                            'predicted_rating': predicted_rating
                        })
            
            # Sort by predicted rating and return top recommendations
            if predictions:
                predictions_df = pd.DataFrame(predictions)
                top_recommendations = predictions_df.nlargest(n_recommendations, 'predicted_rating')
                return top_recommendations
        
        # Fallback: return top-rated unrated movies
        return unrated_movies.nlargest(n_recommendations, 'avg_rating')
    
    def hybrid_recommendations(self, movie_title=None, genre=None, user_id=None, n_recommendations=5):
        """Get hybrid recommendations combining content-based and collaborative filtering"""
        recommendations = []
        
        # Content-based recommendations
        if movie_title:
            content_recs = self.content_based_recommendations(movie_title, n_recommendations)
            if not content_recs.empty:
                recommendations.extend(content_recs.to_dict('records'))
        
        # Genre-based recommendations
        if genre:
            genre_recs = self.genre_based_recommendations(genre, n_recommendations)
            if not genre_recs.empty:
                recommendations.extend(genre_recs.to_dict('records'))
        
        # Collaborative filtering recommendations
        if user_id:
            collab_recs = self.collaborative_recommendations(user_id, n_recommendations)
            if not collab_recs.empty:
                recommendations.extend(collab_recs.to_dict('records'))
        
        # If no specific input, return top-rated movies
        if not recommendations:
            top_movies = self.movies_df.nlargest(n_recommendations, 'avg_rating')
            recommendations = top_movies.to_dict('records')
        
        # Remove duplicates and return top recommendations
        seen_movies = set()
        unique_recommendations = []
        
        for rec in recommendations:
            movie_id = rec['movieId']
            if movie_id not in seen_movies:
                seen_movies.add(movie_id)
                unique_recommendations.append(rec)
                if len(unique_recommendations) >= n_recommendations:
                    break
        
        return pd.DataFrame(unique_recommendations)
    
    def get_all_genres(self):
        """Get all unique genres in the dataset"""
        all_genres = set()
        for genres in self.movies_df['genres']:
            all_genres.update(genres.split('|'))
        return sorted(list(all_genres))
    
    def get_all_movies(self):
        """Get all movies in the dataset"""
        return self.movies_df[['movieId', 'title', 'genres', 'avg_rating', 'poster_url']]
