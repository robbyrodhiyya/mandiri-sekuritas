from sqlalchemy import create_engine, text

import pandas as pd


class PostgresHelper:
    def __init__(self, db_configs):
        self.db_configs = db_configs
        self.engines = {}

    def get_engine(self, db_name):
        if db_name not in self.engines:
            cfg = self.db_configs[db_name]
            url = f"postgresql://{cfg['user']}:{cfg['password']}@{cfg['host']}:{cfg['port']}/{cfg['name']}"
            self.engines[db_name] = create_engine(url, pool_pre_ping=True)
        return self.engines[db_name]

    def execute(self, db_name, query, params=None, fetch=True):
        try:
            engine = self.get_engine(db_name)
            with engine.connect() as conn:
                result = conn.execute(text(query), params or {})
                if fetch:
                    df = pd.DataFrame(result.fetchall(), columns=result.keys())
                    return df
                else:
                    conn.commit()
        except Exception as e:
            print(f"Error executing query on {db_name}: {e}")
            raise

    def insert_to_sql(self, db_name, table_name, df, method='replace'):
        engine = self.get_engine(db_name)

        try:
            with engine.begin() as conn:
                if method == 'replace':
                    conn.execute(text(f"TRUNCATE TABLE {table_name} RESTART IDENTITY;"))
                    df.to_sql(table_name, conn, if_exists='append', index=False)
                elif method == 'append':
                    df.to_sql(table_name, conn, if_exists='append', index=False)
                else:
                    raise
        except Exception as e:
            print(f"Error inserting to {table_name} on {db_name}: {e}")
            raise
