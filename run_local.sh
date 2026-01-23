#!/bin/bash
# Script to run the app locally for testing

echo "🚀 Starting Streamlit app..."
cd /workspaces/ancient-inscription-ai

# Activate virtual environment
source .venv/bin/activate

# Install requirements
echo "📦 Installing requirements..."
pip install -q -r requirements.txt

# Run the app
echo "▶️  Running the app on http://localhost:8501"
streamlit run ancient_inscription_ai/app.py
