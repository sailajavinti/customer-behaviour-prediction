# Customer Behaviour & Purchase Prediction System

An end-to-end Machine Learning application that analyzes customer behaviour, predicts purchase intentions, discovers product associations, and visualizes sales performance.

## Project Overview

The Customer Behaviour & Purchase Prediction System is designed to help businesses understand customer purchasing patterns and make data-driven decisions.

The application integrates four major analytical modules into a single interactive dashboard using Python, Machine Learning, and Streamlit.

## Key Features

### 1. Customer Segmentation
- Uses Recency, Frequency, and Monetary (RFM) analysis.
- Applies K-Means clustering.
- Identifies different customer groups.
- Helps businesses develop targeted marketing strategies.

### 2. Purchase Prediction
- Predicts whether a website visitor is likely to make a purchase.
- Uses session-based behavioural features.
- Compares Logistic Regression and Random Forest models.
- Helps businesses understand purchase intentions.

### 3. Product Associations
- Discovers products frequently purchased together.
- Uses the Apriori algorithm.
- Generates association rules.
- Helps businesses with product recommendations and cross-selling strategies.

### 4. Sales Analytics
- Analyzes sales performance.
- Displays monthly sales trends.
- Identifies top-selling products and countries.
- Provides important business metrics through interactive visualizations.

## Technologies Used

- **Programming Language:** Python
- **Frontend:** Streamlit
- **Data Processing:** Pandas, NumPy
- **Machine Learning:** Scikit-learn
- **Association Rule Mining:** MLxtend
- **Data Visualization:** Matplotlib, Plotly (where used)
- **Model Storage:** Joblib
- **Development Environment:** VS Code

## Algorithms Used

- RFM Analysis
- K-Means Clustering
- Logistic Regression
- Random Forest
- Apriori Algorithm

## Project Structure

```text
customer-behaviour-prediction/
│
├── backend/
│   ├── data_preprocessing.py
│   ├── model_comparison.py
│   ├── product_associations.py
│   ├── purchase_prediction.py
│   ├── rfm_analysis.py
│   ├── sales_analytics.py
│   └── save_segmentation.py
│
├── frontend/
│   ├── Home.py
│   ├── style.css
│   ├── style_config.py
│   └── pages/
│       ├── 1_Customer_Segmentation.py
│       ├── 2_Purchase_Prediction.py
│       ├── 3_Product_Associations.py
│       └── 4_Sales_Analytics.py
│
├── dataset/
│   ├── raw/
│   └── processed/
│
├── models/
│
├── scripts/
├── config.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sailajavinti/customer-behaviour-prediction.git
```

### 2. Navigate to the project folder

```bash
cd customer-behaviour-prediction
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the virtual environment

For Linux/macOS:

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run frontend/Home.py
```

The application will open in your browser.

## Datasets

The project uses two datasets for different analytical purposes:

- **Online Retail Dataset:** Used for customer segmentation, product associations, and sales analytics.
- **Online Shoppers Purchasing Intention Dataset:** Used for session-based purchase prediction.

The datasets are analyzed separately because they contain different types of information.

## Project Objectives

- Understand customer purchasing behaviour.
- Identify valuable and at-risk customer segments.
- Predict online purchase intentions.
- Discover relationships between products.
- Analyze sales trends and business performance.
- Support data-driven business decisions.

## Future Enhancements

- Deploy the application online.
- Add more advanced recommendation techniques.
- Improve prediction performance through further experimentation.
- Introduce additional interactive business reports.

## Author

**Sailaja Vinti**

GitHub: [@sailajavinti](https://github.com/sailajavinti)

---

*Developed as an academic Machine Learning project.*