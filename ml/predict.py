"""Predict next month's water usage using a simple ML model (linear regression)."""
import pandas as pd
import numpy as np
from processing.metrics import WaterMetrics
from sklearn.linear_model import LinearRegression


def predict_next_month(metrics: WaterMetrics) -> tuple[float, str]:
    """
    Predict next month's water consumption (m³) using linear regression on month index.
    Returns (predicted_m3, caveat_message).
    """
    df = metrics.monthly_df.copy()
    if len(df) < 2:
        return 0.0, "Need at least 2 months of data to predict."
    df = df.sort_values("month").reset_index(drop=True)
    X = np.arange(len(df)).reshape(-1, 1)
    y = df["consumption_m3"].values
    model = LinearRegression().fit(X, y)
    next_idx = len(df)
    pred = float(model.predict([[next_idx]])[0])
    pred = max(0.0, pred)
    return pred, "Based on linear trend of historical usage."
