"""
data_loader.py
--------------
Loads and validates transaction data from CSV/Excel.
Swap this module later if you move to a real database — keep the
`load_data()` return shape the same and the rest of the app won't need to change.
"""

import pandas as pd
import streamlit as st

REQUIRED_COLUMNS = ["date", "department", "customer", "product", "category", "type", "amount"]


@st.cache_data(show_spinner="Loading transaction data...")
def load_data(source) -> pd.DataFrame:
    """
    Load transaction data from a CSV/Excel file path or an uploaded file object.

    Expected columns: date, department, customer, product, category, type (Debit/Credit), amount

    Returns a cleaned DataFrame with extra 'year', 'month', 'month_name' columns.
    """
    if hasattr(source, "name") and source.name.endswith((".xlsx", ".xls")):
        df = pd.read_excel(source)
    elif isinstance(source, str) and source.endswith((".xlsx", ".xls")):
        df = pd.read_excel(source)
    else:
        df = pd.read_csv(source)

    df.columns = [c.strip().lower() for c in df.columns]

    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(
            f"Uploaded file is missing required column(s): {missing}. "
            f"Expected at least: {REQUIRED_COLUMNS}"
        )

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"])

    df["type"] = df["type"].str.strip().str.title()
    df["department"] = df["department"].str.strip()
    df["customer"] = df["customer"].str.strip()
    df["product"] = df["product"].str.strip()
    df["category"] = df["category"].str.strip()

    df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0)

    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["month_name"] = df["date"].dt.strftime("%b")

    return df
