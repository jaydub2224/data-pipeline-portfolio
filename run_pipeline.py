import logging
import os
from data_pipeline_portfolio.ingestion.api_ingest import run_ingestion
from data_pipeline_portfolio.ingestion.incremental_load import run_incremental_load
from data_pipeline_portfolio.analytics.metrics import run_metrics

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_PATH = os.path.join(BASE_DIR, "logs", "pipeline.log")

logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def main():
    logging.info("Portfolio pipeline started")

    run_ingestion()
    run_incremental_load()
    run_metrics()

    logging.info("Portfolio pipeline completed successfully")

if __name__ == "__main__":
    main()
    