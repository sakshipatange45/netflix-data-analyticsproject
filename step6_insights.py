# ============================================================
# STEP 6: Final Insights & Summary Report
# ============================================================

import pandas as pd

df = pd.read_csv("netflix_cleaned.csv")

movies = df[df["type"] == "Movie"]
shows  = df[df["type"] == "TV Show"]

total  = len(df)
n_mov  = len(movies)
n_show = len(shows)

top_country = (
    df["country"].str.split(", ").explode()
    .value_counts().drop("Unknown", errors="ignore")
    .idxmax()
)
top_genre = (
    df["listed_in"].str.split(", ").explode()
    .value_counts().idxmax()
)
top_rating = df["rating"].value_counts().idxmax()
peak_year  = df["year_added"].value_counts().idxmax()
avg_movie_dur = movies["duration_int"].mean()

# Best month to release (most content added)
best_month = df["month_name"].value_counts().idxmax()

print("=" * 55)
print("        🎬  NETFLIX DATASET — KEY INSIGHTS")
print("=" * 55)
print(f"  Total Titles          : {total:,}")
print(f"  Movies                : {n_mov:,}  ({n_mov/total*100:.1f}%)")
print(f"  TV Shows              : {n_show:,}  ({n_show/total*100:.1f}%)")
print(f"  Top Producing Country : {top_country}")
print(f"  Most Popular Genre    : {top_genre}")
print(f"  Most Common Rating    : {top_rating}")
print(f"  Peak Year (additions) : {peak_year}")
print(f"  Avg Movie Duration    : {avg_movie_dur:.0f} minutes")
print(f"  Best Month to Release : {best_month}")
print("=" * 55)

# ── Top 5 Directors ──────────────────────────────────────────
top_dirs = (
    df[df["director"] != "Unknown"]["director"]
    .value_counts().head(5)
)
print("\n🎬 Top 5 Most Prolific Directors:")
for i, (name, count) in enumerate(top_dirs.items(), 1):
    print(f"  {i}. {name} — {count} titles")

# ── Top 5 Genres ─────────────────────────────────────────────
top_genres = (
    df["listed_in"].str.split(", ").explode()
    .value_counts().head(5)
)
print("\n🎭 Top 5 Genres:")
for i, (genre, count) in enumerate(top_genres.items(), 1):
    print(f"  {i}. {genre} — {count} titles")

# ── Content growth ───────────────────────────────────────────
y2018 = len(df[df["year_added"] == 2018])
y2019 = len(df[df["year_added"] == 2019])
y2020 = len(df[df["year_added"] == 2020])
print(f"\n📈 Content Added: 2018={y2018} | 2019={y2019} | 2020={y2020}")

print("\n✅ Analysis Complete!")
