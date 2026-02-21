import sqlite3
import pandas as pd

conn = sqlite3.connect("analytics.db")

# 1) Read raw data
df = pd.read_sql_query("""
    SELECT
        date,
        open,
        high,
        low,
        close,
        adj_close,
        volume
    FROM raw_stock_data
    ORDER BY date;
""", conn)

print("📊 Raw rows:", len(df))

# 2) Types and sort
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values("date")

# 3) Daily return (%)
df["daily_return"] = df["close"].pct_change() * 100

# 4) 20-day rolling volatility (std dev of returns)
df["volatility_20d"] = (
    df["daily_return"]
      .rolling(window=20)
      .std()
)

# 5) Drop first rows without returns
df_clean = df.dropna(subset=["daily_return"])

print("📊 With daily_return rows:", len(df_clean))

# 6) Save as daily_metrics table
df_clean.to_sql("daily_metrics", conn, if_exists="replace", index=False)

conn.close()
print("✅ daily_metrics table created with daily_return and volatility_20d.")
