from utils.config_loader import config_database, config_report
from helpers.db_helper import PostgresHelper
from helpers.gsheet_helper import GSheetHelper
from helpers.report_helper import ReportAccessor

import pandas as pd
import numpy as np

pg_helper = PostgresHelper(config_database)
gs_helper = GSheetHelper()
report = ReportAccessor(config_report)

def get_data():
    q = open("sql_data/02_user_trx_summary_yearly.sql", "r").read()
    result = pg_helper.execute(db_name='main', query=q)
    return result

def run_etl():
    df = get_data()

    col_to_int = ['user_id', 'age', 'year', 'num_cards', 'total_transactions']
    col_to_float = ['income', 'total_volume', 'avg_transaction']
    df[col_to_int] = df[col_to_int].astype(int)
    df[col_to_float] = df[col_to_float].astype(float)
    df = df.replace(np.nan, 0)

    gs_helper.insert_dataframe_to_existing_spreadsheet(spreadsheet_id=report.transactions, df=df, worksheet_index=0)


if __name__ == "__main__":
    run_etl()

