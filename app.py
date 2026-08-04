import streamlit as st
from ui.sidebar import render_sidebar
from ui.home import render_home
from ui.recommendation_cards import render_restaurant_card
from services.recommendation_service import RecommendationService
import pandas as pd
import math

st.set_page_config(
    page_title="Restaurant Recommendation System",
    page_icon="🍔",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    div[data-testid="stMetricValue"] {
        font-size: 2rem;
        color: #FF5A5F;
    }
    .stButton>button {
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)

def main():
    prefs = render_sidebar()
    
    if prefs["clicked"]:
        st.title("🎯 Your Curated Recommendations")
        recommender = RecommendationService()
        
        with st.spinner("Finding the best matches..."):
            try:
                results = recommender.recommend(
                    city=prefs["city"],
                    cuisine=prefs["cuisine"],
                    budget=prefs["budget"],
                    min_rating=prefs["min_rating"],
                    top_n=prefs["top_n"]
                )
                
                if results.empty or len(results) == 0:
                    st.warning("No restaurants found matching your criteria. Try loosening your filters!")
                else:
                    st.success(f"Found {len(results)} personalized recommendations for you!")
                    
                    csv = results.to_csv(index=False).encode('utf-8')
                    st.download_button(
                        label="📥 Download Results as CSV",
                        data=csv,
                        file_name='restaurant_recommendations.csv',
                        mime='text/csv',
                    )
                    
                    for _, row in results.iterrows():
                        render_restaurant_card(row)
                        
            except Exception as e:
                st.error(f"Error generating recommendations: {e}")
    else:
        render_home()

if __name__ == "__main__":
    main()
