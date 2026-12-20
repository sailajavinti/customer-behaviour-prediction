
import pandas as pd
import joblib
from sklearn.metrics import (
    roc_auc_score,
    average_precision_score
)

from config import PROCESSED_DIR, MODELS_DIR
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


from sklearn.ensemble import RandomForestClassifier

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression


def split_data(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    return X_train, X_test, y_train, y_test
def load_shoppers_data():
    """Load cleaned Online Shoppers dataset."""
    file_path = PROCESSED_DIR / "cleaned_shoppers.csv"
    df = pd.read_csv(file_path)
    return df


def separate_features_target(df):
    """Separate input features and target."""
    X = df.drop(
    ["Revenue", "PageValues"],
    axis=1
)
    y = df["Revenue"]

    return X, y
def identify_column_types(X):
    numerical_columns = X.select_dtypes(
        include=["int64", "float64"]
    ).columns.tolist()

    categorical_columns = X.select_dtypes(
        include=["object", "bool", "category"]
    ).columns.tolist()

    return numerical_columns, categorical_columns
def create_preprocessor(numerical_columns, categorical_columns):

    numerical_transformer = StandardScaler()

    categorical_transformer = OneHotEncoder(
        handle_unknown="ignore"
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numerical_transformer, numerical_columns),
            ("cat", categorical_transformer, categorical_columns)
        ]
    )

    return preprocessor
def train_logistic_regression(preprocessor, X_train, y_train):

    model = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("classifier", LogisticRegression(
                max_iter=1000,
                class_weight="balanced",
                random_state=42
            ))
        ]
    )

    model.fit(X_train, y_train)

    return model
def train_random_forest(preprocessor, X_train, y_train):

    model = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("classifier", RandomForestClassifier(
                n_estimators=200,
                class_weight="balanced",
                random_state=42,
                n_jobs=-1
            ))
        ]
    )

    model.fit(X_train, y_train)

    return model
def evaluate_model(model, X_test, y_test):

    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]

    print("\nAccuracy:", accuracy_score(y_test, y_pred))

    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

    print("\nROC-AUC:", roc_auc_score(y_test, y_prob))

    print(
        "PR-AUC:",
        average_precision_score(y_test, y_prob)
    )
def evaluate_thresholds(model, X_test, y_test):

    y_prob = model.predict_proba(X_test)[:, 1]

    for threshold in [0.3, 0.4, 0.5]:

        y_pred = (y_prob >= threshold).astype(int)

        print(f"\nThreshold: {threshold}")

        print(classification_report(
            y_test,
            y_pred
        ))

if __name__ == "__main__":
   
    df = load_shoppers_data()

    X, y = separate_features_target(df)

    print("Features shape:", X.shape)
    print("Target shape:", y.shape)

    print("\nFeature columns:")
    print(X.columns.tolist())

    print("\nTarget values:")
    print(y.value_counts())
    X_train, X_test, y_train, y_test = split_data(X, y)

    print("\nTraining features:", X_train.shape)
    print("Testing features:", X_test.shape)
    print("Training target:", y_train.shape)
    print("Testing target:", y_test.shape)
    numerical_columns, categorical_columns = identify_column_types(X)

    print("\nNumerical columns:", numerical_columns)
    print("\nCategorical columns:", categorical_columns)
    preprocessor = create_preprocessor(
    numerical_columns,
    categorical_columns
)

    print("\nPreprocessing pipeline created successfully!")
    model = train_logistic_regression(
    preprocessor,
    X_train,
    y_train
)


    print("\nLogistic Regression model trained successfully!")
    evaluate_model(model, X_test, y_test)

    rf_model = train_random_forest(
          preprocessor,
          X_train,
          y_train
      )

    print("\nRandom Forest model trained successfully!")

      # Save trained models
    MODELS_DIR.mkdir(parents=True, exist_ok=True)

    joblib.dump(
          model,
          MODELS_DIR / "purchase_logistic_model.pkl"
      )

    joblib.dump(
          rf_model,
          MODELS_DIR / "purchase_random_forest_model.pkl"
      )

    print("\nBoth models saved successfully!")

    evaluate_model(rf_model, X_test, y_test)

    print("\nRandom Forest Threshold Analysis")

    evaluate_thresholds(
          rf_model,
          X_test,
          y_test
      )
