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
    q = open("sql_data/01_user_summary.sql", "r").read()
    result = pg_helper.execute(db_name='main', query=q)
    return result

def run_etl():
    df = get_data()

    col_to_int = ['user_id', 'current_age', 'retirement_age', 'birth_year', 'birth_month', 'total_trx']
    col_to_float = ['latitude', 'longitude', 'per_capita_income', 'yearly_income', 'total_debt', 'credit_score', 'num_cards', 'total_credit_limit', 'total_trx_amount']
    col_to_str_date = ['latest_card_open_date', 'first_trx_date', 'last_trx_date']
    df[col_to_int] = df[col_to_int].astype(int)
    df[col_to_float] = df[col_to_float].astype(float)
    df[col_to_str_date] = df[col_to_str_date].astype(str)
    df = df.replace(np.nan, 0)
    df = df.replace('None', None)

    gs_helper.insert_dataframe_to_existing_spreadsheet(spreadsheet_id=report.users, df=df, worksheet_index=0)


if __name__ == "__main__":
    run_etl()

