from etl_jobs import load_users, load_cards, load_transactions
from reports import get_user_data, get_user_transaction, get_card_data
from model import risk_classification

def load_data_sources():
    load_users.run_etl()
    load_cards.run_etl()
    load_transactions.run_etl()

def generate_reports():
    get_user_data.run_etl()
    get_user_transaction.run_etl()
    get_card_data.run_etl()

def classification():
    risk_classification.run_etl()

if __name__ == "__main__":
    load_data_sources()
    generate_reports()
    classification()