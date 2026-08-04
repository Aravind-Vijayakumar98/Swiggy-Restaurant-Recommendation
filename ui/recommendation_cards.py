import streamlit as st
from utils.helper import get_image_placeholder, format_currency, format_rating

def render_restaurant_card(row):
    with st.container():
        cols = st.columns([1, 3])
        
        with cols[0]:
            st.image(get_image_placeholder(row['name']), width='stretch')
            
        with cols[1]:
            st.subheader(f"🍽️ {row['name']}")
            st.caption(f"📍 {row['city']} • {row['address']}")
            
            st.markdown(f"**Cuisine:** {row['cuisine']}")
            st.markdown(f"*{format_rating(row['rating'])}* ({int(row['rating_count'])} reviews) | **Cost for two:** {format_currency(row['cost'])}")
            
            if 'recommendation_score' in row and 'similarity' in row:
                st.info(f"✨ Recommendation Score: {row['recommendation_score']:.2f} | Similarity: {row['similarity']:.2f}")
                
            btn_cols = st.columns(2)
            with btn_cols[0]:
                st.link_button("Open Swiggy", row.get('link', '#'), type="primary", width='stretch')
            with btn_cols[1]:
                if st.button(f"View Menu", key=f"menu_{row['id']}", width='stretch'):
                    pass
                
            if st.session_state.get(f"menu_{row['id']}", False):
                st.write(f"**Menu Highlights:** {row.get('menu', 'Not Available')}")
                
        st.markdown("---")
