import mysql.connector

def obter_conexao():
    return mysql.connector.connect(
        host='192.168.11.233',
        user='root',
        password='',
        database='farmacia1'
    )
