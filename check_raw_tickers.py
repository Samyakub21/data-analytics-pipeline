import sqlite3
import pandas as pd

conn = sqlite3.connect("analytics.db")

df = pd.read_sql_query("""
    SELECT ticker,
           COUNT(*) AS rows,
           MIN(date) AS min_date,
           MAX(date) AS max_date
    FROM raw_stock_data
    GROUP BY ticker
    ORDER BY ticker;
""", conn)

conn.close()

print(df.to_string(index=False))
