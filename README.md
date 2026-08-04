# Swiggy Restaurant Recommendation System 🍔

A robust, machine-learning-powered restaurant recommendation engine built with Python, Scikit-Learn, Pandas, and Streamlit.

## Features
- **Recommendation Engine**: Cosine Similarity-based engine utilizing One-Hot Encoded text features and normalized numeric ratings/costs.
- **Modern UI**: Streamlit application rendering an interactive sidebar, analytics charts, and beautiful restaurant cards.
- **Smart Filtering**: Applies strict business rules for filtering out bad results before ranking them dynamically.

## Installation 

1. **Clone the repository.**
2. **Setup Environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. **Data Preparation**: Process the raw dataset to generate encoding artifacts logic. Run this inside the `restaurant_recommendation` folder:
   ```bash
   export PYTHONPATH="$(pwd)"
   python -m preprocessing.feature_engineering
   ```
4. **Run the Application**:
   ```bash
   streamlit run app.py
   ```
