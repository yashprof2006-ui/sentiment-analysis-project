import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📊 Social Media Sentiment & Trend Prediction")

# Load dataset
df = pd.read_csv("social_media_dataset_10000.csv")

# Convert date
df['date'] = pd.to_datetime(df['date'])

# Sidebar filter
hashtag = st.sidebar.selectbox("Select Hashtag", df['hashtag'].unique())

filtered_df = df[df['hashtag'] == hashtag]

# Sentiment distribution
st.subheader("Sentiment Distribution")
st.bar_chart(filtered_df['sentiment'].value_counts())

# Trend over time
st.subheader("Trend Over Time")
trend = filtered_df.groupby('date')['sentiment_score'].mean()
st.line_chart(trend)

# Show data
if st.checkbox("Show Raw Data"):
    st.write(filtered_df.head()) 