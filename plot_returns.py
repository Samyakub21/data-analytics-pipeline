import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("analytics.db")
df = pd.read_sql_query(
    "SELECT date, daily_return FROM daily_metrics ORDER BY date;",
    conn
)
conn.close()

df["date"] = pd.to_datetime(df["date"])

plt.figure(figsize=(10, 5))
plt.plot(df["date"], df["daily_return"], marker="o", linewidth=1, color="orange")

plt.axhline(0, color="black", linewidth=0.8, linestyle="--")

plt.title("INFY Daily Return (%) Over Time")
plt.xlabel("Date")
plt.ylabel("Daily Return (%)")
plt.grid(True)
plt.tight_layout()

plt.savefig("infy_daily_return.png")
plt.show()
