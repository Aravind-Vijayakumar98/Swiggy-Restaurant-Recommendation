import pandas as pd
from config.settings import RAW_DATA_PATH, CLEANED_DATA_PATH
import os

def clean_data(input_path: str = RAW_DATA_PATH, output_path: str = CLEANED_DATA_PATH) -> pd.DataFrame:
    df = pd.read_csv(input_path)
    
    # 1. Remove duplicate restaurants
    df = df.drop_duplicates(subset=['id'], keep='first')
    
    # 2. Handle missing values
    df = df.dropna(subset=['name', 'city', 'rating', 'cost', 'cuisine'])
    
    # 3. Remove invalid ratings (rating should be between 1 and 5)
    df = df[(df['rating'] >= 1) & (df['rating'] <= 5)]
    
    # 4. Remove invalid costs
    df = df[df['cost'] > 0]
    
    # 5. Standardize cuisine names (strip, title)
    df['cuisine'] = df['cuisine'].apply(lambda x: ";".join(sorted([c.strip().title() for c in str(x).split(';')])))
    
    # 6. Standardize city names
    df['city'] = df['city'].str.strip().str.title()
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    return df

if __name__ == "__main__":
    clean_data()
