import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from preprocessing.clean_data import clean_data
from preprocessing.encoder import CategoricalEncoder
from config.settings import CLEANED_DATA_PATH, ENCODED_DATA_PATH, ENCODER_MODEL_PATH
import os

def engineer_features():
    # Load cleaned data
    if not os.path.exists(CLEANED_DATA_PATH):
        df = clean_data()
    else:
        df = pd.read_csv(CLEANED_DATA_PATH)
        
    # Scale numerical columns
    scaler = MinMaxScaler()
    numerical_cols = ['rating', 'rating_count', 'cost']
    df_scaled = df.copy()
    df_scaled[numerical_cols] = scaler.fit_transform(df[numerical_cols])
    
    # Encode categorical columns
    categorical_cols = ['city', 'cuisine']
    encoder = CategoricalEncoder()
    encoded_features = encoder.fit_transform(df_scaled, categorical_cols)
    
    # Save encoder
    encoder.save(ENCODER_MODEL_PATH)
    
    # Combine numerical and encoded categorical
    final_df = pd.concat([df_scaled[['id'] + numerical_cols], encoded_features], axis=1)
    
    # Save encoded dataset
    os.makedirs(os.path.dirname(ENCODED_DATA_PATH), exist_ok=True)
    final_df.to_csv(ENCODED_DATA_PATH, index=False)
    
    print(f"Feature engineering completed. Encoded shape: {final_df.shape}")
    return final_df

if __name__ == "__main__":
    engineer_features()
