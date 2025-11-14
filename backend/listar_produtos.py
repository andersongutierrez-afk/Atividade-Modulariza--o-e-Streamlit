import sqlite3

def listar():
    conexao = sqlite3.connect("produtos.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM produtos")
    dados = cursor.fetchall()
    conexao.close()
    return dados
