# ============================================================
# STEP 5: Visualizations
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from wordcloud import WordCloud

# ── Setup ────────────────────────────────────────────────────
df = pd.read_csv("netflix_cleaned.csv")
sns.set_theme(style="darkgrid")
NETFLIX_RED = "#E50914"
DARK_BG = "#141414"
plt.rcParams.update({
    "figure.facecolor": DARK_BG,
    "axes.facecolor": "#1e1e1e",
    "axes.edgecolor": "#444",
    "axes.labelcolor": "white",
    "xtick.color": "white",
    "ytick.color": "white",
    "text.color": "white",
    "grid.color": "#333"
})


# ── 1. Movies vs TV Shows (Pie) ──────────────────────────────
fig, ax = plt.subplots(figsize=(6, 6), facecolor=DARK_BG)
counts = df["type"].value_counts()
ax.pie(counts, labels=counts.index, autopct="%1.1f%%",
       colors=[NETFLIX_RED, "#b81d24"], startangle=140,
       textprops={"color": "white", "fontsize": 13})
ax.set_title("Movies vs TV Shows", color="white", fontsize=16, pad=20)
plt.tight_layout()
plt.savefig("plot1_type_distribution.png", dpi=150)
plt.show()
print("✅ Saved: plot1_type_distribution.png")


# ── 2. Top 10 Countries (Bar) ────────────────────────────────
top_countries = (
    df["country"].str.split(", ").explode()
    .value_counts()
    .drop("Unknown", errors="ignore")
    .head(10)
)
fig, ax = plt.subplots(figsize=(10, 6), facecolor=DARK_BG)
bars = ax.barh(top_countries.index[::-1], top_countries.values[::-1], color=NETFLIX_RED)
ax.bar_label(bars, color="white", padding=4)
ax.set_title("Top 10 Content-Producing Countries", color="white", fontsize=15)
ax.set_xlabel("Number of Titles", color="white")
plt.tight_layout()
plt.savefig("plot2_top_countries.png", dpi=150)
plt.show()
print("✅ Saved: plot2_top_countries.png")


# ── 3. Content Added Per Year (Line) ────────────────────────
yearly = df["year_added"].value_counts().sort_index()
yearly = yearly[yearly.index >= 2010]  # Focus from 2010+
fig, ax = plt.subplots(figsize=(10, 5), facecolor=DARK_BG)
ax.plot(yearly.index, yearly.values, color=NETFLIX_RED, linewidth=2.5, marker="o")
ax.fill_between(yearly.index, yearly.values, alpha=0.2, color=NETFLIX_RED)
ax.set_title("Content Added to Netflix Per Year", color="white", fontsize=15)
ax.set_xlabel("Year", color="white")
ax.set_ylabel("Number of Titles", color="white")
ax.xaxis.set_major_locator(mticker.MaxNLocator(integer=True))
plt.tight_layout()
plt.savefig("plot3_content_per_year.png", dpi=150)
plt.show()
print("✅ Saved: plot3_content_per_year.png")


# ── 4. Top 10 Genres (Horizontal Bar) ───────────────────────
top_genres = (
    df["listed_in"].str.split(", ").explode()
    .value_counts()
    .head(10)
)
fig, ax = plt.subplots(figsize=(10, 6), facecolor=DARK_BG)
colors = [NETFLIX_RED if i == 0 else "#b81d24" for i in range(len(top_genres))]
bars = ax.barh(top_genres.index[::-1], top_genres.values[::-1], color=colors[::-1])
ax.bar_label(bars, color="white", padding=4)
ax.set_title("Top 10 Genres on Netflix", color="white", fontsize=15)
ax.set_xlabel("Number of Titles", color="white")
plt.tight_layout()
plt.savefig("plot4_top_genres.png", dpi=150)
plt.show()
print("✅ Saved: plot4_top_genres.png")


# ── 5. Rating Distribution (Count Plot) ─────────────────────
rating_order = (
    df[df["rating"] != "Not Rated"]["rating"]
    .value_counts().index.tolist()
)
fig, ax = plt.subplots(figsize=(10, 5), facecolor=DARK_BG)
sns.countplot(
    data=df[df["rating"] != "Not Rated"],
    x="rating", order=rating_order,
    palette=["#E50914", "#b81d24", "#a0191f", "#8a1418",
             "#741013", "#5e0b0d", "#490708", "#330405",
             "#1e0102"],
    ax=ax
)
ax.set_title("Content Rating Distribution", color="white", fontsize=15)
ax.set_xlabel("Rating", color="white")
ax.set_ylabel("Count", color="white")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("plot5_rating_distribution.png", dpi=150)
plt.show()
print("✅ Saved: plot5_rating_distribution.png")


# ── 6. Monthly Content Added (Heatmap) ──────────────────────
month_order = ["January","February","March","April","May","June",
               "July","August","September","October","November","December"]
df["month_name"] = pd.Categorical(df["month_name"], categories=month_order, ordered=True)
pivot = df.groupby(["year_added", "month_name"]).size().unstack(fill_value=0)
pivot = pivot[pivot.index >= 2015]  # Last few years

fig, ax = plt.subplots(figsize=(14, 6), facecolor=DARK_BG)
sns.heatmap(pivot, cmap="Reds", linewidths=0.5, ax=ax,
            annot=True, fmt="d", cbar_kws={"label": "Titles Added"})
ax.set_title("Monthly Content Additions Heatmap (2015+)", color="white", fontsize=15)
ax.set_xlabel("Month", color="white")
ax.set_ylabel("Year", color="white")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("plot6_monthly_heatmap.png", dpi=150)
plt.show()
print("✅ Saved: plot6_monthly_heatmap.png")


# ── 7. Movie Duration Distribution (Histogram) ──────────────
movies = df[(df["type"] == "Movie") & (df["duration_int"].notna())]
fig, ax = plt.subplots(figsize=(10, 5), facecolor=DARK_BG)
ax.hist(movies["duration_int"], bins=40, color=NETFLIX_RED, edgecolor="black", alpha=0.85)
ax.axvline(movies["duration_int"].mean(), color="white", linestyle="--",
           label=f'Mean: {movies["duration_int"].mean():.0f} min')
ax.set_title("Movie Duration Distribution", color="white", fontsize=15)
ax.set_xlabel("Duration (minutes)", color="white")
ax.set_ylabel("Number of Movies", color="white")
ax.legend(facecolor="#1e1e1e", labelcolor="white")
plt.tight_layout()
plt.savefig("plot7_movie_duration.png", dpi=150)
plt.show()
print("✅ Saved: plot7_movie_duration.png")


# ── 8. Word Cloud from Descriptions ─────────────────────────
text = " ".join(df["description"].dropna().tolist())
wc = WordCloud(
    width=1200, height=600,
    background_color="black",
    colormap="Reds",
    max_words=150
).generate(text)
fig, ax = plt.subplots(figsize=(14, 7), facecolor=DARK_BG)
ax.imshow(wc, interpolation="bilinear")
ax.axis("off")
ax.set_title("Most Common Words in Netflix Descriptions", color="white", fontsize=16)
plt.tight_layout()
plt.savefig("plot8_wordcloud.png", dpi=150)
plt.show()
print("✅ Saved: plot8_wordcloud.png")
