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
    q = open("sql_data/04_card_summary.sql", "r").read()
    result = pg_helper.execute(db_name='main', query=q)
    return result

def run_etl():
    df = get_data()

    col_to_int = ['card_id', 'user_id', 'num_cards_issued', 'card_age_years', 'year_pin_last_changed']
    col_to_float = ['credit_limit']
    col_to_str_date = ['acct_open_date']
    df[col_to_int] = df[col_to_int].astype(int)
    df[col_to_float] = df[col_to_float].astype(float)
    df[col_to_str_date] = df[col_to_str_date].astype(str)
    df = df.replace(np.nan, 0)

    gs_helper.insert_dataframe_to_existing_spreadsheet(spreadsheet_id=report.cards, df=df, worksheet_index=0)


if __name__ == "__main__":
    run_etl()

