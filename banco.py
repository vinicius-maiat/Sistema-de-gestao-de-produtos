# Aqui fica o código que conversa com o banco

import os
import sqlite3

# o banco fica sempre na mesma pasta do código, não importa de onde o programa seja executado
CAMINHO_BANCO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "banco.db")


# função para conectar com o banco (o arquivo é criado se ainda não existir)
def conectar():
    return sqlite3.connect(CAMINHO_BANCO)


# função para mostrar ao banco como os produtos serão armazenados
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

    # bancos criados em versões antigas do projeto não têm a coluna "categoria";
    # se ela não existir, adicionamos sem perder os dados já cadastrados
    cursor.execute("PRAGMA table_info(produtos)")
    colunas = [coluna[1] for coluna in cursor.fetchall()]
    if "categoria" not in colunas:
        cursor.execute("ALTER TABLE produtos ADD COLUMN categoria TEXT")

    conexao.commit()
    conexao.close()
