import os
import json
import logging
from datetime import datetime

import pandas as pd
import psycopg

from data_pipeline_portfolio.config import PG_HOST, PG_PORT, PG_DB, PG_USER, PG_PASS

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "storage", "raw_zone")

def get_conn():
    return psycopg.connect(
        host=PG_HOST,
        port=PG_PORT,
        dbname=PG_DB,
        user=PG_USER,
        password=PG_PASS,
    )

def ensure_table(conn):
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS posts (
                id          INTEGER PRIMARY KEY,
                user_id     INTEGER NOT NULL,
                title       TEXT,
                body        TEXT,
                ingested_at TIMESTAMP NOT NULL
            );
        """)
    conn.commit()

def run_incremental_load():
    logging.info("Starting incremental load (PostgreSQL)")

    files = sorted(os.listdir(RAW_DIR))
    if not files:
        logging.warning("No raw files found in raw_zone")
        return

    latest_file = os.path.join(RAW_DIR, files[-1])
    with open(latest_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    if not data:
        logging.warning("Raw file has 0 records. Skipping load.")
        return

    df = pd.DataFrame(data).rename(columns={"userId": "user_id"})
    df = df[["id", "user_id", "title", "body"]].copy()
    df["ingested_at"] = datetime.now()

    rows = list(df.itertuples(index=False, name=None))

    with get_conn() as conn:
        ensure_table(conn)

        with conn.cursor() as cur:
            cur.executemany("""
                INSERT INTO posts (id, user_id, title, body, ingested_at)
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (id) DO UPDATE SET
                    user_id = EXCLUDED.user_id,
                    title = EXCLUDED.title,
                    body = EXCLUDED.body,
                    ingested_at = EXCLUDED.ingested_at;
            """, rows)

        conn.commit()

    logging.info(f"Upserted {len(rows)} rows into PostgreSQL posts table")