import os
import gspread
import pandas as pd
from google.oauth2.service_account import Credentials

class GSheetHelper:
    def __init__(self, service_account_path=None):
        scopes = [
            'https://www.googleapis.com/auth/spreadsheets',
            'https://www.googleapis.com/auth/drive'
        ]
        if service_account_path is None:
            base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            service_account_path = os.path.join(base_path, 'config', 'gdrive_service_account.json')
        
        self.creds = Credentials.from_service_account_file(service_account_path, scopes=scopes)
        self.gc = gspread.authorize(self.creds)
        print(self.gc)

    def open_spreadsheet_by_id(self, spreadsheet_id):
        return self.gc.open_by_key(spreadsheet_id)

    def insert_dataframe_to_existing_spreadsheet(self, spreadsheet_id, df, worksheet_index=0, worksheet_name=None, start_cell='A1'):
        sh = self.open_spreadsheet_by_id(spreadsheet_id)
        worksheet = sh.get_worksheet(worksheet_index)
        if worksheet_name is not None:
            worksheet = sh.worksheet(worksheet_name)
        worksheet.clear()
        worksheet.update(start_cell, [df.columns.values.tolist()] + df.values.tolist())

    def get_df_from_spreadsheet_id(self, spreadsheet_id, worksheet_index=0, worksheet_name=None, range=None, start_row=None):
        sh = self.gc.open_by_key(spreadsheet_id)
        worksheet = sh.get_worksheet(worksheet_index)
        if worksheet_name is not None:
            worksheet = sh.worksheet(worksheet_name)
        if range:
            data = worksheet.get(range) 
        else:
            data = worksheet.get_all_values()

        if start_row:
            if not data or len(data) <= start_row:
                return pd.DataFrame()
            headers = data[start_row - 1]
            rows = data[start_row:]
        else:
            headers = data[0]
            rows = data[1:]

        return pd.DataFrame(rows, columns=headers)