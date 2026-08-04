import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from preprocessing.encoder import CategoricalEncoder
from config.settings import ENCODER_MODEL_PATH, ENCODED_DATA_PATH

class RecommendationModel:
    def __init__(self):
        self.encoder = CategoricalEncoder.load(ENCODER_MODEL_PATH)
        self.encoded_df = pd.read_csv(ENCODED_DATA_PATH)
        self.restaurant_ids = self.encoded_df['id'].values
        self.features_df = self.encoded_df.drop(columns=['id'])
        
    def calculate_similarity(self, user_preferences: pd.DataFrame) -> pd.DataFrame:
        """
        Receives user preferences correctly formatted as a DataFrame (after scaling/encoding).
        Calculates cosine similarity to all restaurants.
        """
        if user_preferences.empty or user_preferences.shape[1] != self.features_df.shape[1]:
            raise ValueError("User preferences must mirror the feature columns of encoded data.")
            
        sim_scores = cosine_similarity(self.features_df, user_preferences)
        
        sim_df = pd.DataFrame({
            'id': self.restaurant_ids,
            'similarity': sim_scores.flatten()
        })
        return sim_df
