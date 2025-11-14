import sqlite3

def atualizar(id_prod, nome, preco, estoque):
    conexao = sqlite3.connect("produtos.db")
    cursor = conexao.cursor()
    cursor.execute("""
        UPDATE produtos SET nome=?, preco=?, estoque=? WHERE id=?
    """, (nome, preco, estoque, id_prod))
    conexao.commit()
    conexao.close()
