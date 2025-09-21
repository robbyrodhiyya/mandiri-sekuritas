from utils.config_loader import config_database
from helpers.db_helper import PostgresHelper
import pandas as pd

pg_helper = PostgresHelper(config_database)

def run_etl():
    # extract
    source_path = '/mnt/c/Users/MyBook Hype AMD/Documents/Robby/cards_data.csv'
    df = pd.read_csv(source_path)

    # transform
    df['credit_limit'] = df['credit_limit'].str.replace('$','').astype(float)
    df['expires'] = pd.to_datetime(df['expires'], format='%m/%Y')
    df['acct_open_date'] = pd.to_datetime(df['acct_open_date'], format='%m/%Y')

    # load
    pg_helper.insert_to_sql(db_name='main', table_name='cards_data', df=df)
    print('load cards succeed')
    

if __name__ == "__main__":
    run_etl()
