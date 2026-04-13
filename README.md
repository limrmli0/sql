# Basic Finance Data Anaylsis Project

## Tech Stack
- Python
- SQLite
- Streamlit
- Pandas

## Project Description
This project generates random financial transaction data, stores it in a SQLite database, runs SQL queries, and visualizes results using Streamlit.


## Pipeline

### 1. Generate Sample data (CSV)
- Create random transaction data using Python
- Save as CSV file

### 2. Create database & Load Data
- Create SQLite database named finance.db
- Load CSV data into table

### 3. Run SQL Queries
- Perform queries

### 4. Data visualization
- Display results using Streamlit
- Show tables and charts by browser

## How to Run

### 1. generate data
python generate_data.py

### 2. create database and load data to DB
python load_to_db.py

### 3. run streamlit
streamlit run app.py
