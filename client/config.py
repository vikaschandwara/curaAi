"""
=========================================================
                CuraAI Configuration
=========================================================

This module loads environment variables for the frontend.

Keeping configuration centralized makes it easy to switch
between local development and production without changing
the application code.
"""

import os

from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

# Backend API URL
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")