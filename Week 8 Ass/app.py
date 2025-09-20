# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import re
from wordcloud import WordCloud

st.set_page_config(page_title="CORD-19 Data Explorer", layout="wide")
st.title("CORD-19 Data Explorer")
st.write("Interactive exploration of COVID-19 research papers")

# Load data safely
@st.cache_data
def load_data(file_path):
    try:
        df = pd.read_csv(file_path, low_memory=False, on_bad_lines='skip', encoding='utf-8')
        df = df.dropna(subset=['title', 'publish_time'])
        df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
        df = df.dropna(subset=['publish_time'])
        if df.empty:
            return pd.DataFrame()
        df['year'] = df['publish_time'].dt.year
        df['journal'] = df['journal'].fillna('Unknown')
        df['abstract'] = df['abstract'].fillna('')
        df['abstract_word_count'] = df['abstract'].apply(lambda x: len(str(x).split()))
        return df
    except FileNotFoundError:
        st.error(f"File {file_path} not found.")
        return pd.DataFrame()
    except Exception as e:
        st.error(f"Error loading dataset: {e}")
        return pd.DataFrame()

df = load_data("metadata.csv")
if df.empty:
    st.stop()

# Ensure year column exists
if 'year' in df.columns and df['year'].notnull().any():
    min_year = int(df['year'].min())
    max_year = int(df['year'].max())
else:
    st.error("No valid year data available.")
    st.stop()

# Year slider
year_range = st.slider("Select publication year range", min_year, max_year, (min_year, max_year))
filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# Visualizations
st.subheader("Publications by Year")
st.bar_chart(filtered['year'].value_counts().sort_index())

st.subheader("Top 10 Journals")
st.bar_chart(filtered['journal'].value_counts().head(10))

st.subheader("Sample Papers")
st.dataframe(filtered[['title', 'journal', 'publish_time']].head(10))

st.subheader("Word Cloud of Paper Titles")
all_titles = ' '.join(filtered['title'].astype(str).dropna()).lower()
words = re.findall(r'\b\w+\b', all_titles)
word_counts = Counter(words)
wc = WordCloud(width=800, height=400, background_color='white').generate_from_frequencies(word_counts)
fig, ax = plt.subplots(figsize=(12,6))
ax.imshow(wc, interpolation='bilinear')
ax.axis('off')
st.pyplot(fig)

st.subheader("Distribution of Abstract Word Counts")
fig2, ax2 = plt.subplots(figsize=(10,5))
sns.histplot(filtered['abstract_word_count'], bins=50, color='skyblue', ax=ax2)
ax2.set_xlabel("Number of Words in Abstract")
ax2.set_ylabel("Frequency")
st.pyplot(fig2)
