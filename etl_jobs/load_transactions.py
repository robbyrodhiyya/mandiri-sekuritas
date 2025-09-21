from utils.config_loader import config_database
from helpers.db_helper import PostgresHelper
import pandas as pd

pg_helper = PostgresHelper(config_database)

def run_etl():
    # extract
    source_path = '/mnt/c/Users/MyBook Hype AMD/Documents/Robby/transactions_data.csv'

    chunk_size = 100000

    for i, chunk in enumerate(pd.read_csv(source_path, chunksize=chunk_size)):
        # transform
        chunk['date'] = pd.to_datetime(chunk['date'])
        chunk['amount'] = chunk['amount'].str.replace('$','').astype(float)
        print(f"[chunk {i}] {len(chunk)} rows after cleaning")

        # load
        pg_helper.insert_to_sql(db_name='main', table_name='transactions_data', df=chunk, method='append')
        
    print('load transactions succeed')


if __name__ == "__main__":
    run_etl()
