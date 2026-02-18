import os
import json
import requests
import logging
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "storage", "raw_zone")

os.makedirs(RAW_DIR, exist_ok=True)

API_URL = "https://jsonplaceholder.typicode.com/posts"

def run_ingestion():
    logging.info("Starting API ingestion")

    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()

    data = response.json()

    filename = f"api_raw_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    filepath = os.path.join(RAW_DIR, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    logging.info(f"Ingested {len(data)} records into raw zone")
