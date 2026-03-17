"""
Water analytics dashboard: process water usage data from CSV/Excel invoices
and show charts, cost summaries, and simple predictive insights.
"""
import streamlit as st
from pathlib import Path

from processing.loaders import load_water_data
from processing.metrics import compute_metrics
from dashboard.overview import render_kpis
from dashboard.charts import (
    render_consumption_chart,
    render_cost_chart,
    render_cost_per_m3_chart,
)
from ml.anomalies import get_high_consumption_months
from ml.predict import predict_next_month
from ml.trends import get_trend_summary

st.set_page_config(page_title="Water Analytics Dashboard", layout="wide")
st.title("Water usage analytics")
st.caption("Upload CSV or Excel water usage data to view metrics and insights.")

# --- Data input ---
st.sidebar.header("Data input")
uploaded = st.sidebar.file_uploader(
    "Upload CSV or Excel file",
    type=["csv", "xlsx", "xls"],
    help="Expected columns: Date/Month, Water Consumption (m³), Water Cost, Tariff (optional).",
)

sample_dir = Path(__file__).parent / "sample_data"
if sample_dir.exists():
    sample_files = list(sample_dir.glob("*.*"))
    if sample_files:
        st.sidebar.caption("Or use sample data:")
        for f in sample_files:
            if st.sidebar.button(f"Load {f.name}", key=f.name):
                st.session_state["sample_path"] = str(f)
                st.rerun()

df = None
if uploaded is not None:
    try:
        with st.spinner("Loading data…"):
            df = load_water_data(uploaded)
        st.sidebar.success(f"Loaded: {uploaded.name} ({len(df)} rows)")
    except Exception as e:
        st.sidebar.error(str(e))
        df = None
elif "sample_path" in st.session_state:
    try:
        p = st.session_state["sample_path"]
        df = load_water_data(p)
        st.sidebar.success(f"Sample: {Path(p).name} ({len(df)} rows)")
    except Exception as e:
        st.sidebar.error(str(e))
        df = None

if df is None or df.empty:
    st.info(
        "Upload a CSV or Excel file with columns: **Date/Month**, **Water Consumption (m³)** (or similar), "
        "**Water Cost**, and optional **Tariff**. You can use the sample data from the sidebar if available."
    )
    st.stop()

# --- Basic data processing → metrics ---
metrics = compute_metrics(df)

# --- Dashboard: KPIs ---
st.header("Summary")
render_kpis(metrics)

# --- Dashboard: 2–3 visualizations ---
st.header("Visualizations")
col1, col2 = st.columns(2)
with col1:
    render_consumption_chart(metrics)
with col2:
    render_cost_chart(metrics)
st.subheader("Cost per m³ by month")
render_cost_per_m3_chart(metrics)

# --- Optional AI/ML features ---
st.header("Insights (AI/ML)")
high = get_high_consumption_months(metrics)
if not high.empty:
    high_display = high.copy()
    high_display["month"] = high_display["month"].dt.strftime("%Y-%m")
    st.subheader("Unusually high consumption months")
    st.dataframe(high_display[["month", "consumption_m3", "cost"]], hide_index=True, use_container_width=True)
else:
    st.subheader("Unusually high consumption months")
    st.caption("No months flagged as unusually high.")

pred_m3, caveat = predict_next_month(metrics)
st.subheader("Next month prediction")
st.metric("Predicted water usage", f"{pred_m3:,.1f} m³")
st.caption(caveat)

trend = get_trend_summary(metrics)
st.subheader("Usage trend")
st.write(trend)
