import sqlite3

def deletar(id_prod):
    conexao = sqlite3.connect("produtos.db")
    cursor = conexao.cursor()
    cursor.execute("DELETE FROM produtos WHERE id=?", (id_prod,))
    conexao.commit()
    conexao.close()
