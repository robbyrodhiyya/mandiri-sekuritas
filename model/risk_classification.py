from utils.config_loader import config_database, config_report
from helpers.db_helper import PostgresHelper
from helpers.gsheet_helper import GSheetHelper
from helpers.report_helper import ReportAccessor
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

import pandas as pd
import numpy as np

pg_helper = PostgresHelper(config_database)
gs_helper = GSheetHelper()
report = ReportAccessor(config_report)

def get_data():
    q = open("sql_data/03_user_trx_lifetime.sql", "r").read()
    result = pg_helper.execute(db_name='main', query=q)
    return result

def run_etl():
    df = get_data()

    col_to_int = ['user_id']
    col_to_float = ['total_debt', 'credit_score', 'income', 'lifetime_income', 'total_spending', 'spending_to_income_ratio']
    df[col_to_int] = df[col_to_int].astype(int)
    df[col_to_float] = df[col_to_float].astype(float)
    df = df.drop(columns=['income'], axis=1)
    df = df.replace(np.nan, 0)

    features = ["spending_to_income_ratio", "credit_score", "total_debt"]
    X = df[features]
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    df["cluster_id"] = kmeans.fit_predict(X_scaled)

    cluster_profile = df.groupby("cluster_id")[features].mean()
    cluster_profile = cluster_profile.reset_index(drop=False)

    gs_helper.insert_dataframe_to_existing_spreadsheet(spreadsheet_id=report.transactions, df=df, worksheet_index=1)

    gs_helper.insert_dataframe_to_existing_spreadsheet(spreadsheet_id=report.transactions, df=cluster_profile, worksheet_index=2)


if __name__ == "__main__":
    run_etl()

