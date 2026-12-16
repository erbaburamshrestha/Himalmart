"""Shared helpers: database engine, logging, running SQL files."""
import logging
import os
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
SQL_DIR = ROOT / "sql"
LOG_DIR = ROOT / "logs"


def get_logger(name: str = "pipeline") -> logging.Logger:
    LOG_DIR.mkdir(exist_ok=True)
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        fmt = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
        log_file = LOG_DIR / f"pipeline_run_{datetime.now():%Y%m%d_%H%M%S}.log"
        for handler in (logging.StreamHandler(), logging.FileHandler(log_file, encoding="utf-8")):
            handler.setFormatter(fmt)
            logger.addHandler(handler)
    return logger


def get_engine():
    load_dotenv(ROOT / ".env")
    url = (
        f"postgresql+psycopg2://{os.environ['DB_USER']}:{os.environ['DB_PASSWORD']}"
        f"@{os.environ['DB_HOST']}:{os.environ['DB_PORT']}/{os.environ['DB_NAME']}"
    )
    return create_engine(url)


def run_sql_file(engine, path: Path, logger: logging.Logger) -> None:
    logger.info("Running %s", path.relative_to(ROOT))
    with engine.begin() as conn:
        conn.execute(text(path.read_text(encoding="utf-8")))
