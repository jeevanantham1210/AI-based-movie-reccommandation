#!/bin/bash

# Movie Recommendation System - Run Script

echo "🎬 Starting Movie Recommendation System..."
echo "=========================================="

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Create dataset if it doesn't exist
if [ ! -f "data/processed_movies.csv" ]; then
    echo "Creating sample dataset..."
    python create_sample_dataset.py
fi

# Run the Streamlit app
echo "Starting Streamlit application..."
echo "The app will be available at: http://localhost:8501"
echo "Press Ctrl+C to stop the application"
echo ""

streamlit run app.py


