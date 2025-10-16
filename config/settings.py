"""Configuration settings for the application."""

import os
from pathlib import Path

# Paths
ROOT_DIR = Path(__file__).parent.parent
DATA_DIR = ROOT_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
RESULTS_DIR = DATA_DIR / "results"

# API Keys
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Trust Configuration
INITIAL_TRUST_LEVEL = 0.5
TRUST_DECAY_RATE = 0.05

# Validation Configuration
PREDICTION_CONFIDENCE_THRESHOLD = 0.8
