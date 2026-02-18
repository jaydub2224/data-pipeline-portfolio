import os
import sqlite3
import pandas as pd
import logging

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "storage", "warehouse.db")

def run_metrics():
    logging.info("Running analytics")

    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql(
        "SELECT COUNT(*) as total_posts, COUNT(DISTINCT user_id) as total_users FROM posts",
        conn
    )

    conn.close()

    logging.info(f"Total posts: {df.iloc[0,0]}")
    logging.info(f"Total users: {df.iloc[0,1]}")
