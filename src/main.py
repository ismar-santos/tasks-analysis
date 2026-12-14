'''
Orquestra a execução do pipeline ETL.
'''

from config import creds_tasks, creds_sheets
import etl



def main():
    df = etl.get_tasks(creds_tasks)
    df = etl.transform_tasks(df)
    etl.update_sheets(df, creds_sheets)

if __name__ == '__main__':
    main()