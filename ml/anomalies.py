"""Highlight unusually high water consumption months using simple statistics."""
import pandas as pd
from processing.metrics import WaterMetrics


def get_high_consumption_months(metrics: WaterMetrics, n_std: float = 2.0) -> pd.DataFrame:
    """
    Flag months where consumption is unusually high (above mean + n_std * std).
    Returns a DataFrame with month, consumption_m3, and is_high flag.
    """
    df = metrics.monthly_df.copy()
    if len(df) < 3:
        df["is_high"] = False
        return df
    mean = df["consumption_m3"].mean()
    std = df["consumption_m3"].std()
    if std == 0 or pd.isna(std):
        df["is_high"] = False
        return df
    threshold = mean + n_std * std
    df["is_high"] = df["consumption_m3"] > threshold
    return df[df["is_high"]]
