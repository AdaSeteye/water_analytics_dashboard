"""Optional ML: anomalies, next-month prediction, trends."""
from .anomalies import get_high_consumption_months
from .predict import predict_next_month
from .trends import get_trend_summary

__all__ = ["get_high_consumption_months", "predict_next_month", "get_trend_summary"]
