'''
Configura autenticação das APIs REST e identificação da lista do Tasks e planilha do Sheets.
'''

import os

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow



TASKLIST_ID = 'b2lGNTdydFVJVDMtNmJ6aw'
SPREADSHEET_ID = "1TWKBUT_2I6ZjNCvS4hxintxeTWw_8iOtucG4zL9FEOk"
SPREADSHEET_RANGE = "status!A2:C"
# Se modificar algum dos escopos abaixo, exclua o json correspondente
SCOPES_TASKS = ['https://www.googleapis.com/auth/tasks.readonly']
SCOPES_SHEETS = ['https://www.googleapis.com/auth/spreadsheets']

def get_creds(scope, api_name):
    creds = None

    # O arquivo token_{api_name}.json armazena os tokens de acesso e de atualização do usuário, e é
    # criado automaticamente quando o fluxo de autorização é concluído pela primeira vez
    if os.path.exists(f'google_api_config/token_{api_name}.json'):
        creds = Credentials.from_authorized_user_file(f'google_api_config/token_{api_name}.json', scope)

    # Se não houver credenciais (válidas) disponíveis, permita que o usuário faça login
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'google_api_config/credentials.json', scope
            )
            creds = flow.run_local_server(port=0)

        # Salva as credenciais para a próxima execução
        with open(f'google_api_config/token_{api_name}.json', 'w') as token:
            token.write(creds.to_json())

    return creds

creds_tasks = get_creds(SCOPES_TASKS, 'tasks')
creds_sheets = get_creds(SCOPES_SHEETS, 'sheets')