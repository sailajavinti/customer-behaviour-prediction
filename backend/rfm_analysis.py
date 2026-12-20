
import pandas as pd
from config import PROCESSED_DIR
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

def load_cleaned_retail_data():
    """Load the cleaned Online Retail dataset."""
    file_path = PROCESSED_DIR / "cleaned_retail.parquet"

    df = pd.read_parquet(file_path)

    return df

def calculate_rfm(df):

    # Calculate total purchase amount
    df["TotalAmount"] = df["Quantity"] * df["UnitPrice"]

    # Set reference date (one day after the last transaction)
    snapshot_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

    # Calculate RFM values for each customer
    rfm = df.groupby("CustomerID").agg({

        "InvoiceDate": lambda x: (snapshot_date - x.max()).days,

        "InvoiceNo": "nunique",

        "TotalAmount": "sum"

    })

    # Rename columns
    rfm.rename(columns={
        "InvoiceDate": "Recency",
        "InvoiceNo": "Frequency",
        "TotalAmount": "Monetary"
    }, inplace=True)

    return rfm

def prepare_rfm_features(rfm):

    # Select RFM columns
    features = rfm[["Recency", "Frequency", "Monetary"]].copy()

    # Apply log transformation
    features = np.log1p(features)

    # Scale the features
    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(features)

    return scaled_features, scaler

def perform_clustering(scaled_features, rfm):

    # Create K-Means model
    kmeans = KMeans(
        n_clusters=4,
        random_state=42,
        n_init=10
    )

    # Train model and predict customer groups
    clusters = kmeans.fit_predict(scaled_features)

    # Add cluster labels to RFM data
    rfm = rfm.copy()
    rfm["Cluster"] = clusters

    return rfm, kmeans

def profile_clusters(rfm):

    # Calculate average RFM values for each cluster
    profile = rfm.groupby("Cluster").agg({
        "Recency": "mean",
        "Frequency": "mean",
        "Monetary": "mean"
    }).round(2)

    return profile

def assign_segment_names(rfm):

    rfm = rfm.copy()

    segment_names = {
        0: "Champions",
        1: "Hibernating Customers",
        2: "Recent Low-Frequency Customers",
        3: "Occasional At-Risk Customers"
    }

    rfm["Segment"] = rfm["Cluster"].map(segment_names)

    return rfm


