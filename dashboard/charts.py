"""Water usage visualizations: monthly consumption, monthly cost, cost per m³."""
import streamlit as st
import plotly.express as px
import pandas as pd
from processing.metrics import WaterMetrics


def render_consumption_chart(metrics: WaterMetrics) -> None:
    """Monthly water consumption chart."""
    df = metrics.monthly_df.copy()
    df["month"] = pd.to_datetime(df["month"]).dt.strftime("%Y-%m")
    fig = px.bar(
        df, x="month", y="consumption_m3",
        title="Monthly water consumption (m³)",
        labels={"month": "Month", "consumption_m3": "Consumption (m³)"},
    )
    fig.update_layout(
        xaxis_tickangle=-45,
        margin=dict(t=40, b=80),
        height=320,
        showlegend=False,
    )
    st.plotly_chart(fig, use_container_width=True)


def render_cost_chart(metrics: WaterMetrics) -> None:
    """Monthly water cost chart."""
    df = metrics.monthly_df.copy()
    df["month"] = pd.to_datetime(df["month"]).dt.strftime("%Y-%m")
    fig = px.bar(
        df, x="month", y="cost",
        title="Monthly water cost",
        labels={"month": "Month", "cost": "Cost ($)"},
    )
    fig.update_layout(
        xaxis_tickangle=-45,
        margin=dict(t=40, b=80),
        height=320,
        showlegend=False,
    )
    st.plotly_chart(fig, use_container_width=True)


def render_cost_per_m3_chart(metrics: WaterMetrics) -> None:
    """Cost per m³ by month (third visualization)."""
    df = metrics.monthly_df.copy()
    df["month"] = pd.to_datetime(df["month"]).dt.strftime("%Y-%m")
    df = df.dropna(subset=["cost_per_m3"])
    if df.empty:
        st.caption("No cost per m³ data to display.")
        return
    fig = px.line(
        df, x="month", y="cost_per_m3",
        title="Cost per m³ by month",
        labels={"month": "Month", "cost_per_m3": "Cost per m³ ($)"},
        markers=True,
    )
    fig.update_layout(
        xaxis_tickangle=-45,
        margin=dict(t=40, b=80),
        height=320,
        showlegend=False,
    )
    st.plotly_chart(fig, use_container_width=True)
