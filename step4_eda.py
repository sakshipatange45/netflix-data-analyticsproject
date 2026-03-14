# ============================================================
# STEP 4: Exploratory Data Analysis (EDA)
# ============================================================

import pandas as pd

df = pd.read_csv("netflix_cleaned.csv")

# ── 1. Movies vs TV Shows ────────────────────────────────────
print("=" * 50)
print("Content Type Distribution:")
print(df["type"].value_counts())

# ── 2. Top 10 countries producing content ────────────────────
print("\nTop 10 Countries:")
top_countries = (
    df["country"]
    .str.split(", ")
    .explode()
    .value_counts()
    .head(10)
)
print(top_countries)

# ── 3. Top 10 genres ─────────────────────────────────────────
print("\nTop 10 Genres:")
top_genres = (
    df["listed_in"]
    .str.split(", ")
    .explode()
    .value_counts()
    .head(10)
)
print(top_genres)

# ── 4. Content added per year ────────────────────────────────
print("\nContent Added Per Year:")
print(df["year_added"].value_counts().sort_index())

# ── 5. Rating distribution ───────────────────────────────────
print("\nRating Distribution:")
print(df["rating"].value_counts())

# ── 6. Top 10 Directors ──────────────────────────────────────
print("\nTop 10 Directors (excluding Unknown):")
top_directors = (
    df[df["director"] != "Unknown"]["director"]
    .value_counts()
    .head(10)
)
print(top_directors)

# ── 7. Average movie duration ────────────────────────────────
movies = df[df["type"] == "Movie"]
print(f"\nAverage Movie Duration: {movies['duration_int'].mean():.1f} minutes")
print(f"Shortest Movie: {movies['duration_int'].min()} minutes")
print(f"Longest Movie:  {movies['duration_int'].max()} minutes")

# ── 8. TV Show seasons ───────────────────────────────────────
shows = df[df["type"] == "TV Show"]
print(f"\nAverage TV Show Seasons: {shows['duration_int'].mean():.1f}")
print(f"Most Seasons in a Show: {shows['duration_int'].max()}")
