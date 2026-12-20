
import pandas as pd
from config import RETAIL_FILE, SHOPPERS_FILE


def load_retail_data():
    """Load the Online Retail dataset."""
    df = pd.read_excel(RETAIL_FILE)
    return df


def load_shoppers_data():
    """Load the Online Shoppers dataset."""
    df = pd.read_csv(SHOPPERS_FILE)
    return df


def clean_retail_data(df):
    """Clean Online Retail transactions."""

    df = df.drop_duplicates()
    df = df.dropna(subset=["CustomerID"])

    # Remove cancelled invoices
    df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]

    # Keep valid purchases
    df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]

    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    return df


def clean_shoppers_data(df):
    """Clean Online Shoppers data."""

    df = df.drop_duplicates()
    df = df.dropna()

    return df
