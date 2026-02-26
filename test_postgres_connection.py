import psycopg
from config import PG_HOST, PG_PORT, PG_DB, PG_USER, PG_PASS

with psycopg.connect(
    host=PG_HOST,
    port=PG_PORT,
    dbname=PG_DB,
    user=PG_USER,
    password=PG_PASS,
) as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT version();")
        print(cur.fetchone()[0])

print("✅ Connected to PostgreSQL successfully")