import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')
MODELS_DIR = os.path.join(BASE_DIR, 'models')

RAW_DATA_PATH = os.path.join(DATA_DIR, 'restaurant.csv')
CLEANED_DATA_PATH = os.path.join(DATA_DIR, 'cleaned_data.csv')
ENCODED_DATA_PATH = os.path.join(DATA_DIR, 'encoded_data.csv')

ENCODER_MODEL_PATH = os.path.join(MODELS_DIR, 'encoder.pkl')
SIMILARITY_MODEL_PATH = os.path.join(MODELS_DIR, 'similarity.pkl')
