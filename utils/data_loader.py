import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
CACHE_PATH = DATA_DIR / "superstore.parquet"
RAW_PATH = DATA_DIR / "superstore.csv"


def load_data():
    if CACHE_PATH.exists():
        return pd.read_parquet(CACHE_PATH)
    df = pd.read_csv(RAW_PATH, encoding="latin1", low_memory=False)
    df = clean_data(df)
    df.to_parquet(CACHE_PATH)
    return df


def clean_data(df):
    df = df.copy()
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])
    df["Year"] = df["Order Date"].dt.year
    df["Month"] = df["Order Date"].dt.month
    df["YearMonth"] = df["Order Date"].dt.to_period("M").astype(str)
    df["YearMonth"] = pd.to_datetime(df["YearMonth"])
    return df
