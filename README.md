# 🎬 Movie Recommendation System

A comprehensive movie recommendation system built with Streamlit that uses both content-based and collaborative filtering to provide personalized movie recommendations.

## ✨ Features

- **Dual Input Support**: Search by movie name or genre
- **Content-Based Filtering**: Recommendations based on movie similarity (title, genres)
- **Collaborative Filtering**: Recommendations based on user ratings patterns
- **Movie Posters**: High-quality poster images for each recommendation
- **Interactive UI**: Clean, modern interface with responsive design
- **Real-time Recommendations**: Instant results with loading indicators

## 🚀 Quick Start

### Prerequisites

- Python 3.7+
- pip package manager

### Installation

1. **Clone or download the project files**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   streamlit run app.py
   ```

4. **Open your browser** and navigate to `http://localhost:8501`

## 📊 Dataset

The system uses a curated dataset containing:
- **40 popular movies** across various genres
- **2,273 user ratings** for realistic recommendations
- **High-quality poster images** from TMDB
- **Multiple genres**: Action, Comedy, Horror, Drama, Sci-Fi, Romance, Thriller, Adventure

## 🎯 How to Use

### Movie Search
1. Enter a movie name (e.g., "The Dark Knight", "Inception")
2. Click "Get Recommendations"
3. View similar movies with posters, ratings, and genres

### Genre Search
1. Enter a genre (e.g., "action", "comedy", "horror")
2. Click "Get Recommendations"
3. View top-rated movies in that genre

## 🔧 Technical Details

### Recommendation Algorithms

#### Content-Based Filtering
- Uses TF-IDF vectorization on movie titles and genres
- Calculates cosine similarity between movies
- Recommends movies with similar content features

#### Collaborative Filtering
- Implements SVD (Singular Value Decomposition) for dimensionality reduction
- Uses Surprise library for matrix factorization
- Predicts ratings for unrated movies

### Technologies Used
- **Streamlit**: Web application framework
- **Pandas**: Data manipulation and analysis
- **Scikit-learn**: Machine learning algorithms
- **Surprise**: Collaborative filtering library
- **PIL/Pillow**: Image processing
- **Requests**: HTTP requests for poster images

## 📁 Project Structure

```
movie_recom/
├── app.py                      # Main Streamlit application
├── recommendation_engine.py    # Recommendation algorithms
├── create_sample_dataset.py    # Dataset creation script
├── requirements.txt            # Python dependencies
├── README.md                  # This file
└── data/
    ├── processed_movies.csv   # Movie data with ratings
    └── processed_ratings.csv  # User ratings data
```

## 🎨 UI Features

- **Responsive Design**: Works on desktop and mobile
- **Modern Styling**: Gradient backgrounds and smooth animations
- **Movie Cards**: Beautiful cards with posters and information
- **Loading States**: Spinner indicators during processing
- **Error Handling**: Graceful handling of missing posters
- **Sidebar Information**: Dataset stats and usage instructions

## 🔍 Available Genres

Action, Adventure, Comedy, Crime, Drama, Fantasy, Horror, Mystery, Romance, Sci-Fi, Thriller

## 📈 Performance

- **Fast Loading**: Cached recommendation engine for quick responses
- **Efficient Algorithms**: Optimized similarity calculations
- **Image Caching**: Poster images are cached for better performance
- **Responsive UI**: Smooth interactions with loading indicators

## 🛠️ Customization

### Adding More Movies
1. Edit `create_sample_dataset.py`
2. Add new movies with poster URLs
3. Run the script to regenerate the dataset

### Modifying Recommendations
1. Edit `recommendation_engine.py`
2. Adjust similarity thresholds
3. Modify the number of recommendations

### UI Customization
1. Edit the CSS in `app.py`
2. Modify colors, fonts, and layouts
3. Add new features to the interface

## 🚀 Deployment

### Local Deployment
```bash
streamlit run app.py
```

### Cloud Deployment
The app can be deployed to:
- Streamlit Cloud
- Heroku
- AWS
- Google Cloud Platform

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

If you encounter any issues or have questions, please create an issue in the repository.

---

**Built with ❤️ using Streamlit and Python**


