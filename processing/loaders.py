"""Load water usage data from CSV or Excel with flexible column detection."""
import pandas as pd
from pathlib import Path
from typing import Optional

# Maps common header names to our internal names (water analogue of electricity spec)
DATE_COLUMNS = ["date", "month", "period", "billing period", "billing_date", "reading date"]
CONSUMPTION_COLUMNS = [
    "water consumption (m³)", "water consumption", "consumption (m³)", "consumption",
    "usage (m³)", "usage", "volume (m³)", "volume", "m3", "cubic meters"
]
COST_COLUMNS = ["water cost", "cost", "amount", "bill amount", "total cost", "charge"]
TARIFF_COLUMNS = ["tariff", "rate", "rate type", "tariff type"]


def _normalize_header(s: str) -> str:
    return str(s).strip().lower() if pd.notna(s) else ""


def _find_column(candidates: list[str], df_columns: pd.Index) -> Optional[str]:
    for col in df_columns:
        n = _normalize_header(str(col))
        for cand in candidates:
            if _normalize_header(cand) == n or _normalize_header(cand) in n:
                return col
    return None


def _parse_month_series(series: pd.Series) -> pd.Series:
    """Parse date/month column to datetime, then normalize to period start."""
    out = pd.to_datetime(series, errors="coerce")
    # Normalize to first day of month for aggregation
    out = out.dt.to_period("M").dt.to_timestamp()
    return out


def load_water_data(path: str | Path) -> pd.DataFrame:
    """
    Load water usage data from CSV or Excel.
    Expects columns like: Date/Month, Water Consumption (m³), Water Cost, Tariff (optional).
    Returns a DataFrame with standardized columns: month, consumption_m3, cost, tariff.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    suffix = path.suffix.lower()
    if suffix == ".csv":
        df = pd.read_csv(path)
    elif suffix in (".xlsx", ".xls"):
        df = pd.read_excel(path, engine="openpyxl" if suffix == ".xlsx" else None)
    else:
        raise ValueError(f"Unsupported format: {suffix}. Use .csv or .xlsx")

    df = df.copy()
    # Find columns by flexible matching
    date_col = _find_column(DATE_COLUMNS, df.columns)
    consumption_col = _find_column(CONSUMPTION_COLUMNS, df.columns)
    cost_col = _find_column(COST_COLUMNS, df.columns)
    tariff_col = _find_column(TARIFF_COLUMNS, df.columns)

    if date_col is None or consumption_col is None or cost_col is None:
        raise ValueError(
            "Could not detect required columns. Expected at least: "
            "Date/Month, Water Consumption (m³), Water Cost. "
            f"Found columns: {list(df.columns)}"
        )

    result = pd.DataFrame()
    result["month"] = _parse_month_series(df[date_col])
    result["consumption_m3"] = pd.to_numeric(df[consumption_col], errors="coerce")
    result["cost"] = pd.to_numeric(df[cost_col], errors="coerce")
    if tariff_col:
        result["tariff"] = df[tariff_col].astype(str)
    else:
        result["tariff"] = ""

    result = result.dropna(subset=["month", "consumption_m3", "cost"])
    return result.sort_values("month").reset_index(drop=True)
