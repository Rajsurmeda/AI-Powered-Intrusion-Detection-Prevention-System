
import pandas as pd
from pathlib import Path

# Dataset path
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "AI_IDS_IPS_Synthetic_Network_Traffic.csv"

# Load dataset
df = pd.read_csv(DATA_PATH)

print("\n===== SENTINEL AI DATASET ANALYSIS =====")

# Dataset size
print("\nDataset Shape:")
print(df.shape)

# First 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# Column names
print("\nDataset Columns:")
print(df.columns.tolist())

# Class distribution
print("\nTraffic Classification:")
print(df["label"].value_counts())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

print("\nDataset Analysis Completed!")
