import os
from pathlib import Path
from urllib.parse import quote_plus

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()
ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"

pwd = quote_plus(os.getenv("MYSQL_PASSWORD"))
engine = create_engine(f"mysql+pymysql://root:{pwd}@localhost:3306/retail_db")

# Big file: load in chunks
total = 0
csv = RAW / "online_retail_cleaned.csv"
for i, chunk in enumerate(pd.read_csv(csv, parse_dates=["invoicedate"], chunksize=100_000)):
    chunk.to_sql("online_retail", engine, index=False,
                 if_exists="replace" if i == 0 else "append")
    total += len(chunk)
    print("loaded rows:", total)

# Small files
for name in ["rfm_final_score", "Cohort_Analysis_on_Revenue", "Cohort_analysis_on_Customer_Level"]:
    pd.read_csv(RAW / f"{name}.csv").to_sql(name.lower(), engine, index=False, if_exists="replace")
    print("loaded table:", name.lower())