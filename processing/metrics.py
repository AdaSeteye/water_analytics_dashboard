"""Compute water usage metrics: totals, cost per m³, monthly summary."""
import pandas as pd
from typing import NamedTuple


class WaterMetrics(NamedTuple):
    """Structured metrics from water usage data."""
    total_consumption_m3: float
    total_cost: float
    cost_per_m3: float
    monthly_df: pd.DataFrame
    num_months: int


def monthly_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate by month: consumption, cost, and optional cost per m³."""
    agg = df.groupby("month", as_index=False).agg(
        consumption_m3=("consumption_m3", "sum"),
        cost=("cost", "sum"),
    )
    agg["cost_per_m3"] = agg["cost"] / agg["consumption_m3"].replace(0, float("nan"))
    return agg


def compute_metrics(df: pd.DataFrame) -> WaterMetrics:
    """
    Convert uploaded data into structured metrics:
    - Total water consumption (m³)
    - Total water cost
    - Cost per m³
    - Monthly usage summary
    """
    monthly = monthly_summary(df)
    total_m3 = monthly["consumption_m3"].sum()
    total_cost = monthly["cost"].sum()
    cost_per_m3 = total_cost / total_m3 if total_m3 else 0.0
    return WaterMetrics(
        total_consumption_m3=total_m3,
        total_cost=total_cost,
        cost_per_m3=cost_per_m3,
        monthly_df=monthly,
        num_months=len(monthly),
    )
