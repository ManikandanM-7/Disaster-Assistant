import os
from pathlib import Path

# Load .env if present
try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).parent / '.env')
except ImportError:
    pass

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'disaster-assistant-secret-key-2026')
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', '')
    BASE_DIR = Path(__file__).parent
    MODEL_PATH = str(BASE_DIR / 'model' / 'disaster_model.pkl')
    DATASET_PATH = str(BASE_DIR / 'data' / 'disaster_dataset.csv')
    CHARTS_DIR = str(BASE_DIR / 'static' / 'charts')
    DEBUG = True
