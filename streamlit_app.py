# streamlit_app.py
# --------------------------------------------------------
# COVID-19 Research Metadata Dashboard
# Author: Timothy Gaius Odhiambo
# Description: A simple Streamlit app for analyzing and visualizing
# COVID-19 research papers dataset (metadata.csv)
# --------------------------------------------------------

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# -------------------- DATA LOADING --------------------
@st.cache_data
def load_data():
    # Load dataset (ensure metadata.csv is in the same folder)
    df = pd.read_csv("metadata.csv")
    
    # Convert date columns to datetime
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    
    # Extract year for analysis
    df['year'] = df['publish_time'].dt.year
    
    # Add abstract word count column (if available)
    df['abstract_word_count'] = df['abstract'].astype(str).apply(lambda x: len(x.split()))
    
    return df

# Load the dataset
df = load_data()

# -------------------- APP LAYOUT --------------------
st.title("🦠 COVID-19 Research Metadata Dashboard")
st.markdown("Explore publication trends, journals, and word patterns in COVID-19 research papers.")

# Show sample of data
st.subheader("📋 Sample Data")
st.dataframe(df.head())

# -------------------- ANALYSIS SECTION --------------------
st.subheader("📅 Publications Over Time")
pubs_per_year = df['year'].value_counts().sort_index()

# Plot publications per year
fig, ax = plt.subplots()
pubs_per_year.plot(kind='bar', ax=ax)
ax.set_xlabel("Year")
ax.set_ylabel("Number of Publications")
ax.set_title("Publications by Year")
st.pyplot(fig)

# -------------------- TOP JOURNALS --------------------
st.subheader("🏛️ Top Publishing Journals")
top_journals = df['journal'].value_counts().head(10)

fig, ax = plt.subplots()
top_journals.plot(kind='bar', ax=ax)
ax.set_xlabel("Journal")
ax.set_ylabel("Number of Papers")
ax.set_title("Top 10 Journals Publishing COVID-19 Papers")
st.pyplot(fig)

# -------------------- WORD CLOUD --------------------
st.subheader("🗞️ Most Frequent Words in Paper Titles")
titles = ' '.join(df['title'].dropna().astype(str).tolist())
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(titles)

fig, ax = plt.subplots(figsize=(10, 5))
ax.imshow(wordcloud, interpolation='bilinear')
ax.axis("off")
st.pyplot(fig)

# -------------------- REFLECTION --------------------
st.markdown("### 💭 Reflection")
st.write("""
This dashboard provides a quick overview of COVID-19 research activity.
It highlights publication trends, identifies key journals, and visualizes
common words in paper titles to reveal focus areas in the research community.
""")
