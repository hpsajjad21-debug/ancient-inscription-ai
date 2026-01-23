"""
Compatibility wrapper for Streamlit Cloud
This file redirects to the main app in ancient_inscription_ai/app.py
"""
import sys
import os

# Add parent directory to path
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, parent_dir)

# Import the actual app from the new location
from ancient_inscription_ai.app import *
