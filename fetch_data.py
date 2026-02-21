import yfinance as yf
import pandas as pd

print("=" * 50)
print("📊 Stock Data Fetcher")
print("=" * 50)

# Single ticker
ticker = "INFY.NS"

print(f"\n🔄 Downloading data for: {ticker}")

df = yf.download(ticker, period="3mo", progress=False)

if df.empty:
    raise RuntimeError(f"No data downloaded for {ticker}.")

df = df.reset_index()          # Move Date from index to column

print(f"\n✅ Downloaded {len(df)} rows for {ticker}.")

print("\n📋 Sample:")
print(df.head())

# Save to CSV
df.to_csv("stock_data.csv", index=False)
print("\n💾 Saved to stock_data.csv")
