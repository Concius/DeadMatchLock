"""Project-wide configuration and constants."""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Paths
PROJECT_ROOT = Path(__file__).parent.parent.parent
DATA_RAW_DIR = PROJECT_ROOT / os.getenv("DATA_RAW_DIR", "data/raw")
DATA_PROCESSED_DIR = PROJECT_ROOT / os.getenv("DATA_PROCESSED_DIR", "data/processed")
DATA_GRAPHS_DIR = PROJECT_ROOT / os.getenv("DATA_GRAPHS_DIR", "data/graphs")

# API
DEADLOCK_API_BASE_URL = os.getenv("DEADLOCK_API_BASE_URL", "https://api.deadlock-api.com")
DEADLOCK_API_KEY = os.getenv("DEADLOCK_API_KEY", "")

# W&B
WANDB_PROJECT = os.getenv("WANDB_PROJECT", "DeadMatchLock")

# Ensure directories exist
for d in [DATA_RAW_DIR, DATA_PROCESSED_DIR, DATA_GRAPHS_DIR]:
    d.mkdir(parents=True, exist_ok=True)
