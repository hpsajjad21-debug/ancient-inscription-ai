"""
Compatibility wrapper for Streamlit Cloud
This file redirects to the main app in ancient_inscription_ai/app.py
"""
import sys
import os

# Get the correct path to the parent directory
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)

# Ensure the parent directory is in the path
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

# Now import everything from the correct location
try:
    from ancient_inscription_ai.app import *
except ImportError as e:
    print(f"Error importing from ancient_inscription_ai.app: {e}")
    # Fallback: add the module directly
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "app", 
        os.path.join(parent_dir, "ancient_inscription_ai", "app.py")
    )
    app_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(app_module)
    # Copy all public attributes
    for attr in dir(app_module):
        if not attr.startswith('_'):
            globals()[attr] = getattr(app_module, attr)

