# HimalMart – End-to-End ELT Pipeline with Power BI Reporting

**Name:** _Your Name_
**Roll number:** _Your Roll No._

## Overview
Python extracts the HimalMart source files and loads them unchanged into PostgreSQL (`raw` schema).
SQL then cleans them into `staging` and builds a star-schema data mart in `mart`, which feeds the Power BI report.

## Setup
1. Install Python 3.10+ and PostgreSQL 15+.
2. Create a database, for example `himalmart`.
3. Install the dependencies:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` and fill in your database details.

## How to run
```bash
python run_pipeline.py
```
This creates the schemas, loads `data/raw/` into `raw`, runs `sql/staging`, `sql/mart` and `sql/tests` in that order, and writes a log to `logs/`.

## Repository layout
| Path | Purpose |
| --- | --- |
| `data/raw/` | Source files as received (never edited) |
| `pipeline/` | Python extract and load code |
| `sql/` | Schema, staging, mart and data quality test SQL |
| `notebooks/01_profiling.ipynb` | Data profiling |
| `powerbi/HimalMart_Report.pbix` | Power BI report |
| `docs/` | Diagrams, data dictionary, DQ issue log, report and memo |
| `logs/` | Sample pipeline run log |
