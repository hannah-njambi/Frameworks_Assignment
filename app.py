import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

st.set_page_config(page_title="CORD-19 Data Explorer", layout="wide")
st.title("🦠 CORD-19 Data Explorer")
st.write("Explore COVID-19 research trends using the CORD-19 dataset.")

@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv")
    df = df.dropna(subset=['title', 'publish_time'])
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    df['abstract_word_count'] = df['abstract'].apply(lambda x: len(str(x).split()))
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("Filters")
min_year, max_year = int(df['year'].min()), int(df['year'].max())
year_range = st.sidebar.slider("Select year range", min_year, max_year, (2020, 2021))
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

st.write(f"### Showing results for {year_range[0]}–{year_range[1]}")

# Dataset preview
st.write("#### Sample Data")
st.dataframe(filtered_df.head(10))

# Publications per year
st.write("### Publications per Year")
papers_per_year = filtered_df['year'].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(papers_per_year.index, papers_per_year.values)
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
st.pyplot(fig)

# Top Journals
st.write("### Top 10 Journals Publishing COVID-19 Research")
top_journals = filtered_df['journal'].value_counts().head(10)
fig, ax = plt.subplots()
ax.barh(top_journals.index[::-1], top_journals.values[::-1])
ax.set_xlabel("Number of Papers")
st.pyplot(fig)

# Word Cloud
st.write("### Word Cloud of Paper Titles")
text = " ".join(filtered_df['title'].dropna().tolist())
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
fig, ax = plt.subplots()
ax.imshow(wordcloud, interpolation='bilinear')
ax.axis("off")
st.pyplot(fig)
