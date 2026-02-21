import sqlite3
import pandas as pd

conn = sqlite3.connect("analytics.db")

query = """
SELECT
    COUNT(*)                              AS days,
    ROUND(AVG(daily_return), 3)           AS avg_daily_return_pct,
    ROUND(MIN(daily_return), 3)           AS worst_day_pct,
    ROUND(MAX(daily_return), 3)           AS best_day_pct,
    ROUND(AVG(volatility_20d), 3)         AS avg_20d_volatility_pct
FROM daily_metrics;
"""

df = pd.read_sql_query(query, conn)
conn.close()

print("📊 Daily return & volatility stats (INFY):")
print(df.to_string(index=False))
