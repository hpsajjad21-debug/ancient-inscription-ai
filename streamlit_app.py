"""
Streamlit app entry point for ancient inscription AI
"""
import sys
import os

# Add the app directory to path
app_dir = os.path.join(os.path.dirname(__file__), 'ancient_inscription_ai')
sys.path.insert(0, app_dir)

# Import and run the main app
from app import *
