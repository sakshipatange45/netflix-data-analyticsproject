# ============================================================
#  Netflix — Single Dashboard Image (LinkedIn ready)
#  Run: python netflix_dashboard.py
#  Output: netflix_dashboard.png  (1200 x 900 px)
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.patches import FancyBboxPatch
import warnings
warnings.filterwarnings("ignore")

# ── Load & clean ─────────────────────────────────────────────
df = pd.read_csv("netflix_titles.csv")
df["director"].fillna("Unknown", inplace=True)
df["country"].fillna("Unknown", inplace=True)
df["date_added"] = pd.to_datetime(df["date_added"].str.strip(), errors="coerce")
df.dropna(subset=["date_added"], inplace=True)
df["year_added"] = df["date_added"].dt.year
df["duration_int"] = df["duration"].str.extract(r"(\d+)").astype(float)

# ── Derived stats ────────────────────────────────────────────
movies = df[df["type"] == "Movie"]
shows  = df[df["type"] == "TV Show"]

top_countries = (
    df["country"].str.split(", ").explode()
    .value_counts().drop("Unknown", errors="ignore").head(8)
)
top_genres = (
    df["listed_in"].str.split(", ").explode()
    .value_counts().head(8)
)
yearly = df["year_added"].value_counts().sort_index()
yearly = yearly[(yearly.index >= 2015) & (yearly.index <= 2021)]

ratings = df["rating"].value_counts().head(8)

# ── Colour palette ───────────────────────────────────────────
BG      = "#0d0d0d"
CARD    = "#1a1a1a"
RED     = "#E50914"
RED2    = "#b81d24"
WHITE   = "#ffffff"
GRAY    = "#888888"
REDS    = ["#E50914","#c20812","#a0060f","#80050c",
           "#600409","#400306","#ff4444","#ff7777"]

plt.rcParams.update({
    "figure.facecolor":  BG,
    "axes.facecolor":    CARD,
    "axes.edgecolor":    "#333",
    "axes.labelcolor":   GRAY,
    "xtick.color":       GRAY,
    "ytick.color":       GRAY,
    "text.color":        WHITE,
    "grid.color":        "#2a2a2a",
    "font.family":       "DejaVu Sans",
})

# ── Canvas ───────────────────────────────────────────────────
fig = plt.figure(figsize=(16, 12), facecolor=BG)

# Outer grid: header row + metrics row + charts rows
outer = gridspec.GridSpec(
    4, 1,
    figure=fig,
    height_ratios=[0.7, 0.8, 4, 4],
    hspace=0.45,
    left=0.05, right=0.97,
    top=0.96, bottom=0.05,
)

# ── HEADER ───────────────────────────────────────────────────
ax_hdr = fig.add_subplot(outer[0])
ax_hdr.set_facecolor(BG)
for sp in ax_hdr.spines.values(): sp.set_visible(False)
ax_hdr.set_xticks([]); ax_hdr.set_yticks([])

# Red N badge
badge = FancyBboxPatch((0.01, 0.15), 0.055, 0.7,
                       boxstyle="round,pad=0.02",
                       facecolor=RED, edgecolor="none",
                       transform=ax_hdr.transAxes, zorder=3)
ax_hdr.add_patch(badge)
ax_hdr.text(0.037, 0.55, "N", transform=ax_hdr.transAxes,
            ha="center", va="center", fontsize=18,
            fontweight="bold", color=WHITE, zorder=4)

ax_hdr.text(0.075, 0.55, "Netflix Content Analytics Dashboard",
            transform=ax_hdr.transAxes,
            ha="left", va="center", fontsize=18,
            fontweight="bold", color=WHITE)
ax_hdr.text(0.99, 0.55, "Dataset: 8,807 titles  •  2008 – 2021  •  Python / Matplotlib",
            transform=ax_hdr.transAxes,
            ha="right", va="center", fontsize=9, color=GRAY)

# Divider line
ax_hdr.axhline(0.05, color=RED, linewidth=2, xmin=0.0, xmax=1.0)

# ── METRIC CARDS ─────────────────────────────────────────────
metrics_gs = gridspec.GridSpecFromSubplotSpec(
    1, 4, subplot_spec=outer[1], wspace=0.3)

metric_data = [
    ("Total Titles",  f"{len(df):,}",         "Movies + TV Shows"),
    ("Movies",        f"{len(movies):,}",      f"{len(movies)/len(df)*100:.1f}% of catalog"),
    ("TV Shows",      f"{len(shows):,}",       f"{len(shows)/len(df)*100:.1f}% of catalog"),
    ("Avg Movie",     f"{movies['duration_int'].mean():.0f} min", "Average runtime"),
]

for i, (label, value, sub) in enumerate(metric_data):
    ax = fig.add_subplot(metrics_gs[i])
    ax.set_facecolor(CARD)
    for sp in ax.spines.values(): sp.set_color("#333")
    ax.set_xticks([]); ax.set_yticks([])
    ax.text(0.5, 0.72, label, transform=ax.transAxes,
            ha="center", va="center", fontsize=10, color=GRAY)
    ax.text(0.5, 0.42, value, transform=ax.transAxes,
            ha="center", va="center", fontsize=20,
            fontweight="bold", color=WHITE)
    ax.text(0.5, 0.14, sub, transform=ax.transAxes,
            ha="center", va="center", fontsize=9, color=GRAY)

# ── CHARTS ROW 1 ─────────────────────────────────────────────
row1 = gridspec.GridSpecFromSubplotSpec(
    1, 2, subplot_spec=outer[2], wspace=0.35)

# Chart 1: Donut — Movies vs TV Shows
ax1 = fig.add_subplot(row1[0])
sizes  = [len(movies), len(shows)]
labels = [f"Movies\n{len(movies):,}", f"TV Shows\n{len(shows):,}"]
wedges, texts, autotexts = ax1.pie(
    sizes, labels=labels, autopct="%1.1f%%",
    colors=[RED, "#555555"],
    startangle=140, pctdistance=0.75,
    wedgeprops=dict(width=0.55, edgecolor=BG, linewidth=2),
    textprops={"color": WHITE, "fontsize": 10},
)
for at in autotexts: at.set_fontsize(9); at.set_color(WHITE)
ax1.set_title("Content Type Split", color=WHITE, fontsize=12,
              fontweight="bold", pad=10)

# Chart 2: Top 8 Countries
ax2 = fig.add_subplot(row1[1])
bars = ax2.barh(top_countries.index[::-1],
                top_countries.values[::-1],
                color=REDS[::-1], edgecolor="none", height=0.65)
ax2.bar_label(bars, color=WHITE, padding=5, fontsize=8)
ax2.set_title("Top 8 Content-Producing Countries",
              color=WHITE, fontsize=12, fontweight="bold")
ax2.set_xlabel("Number of Titles", color=GRAY, fontsize=9)
ax2.grid(axis="x", alpha=0.3)
ax2.set_xlim(0, top_countries.max() * 1.18)

# ── CHARTS ROW 2 ─────────────────────────────────────────────
row2 = gridspec.GridSpecFromSubplotSpec(
    1, 2, subplot_spec=outer[3], wspace=0.35)

# Chart 3: Titles added per year (line)
ax3 = fig.add_subplot(row2[0])
ax3.plot(yearly.index, yearly.values,
         color=RED, linewidth=2.5, marker="o",
         markersize=6, markerfacecolor=WHITE, markeredgecolor=RED)
ax3.fill_between(yearly.index, yearly.values,
                 alpha=0.15, color=RED)
for x, y in zip(yearly.index, yearly.values):
    ax3.text(x, y + 35, str(y), ha="center",
             color=WHITE, fontsize=8)
ax3.set_title("Titles Added per Year (2015–2021)",
              color=WHITE, fontsize=12, fontweight="bold")
ax3.set_xlabel("Year", color=GRAY, fontsize=9)
ax3.set_ylabel("Titles Added", color=GRAY, fontsize=9)
ax3.set_xticks(yearly.index)
ax3.tick_params(axis="x", rotation=0)
ax3.grid(axis="y", alpha=0.3)

# Chart 4: Top 8 Genres
ax4 = fig.add_subplot(row2[1])
bars4 = ax4.bar(range(len(top_genres)),
                top_genres.values,
                color=REDS, edgecolor="none", width=0.65)
ax4.set_xticks(range(len(top_genres)))
ax4.set_xticklabels(
    [g[:12] + "…" if len(g) > 12 else g for g in top_genres.index],
    rotation=30, ha="right", fontsize=8
)
ax4.bar_label(bars4, color=WHITE, padding=4, fontsize=8)
ax4.set_title("Top 8 Genres on Netflix",
              color=WHITE, fontsize=12, fontweight="bold")
ax4.set_ylabel("Number of Titles", color=GRAY, fontsize=9)
ax4.grid(axis="y", alpha=0.3)
ax4.set_ylim(0, top_genres.max() * 1.15)

# ── Footer ────────────────────────────────────────────────────
fig.text(0.5, 0.01,
         "Data source: Netflix Titles Dataset (Kaggle)  •  Analysis by [Your Name]  •  Tools: Python, Pandas, Matplotlib",
         ha="center", fontsize=8, color=GRAY)

# ── Save ──────────────────────────────────────────────────────
plt.savefig("netflix_dashboard.png",
            dpi=150,
            bbox_inches="tight",
            facecolor=BG)
print("✅ Saved: netflix_dashboard.png  (LinkedIn ready!)")
plt.show()
