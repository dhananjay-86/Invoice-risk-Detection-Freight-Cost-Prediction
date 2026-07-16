# 🚚 Invoice Risk Detection & Freight Cost Prediction

An end-to-end Machine Learning project that predicts **Freight Cost** and identifies **High-Risk Vendor Invoices** using **Python, SQL, Scikit-learn, SQLite, and Streamlit**.

---

## 📑 Table of Contents

- <a href="#project-overview">📌 Project Overview</a>
- <a href="#business-objectives">🎯 Business Objectives</a>
- <a href="#data-sources">📁 Data Sources</a>
- <a href="#exploratory-data-analysis">📊 Exploratory Data Analysis (EDA)</a>
- <a href="#models-used">🤖 Models Used</a>
- <a href="#evaluation-metrics">📈 Evaluation Metrics</a>
- <a href="#end-to-end-application">💻 End-to-End Application</a>
- <a href="#project-structure">📂 Project Structure</a>
- <a href="#how-to-run-this-project">⚙️ How to Run This Project</a>
- <a href="#author-contact">👨‍💻 Author & Contact</a>

---

<h2><a id="project-overview"></a>📌 Project Overview</h2>

This project implements an **end-to-end Machine Learning system** designed to help finance teams automate invoice analysis by:

1. Predicting the expected **Freight Cost** for vendor invoices.
2. Flagging **High-Risk Vendor Invoices** requiring manual review based on abnormal freight, cost, and operational patterns.

The project demonstrates the complete Data Science workflow including **SQL data extraction, feature engineering, exploratory data analysis, machine learning, model evaluation, and deployment using Streamlit**.

---

<h2><a id="business-objectives"></a>🎯 Business Objectives</h2>

## 1️⃣ Freight Cost Prediction (Regression)

### Objective

Predict the expected freight cost using invoice quantity, invoice value, and historical purchasing behavior.

### Why it Matters

- Improve procurement planning
- Reduce freight estimation errors
- Support budgeting and vendor negotiation
- Improve margin analysis

<p align="center">
  <img src="images/freight_prediction.png" width="900">
</p>

---

## 2️⃣ Invoice Risk Flagging (Classification)

### Objective

Predict whether an invoice should be flagged for manual approval due to abnormal cost, freight, or operational patterns.

### Why it Matters

- Reduce financial leakage
- Detect abnormal invoices early
- Improve audit efficiency
- Reduce manual workload

<p align="center">
  <img src="images/invoice_risk_flagging.png" width="900">
</p>

---

<h2><a id="data-sources"></a>📁 Data Sources</h2>

The project uses a relational SQLite database.

Database:

```
inventory.db
```

Tables used:

- vendor_invoice
- purchases
- purchase_prices
- begin_inventory
- end_inventory

Invoice-level features are created using SQL aggregation queries before applying Machine Learning.

---

<h2><a id="exploratory-data-analysis"></a>📊 Exploratory Data Analysis (EDA)</h2>

Business-driven analysis was performed to answer questions such as:

- Do flagged invoices have higher financial exposure?
- Does freight increase with invoice quantity?
- Does freight depend on invoice value?
- Which vendors contribute the highest freight costs?

Statistical hypothesis testing (T-Test) was performed to validate business assumptions.

---

<h2><a id="models-used"></a>🤖 Models Used</h2>

### Freight Cost Prediction

- Linear Regression ✅ Final Model
- Decision Tree Regressor
- Random Forest Regressor

---

### Invoice Risk Flagging

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier ✅ Final Model

Hyperparameter tuning was performed using **GridSearchCV** with **F1-Score** as the optimization metric.

---

<h2><a id="evaluation-metrics"></a>📈 Evaluation Metrics</h2>

### Regression

- MAE
- RMSE
- R² Score

### Classification

- Accuracy
- Precision
- Recall
- F1-Score
- Classification Report
- Feature Importance

---

<h2><a id="end-to-end-application"></a>💻 End-to-End Application</h2>

The Streamlit application allows users to:

- Predict Freight Cost
- Predict Invoice Risk
- Generate real-time predictions
- Display easy-to-understand outputs

---

## 🏠 Home Page

<p align="center">
<img src="images/home_page.png" width="900">
</p>

---

## 🚚 Freight Cost Prediction

<p align="center">
<img src="images/freight_prediction.png" width="900">
</p>

---

## 🚩 Invoice Risk Flagging

<p align="center">
<img src="images/invoice_flagging.png" width="900">
</p>

---

<h2><a id="project-structure"></a>📂 Project Structure</h2>

```text
invoice-risk-detection-freight-cost-prediction/
│
├── data/
│   └── inventory.db
│
├── freight_cost_prediction/
│   ├── data_preprocessing.py
│   ├── model_evaluation.py
│   └── train.py
│
├── invoice_flagging/
│   ├── data_preprocessing.py
│   ├── modeling_evaluation.py
│   └── train.py
│
├── inference/
│   ├── predict_freight.py
│   └── predict_invoice_flag.py
│
├── models/
│   ├── predict_freight_model.pkl
│   ├── scaler.pkl
│   └── predict_flag_invoice.pkl
│
├── notebooks/
│   ├── Invoice Flagging.ipynb
│   └── Predicting Freight Cost.ipynb
│
├── images/
│   ├── home_page.png
│   ├── freight_prediction.png
│   └── invoice_flagging.png
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

<h2><a id="how-to-run-this-project"></a>⚙️ How to Run This Project</h2>

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/invoice-risk-detection-freight-cost-prediction.git

cd invoice-risk-detection-freight-cost-prediction
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv .venv
```

Activate it:

Windows

```bash
.venv\Scripts\activate
```

Mac/Linux

```bash
source .venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Train the Models

```bash
python freight_cost_prediction/train.py

python invoice_flagging/train.py
```

---

### 5️⃣ Run Inference

```bash
python inference/predict_freight.py

python inference/predict_invoice_flag.py
```

---

### 6️⃣ Launch the Streamlit Application

```bash
streamlit run app.py
```

---

<h2><a id="author-contact"></a>👨‍💻 Author & Contact</h2>

**Dhananjay Katre**

📧 Email: katremonu86@gmail.com

---

