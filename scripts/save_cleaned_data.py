
import sys
from pathlib import Path

# Get the main project directory
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config import PROCESSED_DIR
from backend.data_preprocessing import (
    load_retail_data,
    load_shoppers_data,
    clean_retail_data,
    clean_shoppers_data
)

# Create processed folder
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Load and clean datasets
retail = clean_retail_data(load_retail_data())
shoppers = clean_shoppers_data(load_shoppers_data())

# Convert StockCode to string
retail["StockCode"] = retail["StockCode"].astype("string")

# Save datasets
retail_path = PROCESSED_DIR / "cleaned_retail.parquet"
shoppers_path = PROCESSED_DIR / "cleaned_shoppers.csv"

retail.to_parquet(retail_path, index=False)
shoppers.to_csv(shoppers_path, index=False)

print("Both datasets saved successfully!")
print("Cleaned Retail shape:", retail.shape)
print("Cleaned Shoppers shape:", shoppers.shape)
print("Saved files:", list(PROCESSED_DIR.glob("*")))
