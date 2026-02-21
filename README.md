# INFY Stock Analytics Mini Pipeline

This project is a small end‑to‑end data analytics pipeline for **INFY** (Infosys) stock. It automatically downloads price data, stores it in a database, calculates daily returns and volatility, and generates a simple HTML report with charts.

---

## 1. What this project does

- Fetches recent **INFY** stock prices from Yahoo Finance using `yfinance`.[web:1]
- Saves the raw data to a local **SQLite** database (`analytics.db`). SQLite is a lightweight, file‑based database, ideal for local analytics projects.[web:80]
- Computes:
  - **Daily return** = day‑to‑day percentage change in closing price.
  - **20‑day rolling volatility** = standard deviation of daily returns over the last 20 trading days.
- Runs a SQL query on the `daily_metrics` table to get:
  - Number of trading days in the dataset.
  - Average daily return.
  - Best day (% gain).
  - Worst day (% loss).
  - Average 20‑day volatility.
- Produces:
  - `infy_price_trend.png` – line chart of INFY closing price over time (from the database).
  - `infy_daily_return.png` – line chart of INFY daily returns (%).
  - `infy_report.html` – HTML report combining summary stats and both charts, with a table rendered from a pandas DataFrame using `to_html`.[web:65]

---

## 2. Why I built it

I wanted a small but realistic project that I can explain clearly in interviews:

- Shows I can connect to an external **data source** (Yahoo Finance) and automate data collection.[web:1]
- Demonstrates an **ETL-style flow**:
  - **Extract** – download market data via API.
  - **Transform** – clean it and compute daily returns and rolling volatility with pandas.
  - **Load** – store it in a structured SQLite database and query it with SQL.[web:52][web:54]
- Turns raw data into:
  - SQL summary statistics,
  - Visual charts,
  - A simple, shareable HTML report.

---

## 3. Tech stack

- **Language**
  - Python 3.x

- **Libraries**
  - `pandas` – data loading, cleaning, transformations (returns, volatility).[web:52]
  - `yfinance` – download historical INFY prices from Yahoo Finance.[web:1]
  - `matplotlib` – create and save PNG charts.[web:41]
  - `sqlite3` – built‑in Python module to work with SQLite databases.[web:38]
  - (Optional) `pathlib`, `datetime` – cleaner file and time handling.

- **Storage**
  - **SQLite** (`analytics.db`) – single‑file database, good for local analytics workflows.[web:80]

- **Output formats**
  - CSV (`stock_data.csv`) – raw data snapshot.
  - PNG (`infy_price_trend.png`, `infy_daily_return.png`) – charts.
  - HTML (`infy_report.html`) – final combined report, using `pandas.DataFrame.to_html` for tables.[web:65]

---

## 4. Project structure

```text
.
├─ fetch_data.py         # Download INFY data from Yahoo Finance → stock_data.csv
├─ init_db.py            # Create raw_stock_data table (SQLite schema)
├─ load_to_db.py         # Load stock_data.csv → raw_stock_data in analytics.db
├─ build_features.py     # Compute daily_return and volatility_20d → daily_metrics
├─ query_returns.py      # SQL summary stats on daily_metrics (returns & volatility)
├─ plot_price.py         # Plot INFY closing price → infy_price_trend.png
├─ plot_returns.py       # Plot INFY daily returns → infy_daily_return.png
├─ generate_report.py    # Build infy_report.html (stats + charts)
├─ analytics.db          # SQLite database file
├─ stock_data.csv        # Raw downloaded price data
└─ README.md             # Project documentation
---

## 5. How to run the project

### 5.1. Setup

1. Clone the project or create the folder and open a terminal in it.
2. (Recommended) Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1   # PowerShell on Windows
Install dependencies:

bash
pip install pandas yfinance matplotlib
5.2. Run the full pipeline
Run these scripts in order:

bash
python init_db.py          # Create raw_stock_data table in analytics.db
python fetch_data.py       # Download INFY data → stock_data.csv
python load_to_db.py       # Load CSV → raw_stock_data
python build_features.py   # Create daily_metrics with daily_return & volatility_20d
python query_returns.py    # Print summary stats to console
python plot_price.py       # Save infy_price_trend.png
python plot_returns.py     # Save infy_daily_return.png
python generate_report.py  # Create infy_report.html
Then open infy_report.html in your browser.

You should see:

Date range of the data.

Summary table with:

days

avg_daily_return_pct

worst_day_pct

best_day_pct

avg_20d_volatility_pct

Price trend chart.

Daily return chart.

6. Key concepts I can talk about
Data extraction

Using yfinance.download() with a period argument (e.g. 3mo, 1y) to fetch historical OHLCV data (open, high, low, close, volume) for INFY.[web:1]

Database design

Using SQLite as a simple, local analytics database with one row per trading day.[web:80]

Creating a raw_stock_data table with a primary key on date for this single‑stock version.

Feature engineering

Calculating daily_return as percentage change in closing price using pandas.Series.pct_change() * 100.[web:52]

Computing a 20‑day rolling standard deviation of daily returns as a simple volatility measure.

SQL analytics

Aggregating over the daily_metrics table to get average daily return, best and worst days, and average rolling volatility.[web:52]

Visualization and reporting

Building line charts for price and daily returns using matplotlib, saving them to PNG.[web:41][web:45]

Generating an HTML report that combines:

A table rendered from a pandas DataFrame using to_html.[web:65]

Embedded charts using standard <img> tags.[web:56][web:62]

7. Possible future improvements
Extend from single‑stock (INFY) to multiple tickers (e.g. INFY, TCS, RELIANCE) by:

Adding a ticker column back into the schema.

Grouping by ticker when computing daily_return and volatility.

Add a simple scheduling mechanism (e.g. schedule library or Task Scheduler) to update data daily.

Send the HTML report as an email automatically.

Add more metrics:

Moving averages (e.g. 20‑day, 50‑day).

Drawdowns and max drawdown.

Wrap the analysis in a Streamlit or Dash web app for interactive exploration.
