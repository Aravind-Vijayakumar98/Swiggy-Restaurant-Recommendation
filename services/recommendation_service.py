import pandas as pd
from services.restaurant_service import RestaurantService
from services.ranking_service import RankingService
from models.recommendation_model import RecommendationModel
from preprocessing.encoder import CategoricalEncoder
from config.settings import ENCODER_MODEL_PATH
import os

class RecommendationService:
    def __init__(self):
        self.restaurant_service = RestaurantService()
        self.ranking_service = RankingService()
        self.model = RecommendationModel()
        
    def generate_user_profile(self, city: str, cuisine: str, budget: float, min_rating: float) -> pd.DataFrame:
        encoder = CategoricalEncoder.load(ENCODER_MODEL_PATH)
        dummy_df = pd.DataFrame([{
            'city': city,
            'cuisine': cuisine
        }])
        encoded_cats = encoder.transform(dummy_df, ['city', 'cuisine'])
        
        scaled_rating = (min_rating - 1) / 4.0 if min_rating >= 1 else 0.5
        scaled_cost = min((budget - 100) / 4900.0, 1.0) if budget > 100 else 0.0
        scaled_popularity = 1.0 
        
        user_num = pd.DataFrame([{
            'rating': max(0.0, min(1.0, scaled_rating)),
            'rating_count': scaled_popularity,
            'cost': max(0.0, scaled_cost)
        }])
        
        user_vector = pd.concat([user_num, encoded_cats], axis=1)
        expected_cols = self.model.features_df.columns
        for col in expected_cols:
            if col not in user_vector.columns:
                user_vector[col] = 0.0
                
        return user_vector[expected_cols]

    def recommend(self, city: str, cuisine: str, budget: float, min_rating: float, top_n: int = 10):
        filtered_df = self.restaurant_service.filter_base_rules(city, cuisine, budget, min_rating)
        
        if filtered_df.empty:
            return filtered_df
            
        user_profile = self.generate_user_profile(city, cuisine, budget, min_rating)
        sim_df = self.model.calculate_similarity(user_profile)
        ranked = self.ranking_service.rank_restaurants(filtered_df, sim_df, budget)
        
        return ranked.head(top_n)
