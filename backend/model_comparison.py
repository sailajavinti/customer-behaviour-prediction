import pandas as pd
from config import PROCESSED_DIR

results = [
    {
        "Model": "Logistic Regression",
        "PageValues": "Included",
        "Accuracy": 0.8513,
        "Precision": 0.52,
        "Recall": 0.79,
        "F1_Score": 0.62
    },
    {
        "Model": "Random Forest",
        "PageValues": "Included",
        "Accuracy": 0.8988,
        "Precision": 0.74,
        "Recall": 0.55,
        "F1_Score": 0.63
    },
    {
        "Model": "Logistic Regression",
        "PageValues": "Removed",
        "Accuracy": 0.6338,
        "Precision": 0.27,
        "Recall": 0.76,
        "F1_Score": 0.40
    },
    {
        "Model": "Random Forest",
        "PageValues": "Removed",
        "Accuracy": 0.8402,
        "Precision": 0.45,
        "Recall": 0.09,
        "F1_Score": 0.14
    }
]

df = pd.DataFrame(results)

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

df.to_csv(
    PROCESSED_DIR / "model_comparison.csv",
    index=False
)

print("Model comparison saved successfully!")
print(df)