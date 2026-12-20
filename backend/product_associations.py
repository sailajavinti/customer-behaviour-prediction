
import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules

from config import PROCESSED_DIR


def load_retail_data():
    file_path = PROCESSED_DIR / "cleaned_retail.parquet"
    return pd.read_parquet(file_path)



def create_basket(df):
    # Keep only the most frequently purchased products
    top_products = (
        df.groupby("Description")["InvoiceNo"]
        .nunique()
        .sort_values(ascending=False)
        .head(300)
        .index
    )

    filtered_df = df[df["Description"].isin(top_products)].copy()

    basket = (
        filtered_df.groupby(["InvoiceNo", "Description"])["Quantity"]
        .sum()
        .unstack(fill_value=0)
    )

    # Boolean values use less memory
    basket = basket > 0

    return basket


def generate_frequent_itemsets(basket, min_support=0.01):
    frequent_itemsets = apriori(
        basket,
        min_support=min_support,
        use_colnames=True
    )

    return frequent_itemsets


def generate_rules(frequent_itemsets, min_confidence=0.3):
    if frequent_itemsets.empty:
        return pd.DataFrame()

    rules = association_rules(
        frequent_itemsets,
        metric="confidence",
        min_threshold=min_confidence
    )

    if rules.empty:
        return rules

    rules = rules.sort_values(
        by="lift",
        ascending=False
    )

    return rules


if __name__ == "__main__":

    print("Loading retail dataset...")

    df = load_retail_data()

    print("Dataset shape:", df.shape)

    print("\nCreating product baskets...")

    basket = create_basket(df)

    print("Basket shape:", basket.shape)

    print("\nGenerating frequent itemsets...")

    frequent_itemsets = generate_frequent_itemsets(
        basket,
        min_support=0.01
    )

    print("Frequent itemsets:", len(frequent_itemsets))

    print("\nGenerating association rules...")

    rules = generate_rules(
        frequent_itemsets,
        min_confidence=0.3
    )

    print("Association rules:", len(rules))

    print("\nTop 10 Association Rules:")

    if not rules.empty:
        print(
            rules[
                ["antecedents", "consequents", "support",
                 "confidence", "lift"]
            ].head(10).to_string(index=False)
        )
    else:
        print("No association rules found. Try lowering the thresholds.")
        # Save results
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    frequent_itemsets.to_csv(
        PROCESSED_DIR / "frequent_itemsets.csv",
        index=False
    )

    rules.to_csv(
        PROCESSED_DIR / "association_rules.csv",
        index=False
    )

    print("\nResults saved successfully!")