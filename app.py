import streamlit as st
import pandas as pd
import os
st.set_page_config(page_title="Fake News Detector", page_icon="📰", layout="wide")
st.title("📰 Fake News Detection System")
st.sidebar.title("Navigation")
page = st.sidebar.radio("Choose a page:", ["Home", "Predict News", "Model Performance", "About"])
if page == "Home":
    st.subheader("Welcome to Fake News Detection")
    st.write("This app uses Machine Learning to detect fake news articles.")
    col1, col2, col3 = st.columns(3)
    col1.metric("Models", 5)
    col2.metric("Dataset", "10 articles")
    col3.metric("Accuracy", "80-95%")
