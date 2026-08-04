import streamlit as st
from services.restaurant_service import RestaurantService
import pandas as pd

def render_sidebar():
    st.sidebar.title("🍔 Preferences")
    
    restaurant_service = RestaurantService()
    df = restaurant_service.get_restaurants()
    
    cities = df['city'].dropna().unique().tolist()
    cities.insert(0, "All")
    
    all_cuisines = set()
    for cuisines_str in df['cuisine'].dropna():
        for cuisine in str(cuisines_str).split(';'):
            if cuisine.strip():
                all_cuisines.add(cuisine.strip())
            
    cuisine_list = sorted(list(all_cuisines))
    cuisine_list.insert(0, "All")

    selected_city = st.sidebar.selectbox("🌆 Select City", cities)
    selected_cuisine = st.sidebar.selectbox("🍕 Select Cuisine", cuisine_list)
    
    max_budget = st.sidebar.slider("💰 Max Budget (₹)", min_value=100, max_value=5000, value=1500, step=100)
    min_rating = st.sidebar.slider("⭐ Minimum Rating", min_value=1.0, max_value=5.0, value=3.5, step=0.1)
    
    top_n = st.sidebar.number_input("📋 Number of Recommendations", min_value=1, max_value=20, value=10)
    
    st.sidebar.markdown("---")
    recommend_btn = st.sidebar.button("🔍 Recommend Now", width='stretch', type="primary")
    
    city_filter = "" if selected_city == "All" else selected_city
    cuisine_filter = "" if selected_cuisine == "All" else selected_cuisine
    
    return {
        "city": city_filter,
        "cuisine": cuisine_filter,
        "budget": float(max_budget),
        "min_rating": float(min_rating),
        "top_n": int(top_n),
        "clicked": recommend_btn
    }
