"""Generate water_usage_sample.xlsx from the CSV. Run from repo root after: pip install openpyxl."""
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parent.parent
csv_path = root / "sample_data" / "water_usage_sample.csv"
xlsx_path = root / "sample_data" / "water_usage_sample.xlsx"
df = pd.read_csv(csv_path)
df.to_excel(xlsx_path, index=False, engine="openpyxl")
print(f"Created {xlsx_path}")
