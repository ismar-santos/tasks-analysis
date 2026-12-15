'''
Implementa as funções de ETL: extração de dados com Tasks API, transformação de colunas importantes
e carga com Sheets API. 
'''

import pandas as pd
from datetime import datetime

from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from config import TASKLIST_ID, SPREADSHEET_ID, SPREADSHEET_RANGE



# Extração
def get_tasks(creds):
    try:
        service = build('tasks', 'v1', credentials=creds)

        # Chama a Tasks API
        results = service.tasks().list(
            tasklist=TASKLIST_ID,
            showCompleted=True,
            showHidden=True
        ).execute()

        return  pd.json_normalize(results['items'])
    
    except HttpError as err:
        return err

# Transformação
def transform_tasks(df):
    df = df.rename(columns={'id': 'task_id'}) # Para conformidade com chave estrangeira da tabela events
    date = datetime.now().date()
    df['date'] = str(date) # Data atual para os novos dados
    df['completed'] = df['completed'].apply(pd.notna) # Converte coluna completed para booleano

    return df[['task_id', 'date', 'completed']]

# Carga
def update_sheets(df, creds):
    try:
        service = build('sheets', 'v4', credentials=creds)

        # Chama a Sheets API
        sheet = service.spreadsheets()
        result = (
            sheet.values()
            .append(
                spreadsheetId=SPREADSHEET_ID,
                range=SPREADSHEET_RANGE,
                insertDataOption='INSERT_ROWS',
                valueInputOption='USER_ENTERED',
                body={'values': df.values.tolist()}
            )
            .execute()
        )
        print('Pipeline executado com sucesso.')
        print(f'{(result.get('updates').get('updatedRows'))} linhas adicionadas.')
    
    except HttpError as err:
        print(err)