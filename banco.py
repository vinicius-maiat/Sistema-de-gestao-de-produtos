# Aqui fica o código que conversa com o banco 

import sqlite3

# função para conectar o banco e criar o banco 

def conectar():
    return sqlite3.connect("banco.db")

# função pra mostrar pro banco como os produtos vão serr armazenados 

def criar_tabela():
    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            preco REAL NOT NULL,
            quantidade INTEGER NOT NULL,
            categoria TEXT
        )
    """)

    conexao.commit()
    conexao.close()
