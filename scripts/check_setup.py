
from pathlib import Path
import pandas as pd

# Project dataset paths
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "dataset" / "raw"

retail_file = RAW_DIR / "online_retail.xlsx"
shoppers_file = RAW_DIR / "online_shoppers_intention.csv"

print("Checking project datasets...\n")

# Check Online Retail dataset
if retail_file.exists():
    retail = pd.read_excel(retail_file)
    print("ONLINE RETAIL DATASET")
    print("Shape:", retail.shape)
    print("Columns:", list(retail.columns))
else:
    print("Online Retail file not found!")

print("\n-----------------------------\n")

# Check Online Shoppers dataset
if shoppers_file.exists():
    shoppers = pd.read_csv(shoppers_file)
    print("ONLINE SHOPPERS DATASET")
    print("Shape:", shoppers.shape)
    print("Columns:", list(shoppers.columns))
else:
    print("Online Shoppers file not found!")
