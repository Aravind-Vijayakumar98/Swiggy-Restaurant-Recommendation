from sklearn.preprocessing import OneHotEncoder
import pandas as pd
import pickle
from config.settings import ENCODER_MODEL_PATH
import os

class CategoricalEncoder:
    def __init__(self):
        self.encoder = OneHotEncoder(sparse_output=False, handle_unknown='ignore')
        
    def fit_transform(self, df: pd.DataFrame, columns: list) -> pd.DataFrame:
        encoded_array = self.encoder.fit_transform(df[columns])
        encoded_cols = self.encoder.get_feature_names_out(columns)
        encoded_df = pd.DataFrame(encoded_array, columns=encoded_cols, index=df.index)
        return encoded_df
        
    def transform(self, df: pd.DataFrame, columns: list) -> pd.DataFrame:
        encoded_array = self.encoder.transform(df[columns])
        encoded_cols = self.encoder.get_feature_names_out(columns)
        encoded_df = pd.DataFrame(encoded_array, columns=encoded_cols, index=df.index)
        return encoded_df

    def save(self, filepath: str = ENCODER_MODEL_PATH):
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'wb') as f:
            pickle.dump(self, f)
            
    @staticmethod
    def load(filepath: str = ENCODER_MODEL_PATH):
        with open(filepath, 'rb') as f:
            return pickle.load(f)
