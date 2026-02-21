import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# 1) Read data from database
conn = sqlite3.connect("analytics.db")
df = pd.read_sql_query("""
    SELECT date, close
    FROM raw_stock_data
    ORDER BY date;
""", conn)
conn.close()

# 2) Convert date to datetime
df["date"] = pd.to_datetime(df["date"])

print("📊 Rows for plotting:", len(df))

# 3) Plot
plt.figure(figsize=(10, 5))
plt.plot(df["date"], df["close"], marker="o", linewidth=1)

plt.title("INFY Closing Price Over Time")
plt.xlabel("Date")
plt.ylabel("Closing Price")
plt.grid(True)
plt.tight_layout()

# 4) Save and show
plt.savefig("infy_price_trend.png")
print("💾 Chart saved as infy_price_trend.png")
plt.show()
