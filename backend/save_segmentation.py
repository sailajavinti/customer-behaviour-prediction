
import sys
from pathlib import Path

# Add project root to Python path
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

import joblib

from config import MODELS_DIR, PROCESSED_DIR
from backend.rfm_analysis import (
    load_cleaned_retail_data,
    calculate_rfm,
    prepare_rfm_features,
    perform_clustering,
    profile_clusters,
    assign_segment_names
)

# Create folders if they do not exist
MODELS_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned retail data
df = load_cleaned_retail_data()

# Calculate RFM values
rfm = calculate_rfm(df)

# Prepare features
scaled_features, scaler = prepare_rfm_features(rfm)

# Perform K-Means clustering
result, kmeans = perform_clustering(scaled_features, rfm)

# Assign customer segment names
result = assign_segment_names(result)

# Save customer segmentation results
result.reset_index().to_csv(
    PROCESSED_DIR / "customer_segments.csv",
    index=False
)

# Save trained model and scaler
joblib.dump(kmeans, MODELS_DIR / "kmeans_customer_segmentation.pkl")
joblib.dump(scaler, MODELS_DIR / "rfm_scaler.pkl")

# Display results
print("Customer segmentation completed successfully!")
print("\nSegment counts:")
print(result["Segment"].value_counts())

print("\nCluster profiles:")
print(profile_clusters(result))

print("\nSaved files:")
print("customer_segments.csv")
print("kmeans_customer_segmentation.pkl")
print("rfm_scaler.pkl")
