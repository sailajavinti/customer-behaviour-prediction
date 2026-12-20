
from pathlib import Path

# Main project directory
BASE_DIR = Path(__file__).resolve().parent

# Dataset directories
RAW_DIR = BASE_DIR / "dataset" / "raw"
PROCESSED_DIR = BASE_DIR / "dataset" / "processed"

# Model directory
MODELS_DIR = BASE_DIR / "models"

# Dataset paths
RETAIL_FILE = RAW_DIR / "online_retail.xlsx"
SHOPPERS_FILE = RAW_DIR / "online_shoppers_intention.csv"

# Application details
APP_NAME = "Customer Behaviour & Purchase Prediction System"
APP_TAGLINE = "Understand Customers. Predict Purchases. Grow Smarter."

# ML settings
RANDOM_STATE = 42
TEST_SIZE = 0.2
