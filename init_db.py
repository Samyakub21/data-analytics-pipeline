import sqlite3

conn = sqlite3.connect("analytics.db")
cur = conn.cursor()

# Drop table if it exists (so you can rerun safely)
cur.execute("DROP TABLE IF EXISTS raw_stock_data;")

# Create structured table
cur.execute("""
CREATE TABLE raw_stock_data (
    date        TEXT NOT NULL,
    open        REAL,
    high        REAL,
    low         REAL,
    close       REAL,
    adj_close   REAL,
    volume      INTEGER,
    PRIMARY KEY (date)
);
""")

conn.commit()
conn.close()
print("✅ raw_stock_data table created with schema.")
