"""Data loading and metrics for water usage analytics."""
from .loaders import load_water_data
from .metrics import compute_metrics, monthly_summary

__all__ = ["load_water_data", "compute_metrics", "monthly_summary"]
