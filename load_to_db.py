import sqlite3
import pandas as pd

# read CSV
df = pd.read_csv("transactions.csv")

# connect DB
conn = sqlite3.connect("finance.db")

conn.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    transaction_id INTEGER PRIMARY KEY,
    user_id INTEGER,
    amount INTEGER,
    date TEXT,
    merchant TEXT
)
""")

# load data to DB
df.to_sql("transactions", conn, if_exists="append", index=False)
conn.commit()
conn.close()

print("Data loaded successfully")