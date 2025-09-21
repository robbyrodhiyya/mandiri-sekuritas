from utils.config_loader import config_database
from helpers.db_helper import PostgresHelper
import pandas as pd

pg_helper = PostgresHelper(config_database)

def run_etl():
    # extract
    source_path = '/mnt/c/Users/MyBook Hype AMD/Documents/Robby/users_data.csv'
    df = pd.read_csv(source_path)

    # transform
    df['per_capita_income'] = df['per_capita_income'].str.replace('$','').astype(float)
    df['yearly_income'] = df['yearly_income'].str.replace('$','').astype(float)
    df['total_debt'] = df['total_debt'].str.replace('$','').astype(float)

    # load
    pg_helper.insert_to_sql(db_name='main', table_name='users_data', df=df)
    print('load users succeed')
    

if __name__ == "__main__":
    run_etl()
