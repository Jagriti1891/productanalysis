import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#loadingg dataset
# df = pd.read_csv(
#     r"C:\Users\jagri\Downloads\archive\Playstore_final.csv",
#     on_bad_lines='skip',
#     low_memory=False
# )
df = pd.read_csv(
    r"C:\Users\jagri\Downloads\archive\Playstore_final.csv",
    on_bad_lines='skip'
)

st.sidebar.header("🔍 Filter Apps")

df_clean = df.dropna()
category_list = sorted(
    df_clean['Category'].dropna().astype(str).unique()
)

selected_category = st.sidebar.selectbox(
    "📂 Select Category",
    ["All"] + list(category_list)
)

# Rating dropdown
selected_rating = st.sidebar.slider(
    "⭐ Minimum Rating",
    0.0,
    5.0,
    3.0
)

# Reviews dropdown
selected_reviews = st.sidebar.selectbox(
    "📝 Minimum Reviews",
    [0, 1000, 5000, 10000, 50000]
)

# Sort dropdown
sort_option = st.sidebar.selectbox(
    "📊 Sort Apps By",
    ["Installs", "Rating", "Reviews"]
)

# Number of apps dropdown
top_n = st.sidebar.selectbox(
    "🔝 Number of Apps to Show",
    [5, 10, 15, 20]
)
# -------------------------------------------------
# FILTER DATA
# -------------------------------------------------

filtered_df = df_clean.copy()

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df['Category'] == selected_category
    ]

filtered_df = filtered_df[
    filtered_df['Rating'] >= selected_rating
]

filtered_df = filtered_df[
    filtered_df['Reviews'] >= selected_reviews
]

# -------------------------------------------------
# TITLE
# -------------------------------------------------

st.title("📊 E-Commerce Product Analysis Dashboard")

st.markdown("### Analyze App Ratings, Reviews and Installs")

# -------------------------------------------------
# METRICS
# -------------------------------------------------

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Apps",
    len(filtered_df)
)

col2.metric(
    "Average Rating",
    round(filtered_df['Rating'].mean(), 2)
)

temp_installs = (
    filtered_df['Installs']
    .astype(str)
    .str.replace(',', '', regex=False)
    .str.replace('+', '', regex=False)
)

temp_installs = pd.to_numeric(
    temp_installs,
    errors='coerce'
)

col3.metric(
    "Total Installs",
    f"{temp_installs.sum():,.0f}"
)

# Clean Installs column properly

df_clean = df.dropna()
df_clean['Installs'] = (
    df_clean['Installs']
    .astype(str)
    .str.replace(',', '', regex=False)
    .str.replace('+', '', regex=False)
)

df_clean['Installs'] = pd.to_numeric(
    df_clean['Installs'],
    errors='coerce'
)

# Remove invalid rows

df_clean = df_clean.dropna(subset=['Installs'])

# Convert to integer
df_clean['Installs'] = df_clean['Installs'].astype(int)

# -------------------------------------------------
# DATA PREVIEW
# -------------------------------------------------

st.subheader("📁 Dataset Preview")

st.dataframe(filtered_df.head(top_n))

# -------------------------------------------------
# BAR CHART
# -------------------------------------------------

st.subheader("🏆 Top Categories")

cat_rating = (
    filtered_df.groupby('Category')['Rating']
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(cat_rating)

# -------------------------------------------------
# HISTOGRAM
# -------------------------------------------------

st.subheader("⭐ Ratings Distribution")

fig, ax = plt.subplots(figsize=(8,5))

sns.histplot(filtered_df['Rating'], bins=20, ax=ax)

st.pyplot(fig)

# -------------------------------------------------
# SCATTER PLOT
# -------------------------------------------------

st.subheader("📈 Reviews vs Ratings")

fig2, ax2 = plt.subplots(figsize=(8,5))

sns.scatterplot(
    x='Reviews',
    y='Rating',
    data=filtered_df,
    ax=ax2
)

st.pyplot(fig2)

# -------------------------------------------------
# HEATMAP
# -------------------------------------------------

st.subheader("🔥 Correlation Heatmap")

# Create a temporary clean dataframe
heatmap_df = filtered_df.copy()

# Clean numeric columns properly
heatmap_df['Installs'] = (
    heatmap_df['Installs']
    .astype(str)
    .str.replace(',', '', regex=False)
    .str.replace('+', '', regex=False)
)

heatmap_df['Installs'] = pd.to_numeric(
    heatmap_df['Installs'],
    errors='coerce'
)

heatmap_df['Reviews'] = pd.to_numeric(
    heatmap_df['Reviews'],
    errors='coerce'
)

heatmap_df['Rating'] = pd.to_numeric(
    heatmap_df['Rating'],
    errors='coerce'
)

# Keep only valid rows
heatmap_df = heatmap_df[
    ['Rating', 'Reviews', 'Installs']
].dropna()

# Calculate correlation
corr = heatmap_df.corr()

# Plot
fig3, ax3 = plt.subplots(figsize=(7,5))

sns.heatmap(
    corr,
    annot=True,
    cmap='coolwarm',
    linewidths=1,
    ax=ax3
)

st.pyplot(fig3)