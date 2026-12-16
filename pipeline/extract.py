"""Extract: read each source file from data/raw into a pandas DataFrame, unchanged."""
import json

import pandas as pd

from pipeline.utils import RAW_DIR


def extract_all() -> dict[str, pd.DataFrame]:
    """Return {raw_table_name: DataFrame}. All columns are read as text so nothing is altered."""
    frames = {}
    for name in ["sales_transactions", "sales_transactions_increment", "customers",
                 "customer_reviews", "nepal_holidays"]:
        frames[name] = pd.read_csv(RAW_DIR / f"{name}.csv", dtype=str, keep_default_na=False)

    frames["stores"] = pd.read_excel(RAW_DIR / "stores.xlsx", dtype=str)

    with open(RAW_DIR / "products.json", encoding="utf-8") as f:
        frames["products"] = pd.json_normalize(json.load(f)["products"]).astype(str)

    return frames
