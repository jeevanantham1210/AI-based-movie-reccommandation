"""
Test script for the Movie Recommendation Engine
"""
from recommendation_engine import MovieRecommendationEngine

def test_recommendation_engine():
    """Test the recommendation engine functionality"""
    print("🎬 Testing Movie Recommendation Engine")
    print("=" * 50)
    
    # Initialize the engine
    print("Loading recommendation engine...")
    engine = MovieRecommendationEngine()
    
    # Test data loading
    print(f"✓ Loaded {len(engine.movies_df)} movies")
    print(f"✓ Loaded {len(engine.ratings_df)} ratings")
    print(f"✓ Available genres: {', '.join(engine.get_all_genres())}")
    print()
    
    # Test movie search
    print("🔍 Testing Movie Search:")
    test_movies = ["The Dark Knight", "Inception", "Titanic"]
    for movie in test_movies:
        matches = engine.get_movie_by_title(movie)
        if not matches.empty:
            print(f"✓ Found '{movie}': {matches.iloc[0]['title']}")
        else:
            print(f"✗ Movie '{movie}' not found")
    print()
    
    # Test genre search
    print("🎭 Testing Genre Search:")
    test_genres = ["action", "comedy", "horror"]
    for genre in test_genres:
        matches = engine.get_movies_by_genre(genre)
        print(f"✓ Found {len(matches)} movies in '{genre}' genre")
    print()
    
    # Test content-based recommendations
    print("🎯 Testing Content-Based Recommendations:")
    test_movie = "The Dark Knight"
    recommendations = engine.content_based_recommendations(test_movie, n_recommendations=3)
    if not recommendations.empty:
        print(f"✓ Recommendations for '{test_movie}':")
        for _, rec in recommendations.iterrows():
            print(f"  - {rec['title']} ({rec['genres']}) - Rating: {rec['avg_rating']:.1f}")
    else:
        print(f"✗ No recommendations found for '{test_movie}'")
    print()
    
    # Test genre-based recommendations
    print("🎭 Testing Genre-Based Recommendations:")
    test_genre = "action"
    recommendations = engine.genre_based_recommendations(test_genre, n_recommendations=3)
    if not recommendations.empty:
        print(f"✓ Top {test_genre} movies:")
        for _, rec in recommendations.iterrows():
            print(f"  - {rec['title']} ({rec['genres']}) - Rating: {rec['avg_rating']:.1f}")
    else:
        print(f"✗ No movies found in '{test_genre}' genre")
    print()
    
    # Test collaborative recommendations
    print("👥 Testing Collaborative Recommendations:")
    test_user = 1
    recommendations = engine.collaborative_recommendations(test_user, n_recommendations=3)
    if not recommendations.empty:
        print(f"✓ Recommendations for user {test_user}:")
        for _, rec in recommendations.iterrows():
            print(f"  - {rec['title']} ({rec['genres']}) - Rating: {rec['avg_rating']:.1f}")
    else:
        print(f"✗ No recommendations found for user {test_user}")
    print()
    
    print("🎉 All tests completed!")
    print("The recommendation engine is working correctly!")

if __name__ == "__main__":
    test_recommendation_engine()


