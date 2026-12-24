# Customer Intelligence & Churn Prediction System

An end-to-end machine learning and data analytics project that predicts customer churn, analyzes customer behavior, explains model predictions, and presents business insights through interactive dashboards and a web application.

## Project Overview

Customer churn is an important business challenge for subscription-based companies. This project uses machine learning and data analytics to identify customers who may discontinue their services.

## Key Features

- Data cleaning and preprocessing using Python.
- Exploratory Data Analysis (EDA).
- SQL-based customer analytics.
- Machine learning using Logistic Regression, Decision Tree, Random Forest, and XGBoost.
- Hyperparameter tuning and model evaluation.
- Model explainability using SHAP.
- Interactive Power BI dashboard.
- Streamlit application for customer churn prediction.

## Technology Stack

Python | Pandas | NumPy | Scikit-learn | XGBoost | SHAP | SQLite | Power BI | Streamlit

## Dataset

IBM Telco Customer Churn dataset containing 7,043 customer records and 21 original columns.

## Project Structure

```text
customer-churn-intelligence/
├── app/
├── data/
├── database/
├── notebooks/
├── outputs/
├── scripts/
├── requirements.txt
└── README.md
```

## Model Evaluation

Evaluation metrics include:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC

Actual model evaluation results will be added after final validation.

## Application

Run locally using:

```bash
python -m streamlit run app/app.py
```

## Future Improvements

- Deploy the application online.
- Add customer segmentation.
- Introduce automated model monitoring.
- Develop retention recommendations based on customer risk.