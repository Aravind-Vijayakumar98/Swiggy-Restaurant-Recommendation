import streamlit as st
import pandas as pd
from services.restaurant_service import RestaurantService
import plotly.express as px

def render_home():
    st.title("Welcome to Swiggy Recommendation System 🚀")
    st.markdown("Discover the best restaurants tailored just for you based on our advanced similarity engine.")
    
    service = RestaurantService()
    df = service.get_restaurants()
    
    st.markdown("### 📊 Application Statistics")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Restaurants", len(df))
    with col2:
        st.metric("Average Rating", f"{df['rating'].mean():.2f} ⭐")
    with col3:
        st.metric("Average Cost", f"₹{df['cost'].mean():.2f}")
        
    st.markdown("---")
    st.subheader("Top Cities")
    city_counts = df['city'].value_counts().reset_index()
    city_counts.columns = ['City', 'Number of Restaurants']
    fig = px.bar(city_counts.head(10), x='City', y='Number of Restaurants', color='City', title="Restaurants per City")
    st.plotly_chart(fig, width='stretch')
