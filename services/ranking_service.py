import pandas as pd
from utils.constants import WEIGHTS
from sklearn.preprocessing import MinMaxScaler

class RankingService:
    def __init__(self):
        self.weights = WEIGHTS
        
    def rank_restaurants(self, base_df: pd.DataFrame, sim_df: pd.DataFrame, user_budget: float) -> pd.DataFrame:
        if base_df.empty:
            return pd.DataFrame()
            
        merged = pd.merge(base_df, sim_df, on='id', how='inner')
        merged['similarity'] = merged['similarity'].fillna(0)
        
        scaler = MinMaxScaler()
        if len(merged) > 1:
            merged[['rating_scaled', 'popularity_scaled']] = scaler.fit_transform(merged[['rating', 'rating_count']])
        else:
            merged['rating_scaled'] = 1.0
            merged['popularity_scaled'] = 1.0
            
        merged['budget_match'] = 1 - (merged['cost'] / (user_budget if user_budget > 0 else 1))
        merged['budget_match'] = merged['budget_match'].clip(0, 1)
        
        merged['recommendation_score'] = (
            merged['similarity'] * self.weights['similarity'] +
            merged['rating_scaled'] * self.weights['rating'] +
            merged['popularity_scaled'] * self.weights['popularity'] +
            merged['budget_match'] * self.weights['budget']
        )
        
        final_ranked = merged.sort_values(
            by=['recommendation_score', 'rating', 'rating_count'], 
            ascending=[False, False, False]
        )
        
        return final_ranked
