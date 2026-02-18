import sqlite3
import pandas as pd
import os

# Get correct path to database
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "storage", "warehouse.db")

# Connect to database
conn = sqlite3.connect(DB_PATH)

print("\nConnected to warehouse database\n")

# Query 1: Show first 5 rows
print("FIRST 5 ROWS:")
df1 = pd.read_sql("SELECT * FROM posts LIMIT 5;", conn)
print(df1)

# Query 2: Count total records
print("\nTOTAL RECORDS:")
df2 = pd.read_sql("SELECT COUNT(*) as total FROM posts;", conn)
print(df2)

# Query 3: Count unique users
print("\nUNIQUE USERS:")
df3 = pd.read_sql("SELECT COUNT(DISTINCT user_id) as unique_users FROM posts;", conn)
print(df3)

# Query 4: Top 5 users
print("\nTOP 5 USERS:")
df4 = pd.read_sql("""
SELECT user_id, COUNT(*) as post_count
FROM posts
GROUP BY user_id
ORDER BY post_count DESC
LIMIT 5;
""", conn)

print(df4)

# Close connection
conn.close()

print("\nQuery complete.")
