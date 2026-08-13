import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'disaster-assistant-secret-key-2026')
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', '')
    MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model', 'disaster_model.pkl')
    DATASET_PATH = os.path.join(os.path.dirname(__file__), 'data', 'disaster_dataset.csv')
    CHARTS_DIR = os.path.join(os.path.dirname(__file__), 'static', 'charts')
    DEBUG = True
