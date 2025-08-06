
from config import estados, API_KEY, URL_API
import requests
import pandas as pd
import os
from datetime import datetime


def coletar_e_salvar():

    for estado in estados:
        parameter = {
        'key': API_KEY,
        'q': estado,
        'lang': 'pt'
        }
        
        response = requests.get(URL_API+'/current.json', params=parameter)


        if response.status_code == 200:
            data = response.json()
        else:
            print(f'{estado} não encontrado.')


        registro = {
            'cidade':[data['location']['name']],
            'estado':[data['location']['region']],
            'temperatura_c': [data['current']['temp_c']],
            'temperatura_f': [data['current']['temp_f']],
            'condicao': [data['current']['condition']['text']],
            'umidade': [data['current']['humidity']],
            'hora_api': [data['location']['localtime']],
            'chave_unica': [f"{data['location']['name']}_{datetime.now().strftime('%Y-%m-%d %H:%M')}"],
        }


        # Escrevendo código

        df = pd.DataFrame(registro)
        
        # Verificando se o csv existe.
        arquivo_existente = os.path.exists('dados.csv')
        
        df.to_csv('dados.csv', index=False, header=not arquivo_existente, mode='a')
    