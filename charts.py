"""
charts.py
---------
Builds Plotly figures from already-aggregated DataFrames.
"""

import plotly.express as px
import plotly.graph_objects as go

CREDIT_COLOR = "#2E7D32"
DEBIT_COLOR = "#C62828"
NET_COLOR = "#1565C0"


def customer_ranking_chart(rank_df, scope_label):
    fig = go.Figure()
    fig.add_bar(
        y=rank_df["customer"], x=rank_df["Credit"],
        name="Credit (Sale)", orientation="h", marker_color=CREDIT_COLOR,
    )
    fig.update_layout(
        title=f"Customers: Highest \u2192 Lowest Sale — {scope_label}",
        xaxis_title="Amount",
        yaxis_title="Customer",
        yaxis=dict(autorange="reversed"),
        height=max(350, 28 * len(rank_df)),
    )
    return fig


def category_ranking_chart(cat_df, scope_label):
    fig = px.bar(
        cat_df, x="category", y="Credit",
        title=f"Top Category Purchased — {scope_label}",
        color_discrete_sequence=[CREDIT_COLOR],
        text_auto=".2s",
    )
    fig.update_layout(xaxis_title="Category", yaxis_title="Amount (Credit)")
    return fig


def category_share_pie(cat_df, scope_label):
    fig = px.pie(
        cat_df, names="category", values="Credit",
        title=f"Category Purchase Share — {scope_label}",
        hole=0.4,
    )
    return fig


def product_debit_credit_chart(product_df, scope_label):
    fig = go.Figure()
    fig.add_bar(x=product_df["product"], y=product_df["Credit"], name="Credit", marker_color=CREDIT_COLOR)
    fig.add_bar(x=product_df["product"], y=product_df["Debit"], name="Debit", marker_color=DEBIT_COLOR)
    fig.update_layout(
        title=f"Debit & Credit by Product — {scope_label}",
        barmode="group",
        xaxis_title="Product",
        yaxis_title="Amount",
        xaxis_tickangle=-35,
        legend_title="",
    )
    return fig


def monthly_trend_chart(monthly_df, year, scope_label):
    fig = go.Figure()
    fig.add_bar(x=monthly_df["month_name"], y=monthly_df["Credit"], name="Credit", marker_color=CREDIT_COLOR)
    fig.add_bar(x=monthly_df["month_name"], y=monthly_df["Debit"], name="Debit", marker_color=DEBIT_COLOR)
    fig.add_trace(go.Scatter(
        x=monthly_df["month_name"], y=monthly_df["Net"],
        mode="lines+markers", name="Net", line=dict(color=NET_COLOR, width=3),
    ))
    fig.update_layout(
        title=f"Month-wise Credit vs Debit — {year} ({scope_label})",
        barmode="group",
        xaxis_title="Month",
        yaxis_title="Amount",
        legend_title="",
        hovermode="x unified",
    )
    return fig
