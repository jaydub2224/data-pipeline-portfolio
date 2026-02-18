import os
import json
import sqlite3
import pandas as pd
import logging
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "storage", "raw_zone")
DB_PATH = os.path.join(BASE_DIR, "storage", "warehouse.db")

def run_incremental_load():
    logging.info("Starting incremental load")

    files = sorted(os.listdir(RAW_DIR))
    if not files:
        logging.warning("No raw files found")
        return

    latest_file = os.path.join(RAW_DIR, files[-1])

    with open(latest_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    df = pd.DataFrame(data).rename(columns={"userId": "user_id"})
    df["ingested_at"] = datetime.now().isoformat(timespec="seconds")

    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY,
            user_id INTEGER,
            title TEXT,
            body TEXT,
            ingested_at TEXT
        )
    """)

    inserted = 0

    for row in df.itertuples(index=False):
        cur = conn.execute(
            """
            INSERT OR IGNORE INTO posts
            VALUES (?, ?, ?, ?, ?)
            """,
            (row.id, row.user_id, row.title, row.body, row.ingested_at)
        )
        inserted += cur.rowcount

    conn.commit()
    conn.close()

    logging.info(f"Inserted {inserted} new rows")
