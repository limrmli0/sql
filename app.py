import streamlit as st
import sqlite3
import pandas as pd

# DB connection
conn = sqlite3.connect("finance.db")

# read SQL query from file
with open("sql/02_groupby.sql", "r") as f:
    query = f.read()

# execute SQL query
df = pd.read_sql(query, conn)

# display results
st.title("Results")

st.bar_chart(df.set_index("user_id")["total_amount"])