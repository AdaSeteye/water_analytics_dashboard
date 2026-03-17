"""Identify trends or patterns in water usage data."""
import pandas as pd
from processing.metrics import WaterMetrics
from sklearn.linear_model import LinearRegression
import numpy as np


def get_trend_summary(metrics: WaterMetrics) -> str:
    """
    Describe overall trend: increasing, decreasing, or stable,
    based on slope of linear regression on monthly consumption.
    """
    df = metrics.monthly_df.copy()
    if len(df) < 2:
        return "Not enough data to identify trend."
    df = df.sort_values("month").reset_index(drop=True)
    X = np.arange(len(df)).reshape(-1, 1)
    y = df["consumption_m3"].values
    model = LinearRegression().fit(X, y)
    slope = float(model.coef_[0])
    mean_consumption = float(y.mean())
    if mean_consumption == 0:
        return "Stable (no consumption variance)."
    pct_per_month = (slope / mean_consumption) * 100
    if pct_per_month > 2:
        return f"Increasing trend (~{pct_per_month:.1f}% per month on average)."
    if pct_per_month < -2:
        return f"Decreasing trend (~{abs(pct_per_month):.1f}% per month on average)."
    return "Stable — no clear increasing or decreasing trend."
