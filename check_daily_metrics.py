import sqlite3
import pandas as pd

conn = sqlite3.connect("analytics.db")

df = pd.read_sql_query("""
    SELECT ticker,
           COUNT(*) AS rows,
           SUM(CASE WHEN daily_return IS NULL THEN 1 ELSE 0 END) AS null_returns
    FROM daily_metrics
    GROUP BY ticker
    ORDER BY ticker;
""", conn)

conn.close()

print(df.to_string(index=False))
