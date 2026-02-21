import pandas as pd
import sqlite3
from pathlib import Path

csv_path = Path("stock_data.csv")
if not csv_path.exists():
    raise FileNotFoundError("stock_data.csv not found. Run fetch_data.py first.")

df = pd.read_csv(csv_path)

# 1) Rename columns to match DB schema
df = df.rename(columns={
    "Date": "date",
    "Open": "open",
    "High": "high",
    "Low": "low",
    "Close": "close",
    "Adj Close": "adj_close",  # if missing, we'll handle next
    "Volume": "volume",
})

# 2) If adj_close column does not exist, create it
if "adj_close" not in df.columns:
    df["adj_close"] = df["close"]

# 3) Keep only relevant columns and order
df = df[["date", "open", "high", "low", "close", "adj_close", "volume"]]

# 4) Drop rows missing date
df = df.dropna(subset=["date"])

print("📊 After rename, columns:", list(df.columns))
print("📊 Rows to insert:", len(df))

conn = sqlite3.connect("analytics.db")
cur = conn.cursor()

rows = df.to_dict(orient="records")

insert_sql = """
INSERT OR REPLACE INTO raw_stock_data
(date, open, high, low, close, adj_close, volume)
VALUES (:date, :open, :high, :low, :close, :adj_close, :volume);
"""

cur.executemany(insert_sql, rows)
conn.commit()

cur.execute("SELECT COUNT(*) FROM raw_stock_data;")
row_count = cur.fetchone()[0]

conn.close()
print(f"✅ Loaded {row_count} rows into raw_stock_data.")
