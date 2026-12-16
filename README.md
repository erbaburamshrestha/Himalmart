# HimalMart – End-to-End ELT Pipeline with Power BI Reporting

Starter repository for the **BIT 7th Semester Business Intelligence and Data Science (BIT422CO)** assignment.

You build a working ELT pipeline. Python extracts raw business data and loads it unchanged into PostgreSQL. SQL then cleans it and builds a star-schema data mart, and an interactive Power BI report sits on top of that mart.

The full brief is in [BIT 7th Sem BI & DS Assignment End-to-End ELT Pipeline with Power BI Reporting.pdf](BIT%207th%20Sem%20BI%20%26%20DS%20Assignment%20End-to-End%20ELT%20Pipeline%20with%20Power%20BI%20Reporting.pdf).

> **Student details** (fill in before you submit)
> **Name:** _Your Name_
> **Roll number:** _Your Roll No._

---

## Business scenario

HimalMart Retail Pvt. Ltd. is a fictional retail chain with 8 stores in Nepal and an online channel. Its data sits in separate exports from the POS system, the product catalogue, the CRM and head-office spreadsheets. Management wants one trusted dashboard. It must answer these questions:

1. How do revenue, gross profit and margin trend by month and by Nepali fiscal year (Shrawan to Ashadh)?
2. Which stores, provinces and channels meet their monthly sales targets, and which miss them?
3. Which product categories and products drive profit, and which sell at a loss after discounts?
4. Who are the high-value customers, and how do loyalty tiers differ in spend and visit frequency?
5. How do digital payments (eSewa, Khalti, card) compare with cash over time?
6. Do sales rise around Dashain and Tihar, and by how much?
7. What share of sales is returned, and which products have the highest return rate?

## Architecture

```
Source files ──► Python extract & load ──► raw ──► staging ──► mart ──► Power BI
(CSV, JSON,       (pipeline/)              (as      (cleaned,   (star
 Excel, API)                                received) validated) schema)
```

| Layer | Schema | What happens there |
| --- | --- | --- |
| Raw | `raw` | Source data loaded untouched, plus audit columns |
| Staging | `staging` | Cleaning, standardising, deduplicating and validating, in SQL |
| Mart | `mart` | Fact and dimension tables with surrogate keys and a date dimension |

## Source data

All data is fictional and in Nepali rupees (NPR). Each student receives their own dataset, generated with a different random seed. The files in `data/raw/` are a sample.

| Source | File | Simulated origin |
| --- | --- | --- |
| Sales transactions | `sales_transactions.csv` | POS system export (Jan 2024 – Dec 2025) |
| Sales increment | `sales_transactions_increment.csv` | POS export issued in week 3 (Jan 2026) |
| Products | `products.json` (nested) | Product catalogue service |
| Customers | `customers.csv` | CRM export |
| Stores and targets | `stores.xlsx` (sheets `stores`, `monthly_targets`) | Head-office spreadsheet |
| Holidays | `nepal_holidays.csv` | Manually kept calendar |
| Customer reviews | `customer_reviews.csv` | Website reviews (bonus tasks only) |
| Exchange rates | Nepal Rastra Bank forex API | Live web API (optional) |

Column definitions and business rules are in [DATA_DICTIONARY.md](DATA_DICTIONARY.md).

> ⚠️ **The data is deliberately messy.** It contains at least 12 kinds of data quality problems. Never clean the source files by hand: every fix must be in code, so the pipeline can be rerun from the raw files. Record each issue in [docs/dq_issue_log.md](docs/dq_issue_log.md).

## Setup

1. Install **Python 3.10+** and **PostgreSQL 15+**.
2. Create a database, for example `himalmart`.
3. Create a virtual environment and install the dependencies:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate          # Windows
   # source .venv/bin/activate     # macOS / Linux
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` and fill in your database connection details:
   ```
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=himalmart
   DB_USER=postgres
   DB_PASSWORD=your_password
   ```
   `.env` is git-ignored. Never commit your password.

## How to run

```bash
python run_pipeline.py
```

One command runs the whole pipeline:

1. Creates the `raw`, `staging` and `mart` schemas (`sql/00_create_schemas.sql`).
2. Extracts every file in `data/raw/` and loads it into `raw`.
3. Runs the SQL files in `sql/staging/`, `sql/mart/` and `sql/tests/`, in that order (files in each folder run alphabetically).
4. Writes a run log to `logs/`.

The scripts are idempotent, so you can rerun the pipeline at any time.

## Repository layout

| Path | Purpose |
| --- | --- |
| `data/raw/` | Source files as received (never edited) |
| `pipeline/` | Python extract (`extract.py`), load (`load_raw.py`) and helpers (`utils.py`) |
| `run_pipeline.py` | Runs the full pipeline |
| `sql/00_create_schemas.sql` | Creates the database schemas |
| `sql/staging/` | One cleaning model per source (`stg_*.sql`) |
| `sql/mart/` | Star-schema fact and dimension tables (to be built) |
| `sql/tests/` | Data quality test queries (to be built) |
| `notebooks/01_profiling.ipynb` | Data profiling |
| `powerbi/HimalMart_Report.pbix` | Power BI report |
| `docs/` | Data dictionary, DQ issue log, diagrams, report and memo |
| `logs/` | Pipeline run logs |

## Tools

Python 3 (pandas, SQLAlchemy, psycopg2), PostgreSQL, SQL, Power BI Desktop, Jupyter and Git.
