import pandas as pd
from config.settings import CLEANED_DATA_PATH, RAW_DATA_PATH
import os

class RestaurantService:
    def __init__(self):
        if os.path.exists(CLEANED_DATA_PATH):
            self.df = pd.read_csv(CLEANED_DATA_PATH)
        else:
            self.df = pd.read_csv(RAW_DATA_PATH)
            
    def get_restaurants(self):
        return self.df
        
    def filter_base_rules(self, city: str, cuisine: str, max_budget: float, min_rating: float) -> pd.DataFrame:
        """
        Applies business rules: city match, cost within budget, rating >= min_rating
        """
        filtered = self.df.copy()
        if city:
            filtered = filtered[filtered['city'].str.lower() == city.lower()]
            
        if max_budget:
            filtered = filtered[filtered['cost'] <= max_budget]
            
        if min_rating:
            filtered = filtered[filtered['rating'] >= min_rating]
            
        if cuisine and cuisine.lower() != 'all':
            filtered = filtered[filtered['cuisine'].str.lower().str.contains(cuisine.lower(), na=False)]
            
        return filtered
