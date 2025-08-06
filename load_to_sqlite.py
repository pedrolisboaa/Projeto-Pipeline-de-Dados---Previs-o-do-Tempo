import sqlite3
import pandas as pd

def csv_para_banco():
    # 1º Lendo o CSV
    df = pd.read_csv('dados.csv')

    # 2º Conectar ao bando SQlite
    conn = sqlite3.connect('clima.db')
    cursor = conn.cursor()

    # 3º Criando a tabela se não existir

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS clima(
            cidade TEXT,
            estado TEXT,
            temperatura_c REAL,
            temperatura_f REAL,
            condicao TEXT,
            umidade INTEGER,
            hora_api TEXT,
            chave_unica TEXT PRIMARY KEY
        )
    """)

    # 4º enserindo os dados

    for _, row in df.iterrows():
        cursor.execute('''
            INSERT OR IGNORE INTO clima (
                cidade, estado, temperatura_c, temperatura_f,
                condicao, umidade, hora_api, chave_unica
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            row['cidade'],
            row['estado'],
            row['temperatura_c'],
            row['temperatura_f'],
            row['condicao'],
            row['umidade'],
            row['hora_api'],
            row['chave_unica']
        ))

    conn.commit()
    conn.close()