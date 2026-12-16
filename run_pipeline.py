"""One command runs everything: python run_pipeline.py"""
from pipeline.extract import extract_all
from pipeline.load_raw import load_raw
from pipeline.utils import SQL_DIR, get_engine, get_logger, run_sql_file


def main() -> None:
    logger = get_logger()
    logger.info("Pipeline started")
    engine = get_engine()

    run_sql_file(engine, SQL_DIR / "00_create_schemas.sql", logger)
    load_raw(engine, extract_all(), logger)

    for folder in ["staging", "mart", "tests"]:
        for path in sorted((SQL_DIR / folder).glob("*.sql")):
            run_sql_file(engine, path, logger)

    logger.info("Pipeline finished")


if __name__ == "__main__":
    main()
