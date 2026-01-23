"""
Root-level entry point for the Nabu AI application
Redirects to the main application in ancient_inscription_ai/app.py
"""
import sys
import os

# Add the current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import and expose all functions from the main app
from ancient_inscription_ai.app import *

