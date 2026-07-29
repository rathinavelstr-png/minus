"""
app.py
------
Department-wise Sales & Customer Analytics Dashboard (Streamlit)

Shows, for a selected Year (+ optional Department, + optional Month):
  1. Customers ranked highest sale -> lowest sale
  2. Top purchased category (+ full category ranking)
  3. Debit & Credit amount for every product
  4. A month-wise trend chart, and the ability to drill into any single month

Run with:
    streamlit run app.py
"""

import streamlit as st

from modules.data_loader import load_data
from modules.aggregations import (
    kpi_totals,
    customer_ranking,
    category_ranking,
    product_debit_credit,
    monthly_trend,
    MONTH_ORDER,
)
from modules.charts import (
    customer_ranking_chart,
    category_ranking_chart,
    category_share_pie,
    product_debit_credit_chart,
    monthly_trend_chart,
)

CURRENCY = "₹"

st.set_page_config(page_title="Dept Sales Analytics", page_icon="🏬", layout="wide")
st.title("🏬 Department-wise Sales & Customer Analytics")

# ---------------------------------------------------------------------
# Sidebar — data source & filters
# ---------------------------------------------------------------------
st.sidebar.header("Data & Filters")

uploaded_file = st.sidebar.file_uploader(
    "Upload your transactions file (CSV/Excel)", type=["csv", "xlsx", "xls"]
)
data_source = uploaded_file if uploaded_file is not None else "data/transactions.csv"

try:
    df = load_data(data_source)
except Exception as e:
    st.error(f"Could not load data: {e}")
    st.stop()

if df.empty:
    st.warning("No data found.")
    st.stop()

available_years = sorted(df["year"].unique())
selected_year = st.sidebar.selectbox("Select Year", available_years, index=len(available_years) - 1)

department_options = ["All Departments"] + sorted(df["department"].unique())
selected_department = st.sidebar.selectbox("Select Department", department_options)

month_options = ["All Months (Yearly)"] + MONTH_ORDER
selected_month_choice = st.sidebar.selectbox("Select Month", month_options)
selected_month = None if selected_month_choice == "All Months (Yearly)" else MONTH_ORDER.index(selected_month_choice) + 1

top_n = st.sidebar.slider("Top N (customers / categories)", min_value=5, max_value=25, value=10)

scope_label = f"{selected_department} — {selected_month_choice} {selected_year}"

# ---------------------------------------------------------------------
# KPI cards
# ---------------------------------------------------------------------
kpis = kpi_totals(df, selected_year, selected_month, selected_department)
col1, col2, col3 = st.columns(3)
col1.metric("Total Credit (Sales)", f"{CURRENCY}{kpis['credit']:,.0f}")
col2.metric("Total Debit", f"{CURRENCY}{kpis['debit']:,.0f}")
col3.metric("Net Amount", f"{CURRENCY}{kpis['net']:,.0f}")

st.caption(f"Scope: **{scope_label}**")
st.divider()

# ---------------------------------------------------------------------
# 1. Customers: Highest -> Lowest Sale
# ---------------------------------------------------------------------
st.subheader("👥 Department-wise Customer Ranking (Highest → Lowest Sale)")
cust_df = customer_ranking(df, selected_year, selected_month, selected_department, top_n=top_n)

if cust_df.empty:
    st.info("No customer transactions found for this selection.")
else:
    st.plotly_chart(customer_ranking_chart(cust_df, scope_label), use_container_width=True)
    display_cust = cust_df.copy()
    for col in ["Credit", "Debit", "Net"]:
        display_cust[col] = display_cust[col].map(lambda x: f"{CURRENCY}{x:,.0f}")
    st.dataframe(display_cust, use_container_width=True, hide_index=True)
    st.download_button(
        "⬇️ Download customer ranking (CSV)",
        data=cust_df.to_csv(index=False).encode("utf-8"),
        file_name=f"customer_ranking_{selected_year}_{selected_month_choice}.csv",
        mime="text/csv",
    )

st.divider()

# ---------------------------------------------------------------------
# 2. Top Category Purchased
# ---------------------------------------------------------------------
st.subheader("🏷️ Top Category Purchased")
cat_df = category_ranking(df, selected_year, selected_month, selected_department, top_n=top_n)

if cat_df.empty:
    st.info("No category data found for this selection.")
else:
    top_category = cat_df.iloc[0]
    st.success(f"**Top Category:** {top_category['category']} — {CURRENCY}{top_category['Credit']:,.0f} in sales")

    chart_col, pie_col = st.columns([2, 1])
    with chart_col:
        st.plotly_chart(category_ranking_chart(cat_df, scope_label), use_container_width=True)
    with pie_col:
        st.plotly_chart(category_share_pie(cat_df, scope_label), use_container_width=True)

    display_cat = cat_df.copy()
    for col in ["Credit", "Debit", "Net"]:
        display_cat[col] = display_cat[col].map(lambda x: f"{CURRENCY}{x:,.0f}")
    st.dataframe(display_cat, use_container_width=True, hide_index=True)
    st.download_button(
        "⬇️ Download category ranking (CSV)",
        data=cat_df.to_csv(index=False).encode("utf-8"),
        file_name=f"category_ranking_{selected_year}_{selected_month_choice}.csv",
        mime="text/csv",
    )

st.divider()

# ---------------------------------------------------------------------
# 3. Debit & Credit by Product
# ---------------------------------------------------------------------
st.subheader("💳 Debit & Credit Amount — All Products")
product_df = product_debit_credit(df, selected_year, selected_month, selected_department)

if product_df.empty:
    st.info("No product transactions found for this selection.")
else:
    st.plotly_chart(product_debit_credit_chart(product_df, scope_label), use_container_width=True)
    display_prod = product_df.copy()
    for col in ["Credit", "Debit", "Net"]:
        display_prod[col] = display_prod[col].map(lambda x: f"{CURRENCY}{x:,.0f}")
    st.dataframe(display_prod, use_container_width=True, hide_index=True)
    st.download_button(
        "⬇️ Download product debit/credit (CSV)",
        data=product_df.to_csv(index=False).encode("utf-8"),
        file_name=f"product_debit_credit_{selected_year}_{selected_month_choice}.csv",
        mime="text/csv",
    )

st.divider()

# ---------------------------------------------------------------------
# 4. Month-wise trend (always for the full year, respects department filter)
# ---------------------------------------------------------------------
st.subheader("📅 Month-wise Credit vs Debit Trend")
trend_df = monthly_trend(df, selected_year, selected_department)
st.plotly_chart(monthly_trend_chart(trend_df, selected_year, selected_department), use_container_width=True)
st.caption(
    "Tip: use the **Month** filter in the sidebar to drill the sections above "
    "into a single month instead of the whole year."
)
