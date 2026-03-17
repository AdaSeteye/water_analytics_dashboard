"""Dashboard overview: KPI cards for total consumption, cost, cost per m³."""
import streamlit as st
from processing.metrics import WaterMetrics


def render_kpis(metrics: WaterMetrics) -> None:
    """Display total water consumption, total water cost, cost per m³, and number of months."""
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Total water consumption", f"{metrics.total_consumption_m3:,.1f} m³")
    with c2:
        st.metric("Total water cost", f"${metrics.total_cost:,.2f}")
    with c3:
        st.metric("Cost per m³", f"${metrics.cost_per_m3:,.2f}")
    with c4:
        st.metric("Months", str(metrics.num_months))
