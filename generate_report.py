import sqlite3
import pandas as pd
from datetime import datetime
from pathlib import Path

DB_PATH = "analytics.db"
REPORT_PATH = "infy_report.html"

def get_summary():
    conn = sqlite3.connect(DB_PATH)

    price_df = pd.read_sql_query(
        "SELECT date, close FROM raw_stock_data ORDER BY date;",
        conn
    )

    stats_df = pd.read_sql_query(
        """
        SELECT
            COUNT(*)                              AS days,
            ROUND(AVG(daily_return), 3)           AS avg_daily_return_pct,
            ROUND(MIN(daily_return), 3)           AS worst_day_pct,
            ROUND(MAX(daily_return), 3)           AS best_day_pct,
            ROUND(AVG(volatility_20d), 3)         AS avg_20d_volatility_pct
        FROM daily_metrics;
        """,
        conn
    )

    conn.close()
    return price_df, stats_df

def build_html(price_df, stats_df):
    start_date = price_df["date"].min()
    end_date = price_df["date"].max()
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    stats_table_html = stats_df.to_html(index=False, border=1)  # [web:63][web:65]

    html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>INFY Daily Analytics Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; background-color: #f5f5f5; }}
        .container {{ max-width: 900px; margin: auto; background: #ffffff; padding: 20px; border-radius: 8px; }}
        h1 {{ color: #333333; }}
        h2 {{ color: #444444; border-bottom: 1px solid #dddddd; padding-bottom: 4px; }}
        .meta {{ font-size: 0.9em; color: #666666; margin-bottom: 15px; }}
        img {{ max-width: 100%; height: auto; border: 1px solid #ccc; margin: 10px 0; }}
        table {{ border-collapse: collapse; width: 100%; margin-top: 10px; background: #fafafa; }}
        th, td {{ padding: 8px 10px; text-align: right; }}
        th {{ background: #e0e0e0; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>INFY Daily Analytics Report</h1>
        <p class="meta">
            Data period: <b>{start_date}</b> to <b>{end_date}</b><br>
            Generated at: {generated_at}
        </p>

        <h2>Summary Statistics</h2>
        {stats_table_html}

        <h2>Price Trend</h2>
        <p>INFY closing price over time.</p>
        <img src="infy_price_trend.png" alt="INFY Price Trend">

        <h2>Daily Return (%)</h2>
        <p>Day-to-day percentage change in closing price.</p>
        <img src="infy_daily_return.png" alt="INFY Daily Return">
    </div>
</body>
</html>
"""
    return html

def main():
    price_df, stats_df = get_summary()
    html = build_html(price_df, stats_df)

    Path(REPORT_PATH).write_text(html, encoding="utf-8")
    print(f"✅ HTML report generated: {REPORT_PATH}")

if __name__ == "__main__":
    main()
