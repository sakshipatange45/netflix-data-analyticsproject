# ============================================================
# STEP 2: Load & Explore Netflix Dataset
# ============================================================

import pandas as pd

# Load the dataset
df = pd.read_csv("netflix_titles.csv")

# ── Basic Info ──────────────────────────────────────────────
print("=" * 50)
print("SHAPE (rows, columns):", df.shape)
print("=" * 50)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nFIRST 5 ROWS:")
print(df.head())

print("\nDATA TYPES:")
print(df.dtypes)

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nBASIC STATISTICS:")
print(df.describe(include="all"))
