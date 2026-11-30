"""Run the full pipeline: SQL queries against the sample CSV, then rebuild the dashboard.

    python run_analysis.py
"""
import subprocess
import sys
from pathlib import Path

import duckdb

ROOT = Path(__file__).parent
SQL_FILES = [
    "sql/00_load_raw.sql",
    "sql/01_cleaning_and_dedup.sql",
    "sql/02_price_per_sqft_by_area_and_type.sql",
    "sql/03_year_over_year_trend.sql",
    "sql/04_top_microzones_by_volume.sql",
    "sql/05_window_ranking_by_borough_year.sql",
]


def main() -> None:
    con = duckdb.connect()
    for name in SQL_FILES:
        print("---", name)
        print(con.execute((ROOT / name).read_text(encoding="utf-8")).fetchdf().head(10))
    subprocess.run([sys.executable, str(ROOT / "dashboard" / "build_dashboard.py")], check=True, cwd=ROOT)
    print("Open dashboard/market_dashboard.html in a browser.")


if __name__ == "__main__":
    main()
