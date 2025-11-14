import sqlite3

def cadastrar(nome, preco, estoque):
    conexao = sqlite3.connect("produtos.db")
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            preco REAL,
            estoque INTEGER
        )
    """)

    cursor.execute("INSERT INTO produtos (nome, preco, estoque) VALUES (?, ?, ?)",
                (nome, preco, estoque))
    conexao.commit()
    conexao.close()
