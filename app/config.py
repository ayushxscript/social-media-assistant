import os
from dotenv import load_dotenv

# read the values from the .env file
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.6-flash")
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///social_media.db")

# how long to wait for Gemini before giving up
LLM_TIMEOUT_SECONDS = 120
from pathlib import Path

# folders and files used by the sentiment model
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "raw" / "sentiment.csv"
MODEL_PATH = BASE_DIR / "artifacts" / "sentiment_model.joblib"
EVALUATION_PATH = BASE_DIR / "artifacts" / "sentiment_evaluation.txt"