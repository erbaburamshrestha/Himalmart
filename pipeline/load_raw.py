"""Load: write the extracted DataFrames into the raw schema as-is, with load metadata."""
from datetime import datetime

from pipeline.utils import get_logger


def load_raw(engine, frames: dict, logger=None) -> None:
    logger = logger or get_logger()
    loaded_at = datetime.now()
    for table, df in frames.items():
        df = df.copy()
        df["_source_file"] = table
        df["_loaded_at"] = loaded_at
        df.to_sql(table, engine, schema="raw", if_exists="replace", index=False)
        logger.info("Loaded raw.%s (%d rows)", table, len(df))
