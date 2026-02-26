import logging
import pandas as pd
import psycopg

from data_pipeline_portfolio.config import PG_HOST, PG_PORT, PG_DB, PG_USER, PG_PASS

def get_conn():
    return psycopg.connect(
        host=PG_HOST,
        port=PG_PORT,
        dbname=PG_DB,
        user=PG_USER,
        password=PG_PASS,
    )

def run_metrics():
    logging.info("Running analytics (PostgreSQL)")

    with get_conn() as conn:
        metrics = pd.read_sql("""
            SELECT
                COUNT(*) AS total_posts,
                COUNT(DISTINCT user_id) AS total_users
            FROM posts;
        """, conn)

        top_users = pd.read_sql("""
            SELECT user_id, COUNT(*) AS post_count
            FROM posts
            GROUP BY user_id
            ORDER BY post_count DESC, user_id ASC
            LIMIT 5;
        """, conn)

    logging.info(f"Total posts: {metrics.loc[0, 'total_posts']}")
    logging.info(f"Total users: {metrics.loc[0, 'total_users']}")

    print("\n--- METRICS (PostgreSQL) ---")
    print(metrics)
    print("\n--- TOP 5 USERS ---")
    print(top_users)