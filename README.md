# 📘 User Behavior & Risk Classification Analysis – Mandiri Sekuritas Technical Test

## 📌 Overview
This repository contains the technical test submission for the **Data Analyst role**.  
The objective is to analyze user behavior using public datasets (**user, card, transaction**) and communicate insights through SQL queries, curated datasets, and visual dashboards.  

The dataset includes:
- **Users** → demographics and financial info  
- **Cards** → card brand, type, credit limit, and security risks  
- **Transactions** → 13M+ records of card spending  

---

## 📂 Repository Structure
```
├── config/
│ ├── db_config.yaml
│ ├── gdrive_service_account.json
│
├── etl_jobs/
│ ├── load_cards.py
│ ├── load_transactions.py
│ ├── load_users.py
│
├── helpers/
│ ├── db_helper.py
│ ├── gsheet_helper.py
│ ├── report_helper.py
│
├── model/
│ ├── risk_classification.py
│
├── reports/
│ ├── get_card_data.py
│ ├── get_user_data.py
│ ├── get_user_transaction_data.py
│
├── sql_data/
│ ├── 01_user_summary.sql
│ ├── 02_user_trx_summary_yearly.sql
│ ├── 03_user_trx_lifetime.sql
│ ├── 04_card_summary.sql
│
├── utils/
│ ├── config_loader.py
│
├── main.py
├── README.md
├── presentation.pdf
└── requirements.txt
```
---

## ⚙️ Setup Instructions

### 1. Requirements
```
- Python 3.9+
- PostgreSQL 14+
```

### 2. Clone the repository
```bash
git clone https://github.com/robbyrodhiyya/mandiri-sekuritas.git
```

### 3. Install dependencies:
```bash
pip install -r requirements.txt
```

### 4. Run the main script:
```bash
python3 main.py
```
---
## ▶️ What python3 main.py Does
```
The script is designed as an end-to-end ETL and analysis pipeline:

1. ETL Process
    - Reads the provided CSV datasets.
    - Cleans and transforms the data.
    - Loads the curated data into Google Spreadsheets (which will be used as the data source for Looker Studio dashboards).

2. SQL Query Execution
    - Connects to PostgreSQL using SQLAlchemy.
    - Runs predefined SQL queries for user, card, and transaction analysis.
    - Performs additional transformations in Python.
    - Loads the processed data into Google Spreadsheets.

3. Simple Risk Classification Model
    - Builds a lightweight ML model to classify users’ risk categories based on curated features (spending-to-income ratio, credit score, total debt, total spending, total income).
    - Generates predictions for each user.
    - Loads the output into Google Spreadsheets for further visualization.
```