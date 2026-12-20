
import pandas as pd
from config import PROCESSED_DIR


def load_sales_data():
    file_path = PROCESSED_DIR / "cleaned_retail.parquet"
    df = pd.read_parquet(file_path)
    return df


def calculate_sales_metrics(df):
    df = df.copy()
    df["TotalAmount"] = df["Quantity"] * df["UnitPrice"]

    total_revenue = df["TotalAmount"].sum()
    total_orders = df["InvoiceNo"].nunique()
    total_customers = df["CustomerID"].nunique()
    total_products = df["Description"].nunique()
    average_order_value = total_revenue / total_orders

    return {
        "total_revenue": round(total_revenue, 2),
        "total_orders": total_orders,
        "total_customers": total_customers,
        "total_products": total_products,
        "average_order_value": round(average_order_value, 2)
    }


def monthly_sales_analysis(df):
    df = df.copy()
    df["TotalAmount"] = df["Quantity"] * df["UnitPrice"]
    df["Month"] = df["InvoiceDate"].dt.to_period("M").astype(str)

    monthly_sales = (
        df.groupby("Month")["TotalAmount"]
        .sum()
        .reset_index()
    )

    return monthly_sales


def top_products_analysis(df):
    df = df.copy()
    df["TotalAmount"] = df["Quantity"] * df["UnitPrice"]

    top_products = (
        df.groupby("Description")["TotalAmount"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    return top_products


def country_sales_analysis(df):
    df = df.copy()
    df["TotalAmount"] = df["Quantity"] * df["UnitPrice"]

    country_sales = (
        df.groupby("Country")["TotalAmount"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    return country_sales


if __name__ == "__main__":
    df = load_sales_data()

    print("\nSALES METRICS")
    print(calculate_sales_metrics(df))

    print("\nMONTHLY SALES")
    print(monthly_sales_analysis(df).head())

    print("\nTOP 10 PRODUCTS")
    print(top_products_analysis(df))

    print("\nTOP 10 COUNTRIES")
    print(country_sales_analysis(df))
