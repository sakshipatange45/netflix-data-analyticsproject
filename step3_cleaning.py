# ============================================================
# STEP 3: Data Cleaning
# ============================================================

import pandas as pd

df = pd.read_csv("netflix_titles.csv")

print("Missing values BEFORE cleaning:")
print(df.isnull().sum())

# ── 1. Fill missing values ──────────────────────────────────
df["director"].fillna("Unknown", inplace=True)
df["cast"].fillna("Unknown", inplace=True)
df["country"].fillna("Unknown", inplace=True)
df["rating"].fillna("Not Rated", inplace=True)
df["duration"].fillna("Unknown", inplace=True)

# ── 2. Drop rows where date_added is missing (very few) ─────
df.dropna(subset=["date_added"], inplace=True)

# ── 3. Clean & parse date_added ─────────────────────────────
df["date_added"] = df["date_added"].str.strip()
df["date_added"] = pd.to_datetime(df["date_added"])
df["year_added"] = df["date_added"].dt.year
df["month_added"] = df["date_added"].dt.month
df["month_name"] = df["date_added"].dt.strftime("%B")

# ── 4. Extract numeric duration ─────────────────────────────
# For Movies: extract minutes (e.g., "90 min" → 90)
# For TV Shows: extract seasons (e.g., "2 Seasons" → 2)
df["duration_int"] = df["duration"].str.extract(r"(\d+)").astype(float)

print("\nMissing values AFTER cleaning:")
print(df.isnull().sum())

print("\nSample cleaned data:")
print(df[["title", "type", "date_added", "year_added", "month_name", "duration_int"]].head(10))

# Save cleaned data for later steps
df.to_csv("netflix_cleaned.csv", index=False)
print("\n✅ Cleaned data saved to: netflix_cleaned.csv")
