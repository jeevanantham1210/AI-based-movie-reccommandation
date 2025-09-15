"""
Movie Recommendation System - Streamlit App
"""
import streamlit as st
import pandas as pd
import requests
from PIL import Image
import io
import logging
from recommendation_engine import MovieRecommendationEngine

# Configure Streamlit page
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #FF6B6B;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    .movie-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        color: white;
    }
    .movie-title {
        font-size: 1.2rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
    }
    .movie-genre {
        font-size: 0.9rem;
        opacity: 0.9;
        margin-bottom: 0.3rem;
    }
    .movie-rating {
        font-size: 1rem;
        font-weight: bold;
        color: #FFD700;
    }
    .stTextInput > div > div > input {
        font-size: 1.1rem;
        padding: 0.5rem;
    }
    .stButton > button {
        background: linear-gradient(90deg, #FF6B6B, #4ECDC4);
        color: white;
        border: none;
        padding: 0.5rem 2rem;
        border-radius: 25px;
        font-size: 1.1rem;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    }
</style>
""", unsafe_allow_html=True)

TMDB_API_KEY = "4047f148f54661b0ca1bea4333a8015b"
TMDB_BASE_URL = "https://api.themoviedb.org/3"
TMDB_IMAGE_BASE = "https://image.tmdb.org/t/p/w342"

# Configure logging (silent to users, file for debugging)
logging.basicConfig(
    filename="tmdb_errors.log",
    level=logging.WARNING,
    format="%(asctime)s %(levelname)s %(message)s",
)

@st.cache_data
def load_recommendation_engine():
    """Load the recommendation engine with caching"""
    return MovieRecommendationEngine()

@st.cache_data
def load_poster_image(url):
    """Load and cache poster images with one retry and fallback placeholder."""
    def _placeholder():
        return Image.new('RGB', (300, 450), color='lightgray')

    if not url:
        return _placeholder()

    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return Image.open(io.BytesIO(response.content))
        # retry once
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return Image.open(io.BytesIO(response.content))
        logging.warning("Poster fetch failed with status %s for URL %s", response.status_code, url)
        return _placeholder()
    except Exception as exc:
        logging.warning("Poster fetch error for URL %s: %s", url, exc)
        return _placeholder()

@st.cache_data(show_spinner=False)
def fetch_tmdb_details_by_title(title: str):
    """Fetch TMDB details (title, genres, rating, poster_path) for a movie title.

    Returns a dict: {title, genres_text, rating_5, poster_url}
    """
    if not title:
        return None
    try:
        # Search movie by title
        search_resp = requests.get(
            f"{TMDB_BASE_URL}/search/movie",
            params={"api_key": TMDB_API_KEY, "query": title, "include_adult": False},
            timeout=10,
        )
        if search_resp.status_code == 429:
            raise RuntimeError("TMDB rate limit reached")
        search_resp.raise_for_status()
        search_json = search_resp.json()
        results = search_json.get("results", [])
        if not results:
            return None
        top = results[0]
        movie_id = top.get("id")
        poster_path = top.get("poster_path")

        # Fetch full details for genres and accurate title/rating
        details_resp = requests.get(
            f"{TMDB_BASE_URL}/movie/{movie_id}",
            params={"api_key": TMDB_API_KEY},
            timeout=10,
        )
        if details_resp.status_code == 429:
            raise RuntimeError("TMDB rate limit reached")
        details_resp.raise_for_status()
        details = details_resp.json()

        tmdb_title = details.get("title") or title
        genres_list = details.get("genres", [])
        genres_text = ", ".join([g.get("name", "") for g in genres_list if g.get("name")])
        vote_average_10 = details.get("vote_average") or 0.0
        rating_5 = round(float(vote_average_10) / 2.0, 1)
        poster_path = details.get("poster_path") or poster_path
        poster_url = f"{TMDB_IMAGE_BASE}{poster_path}" if poster_path else None

        return {
            "title": tmdb_title,
            "genres_text": genres_text,
            "rating_5": rating_5,
            "poster_url": poster_url,
        }
    except requests.RequestException as net_err:
        logging.error("TMDB network error for title '%s': %s", title, net_err)
        raise RuntimeError("TMDB is temporarily unavailable. Please try again later.")
    except Exception as exc:
        logging.error("TMDB unexpected error for title '%s': %s", title, exc)
        return None

def display_movie_recommendations(recommendations_df):
    """Display movie recommendations in a grid layout with TMDB data."""
    if recommendations_df.empty:
        st.warning("No recommendations found. Please try a different search term.")
        return

    st.subheader("🎬 Recommended Movies")

    cols = st.columns(3)
    tmdb_unavailable = False

    for idx, (_, movie) in enumerate(recommendations_df.iterrows()):
        col_idx = idx % 3
        with cols[col_idx]:
            with st.container():
                title_input = str(movie.get('title', '')).strip()
                tmdb_data = None
                try:
                    tmdb_data = fetch_tmdb_details_by_title(title_input)
                except RuntimeError:
                    tmdb_unavailable = True

                # Fallbacks if TMDB has no data for this title
                display_title = tmdb_data.get('title') if tmdb_data else title_input
                display_genres = tmdb_data.get('genres_text') if tmdb_data and tmdb_data.get('genres_text') else str(movie.get('genres', ''))
                display_rating = tmdb_data.get('rating_5') if tmdb_data else float(movie.get('avg_rating', 0.0))
                poster_url = tmdb_data.get('poster_url') if tmdb_data else movie.get('poster_url')

                st.markdown(f"""
                <div class="movie-card">
                    <div class="movie-title">{display_title}</div>
                    <div class="movie-genre">{display_genres}</div>
                    <div class="movie-rating">⭐ {display_rating:.1f}/5.0</div>
                </div>
                """, unsafe_allow_html=True)

                poster_image = load_poster_image(poster_url)
                st.image(poster_image, width=200, caption=display_title)

                st.markdown("---")

    if tmdb_unavailable:
        st.info("TMDB is temporarily unavailable. Some details may be missing. Please try again later.")

def main():
    """Main Streamlit application"""
    
    # Header
    st.markdown('<h1 class="main-header">🎬 Movie Recommendation System</h1>', unsafe_allow_html=True)
    
    # Load recommendation engine
    with st.spinner("Loading recommendation engine..."):
        engine = load_recommendation_engine()
    
    # Sidebar with information
    with st.sidebar:
        st.header("📊 Dataset Information")
        st.info(f"""
        **Total Movies:** {len(engine.movies_df)}
        
        **Total Ratings:** {len(engine.ratings_df)}
        
        **Available Genres:** {len(engine.get_all_genres())}
        """)
        
        st.header("🎯 How to Use")
        st.markdown("""
        1. **Movie Search:** Enter a movie name to get similar recommendations
        2. **Genre Search:** Enter a genre (e.g., "action", "comedy", "horror") to get movies in that genre
        3. **Get Recommendations:** Click the button to see your personalized recommendations
        """)
        
        st.header("🔍 Available Genres")
        genres = engine.get_all_genres()
        st.write(", ".join(genres))
    
    # Main content area
    st.header("🔍 Find Your Next Favorite Movie")
    
    # User input
    user_input = st.text_input(
        "Enter a movie name or genre:",
        placeholder="e.g., 'The Dark Knight' or 'action' or 'comedy'",
        help="You can search by movie title or genre"
    )
    
    # Recommendation button
    if st.button("🎬 Get Recommendations", type="primary"):
        if user_input.strip():
            with st.spinner("Finding the best recommendations for you..."):
                # Determine if input is a movie or genre
                input_lower = user_input.lower()
                
                # Check if it's a genre
                available_genres = [g.lower() for g in engine.get_all_genres()]
                is_genre = any(genre in input_lower for genre in available_genres)
                
                if is_genre:
                    # Genre-based recommendations
                    st.success(f"🎭 Showing movies in the '{user_input}' genre:")
                    recommendations = engine.genre_based_recommendations(user_input, n_recommendations=6)
                else:
                    # Movie-based recommendations
                    movie_matches = engine.get_movie_by_title(user_input)
                    if not movie_matches.empty:
                        st.success(f"🎬 Showing movies similar to '{user_input}':")
                        recommendations = engine.content_based_recommendations(user_input, n_recommendations=6)
                    else:
                        st.warning(f"Movie '{user_input}' not found. Showing top-rated movies instead:")
                        recommendations = engine.movies_df.nlargest(6, 'avg_rating')
                
                # Display recommendations
                display_movie_recommendations(recommendations)
        else:
            st.warning("Please enter a movie name or genre to get recommendations.")
    # Per requirements: do NOT show any movie tiles before user enters text
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666; padding: 2rem;'>
        <p>🎬 Movie Recommendation System | Powered by Content-Based & Collaborative Filtering</p>
        <p>Built with ❤️ using Streamlit</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()


