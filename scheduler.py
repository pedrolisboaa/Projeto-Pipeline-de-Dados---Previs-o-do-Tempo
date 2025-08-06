import schedule
import time
from load_to_sqlite import csv_para_banco
from extract_weather import coletar_e_salvar
from datetime import datetime

def tarefa():
    print(f'Iniciando a tarefa: {datetime.now()}')
    coletar_e_salvar()
    csv_para_banco()
    print(f'Fim da tarefa: {datetime.now()}')
    
schedule.every().hour.do(tarefa)

tarefa()

while True:
    schedule.run_pending()
    time.sleep(1)
    