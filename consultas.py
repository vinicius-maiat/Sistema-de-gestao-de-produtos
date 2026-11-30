#importa a função de conexão com o banco
from banco import conectar

COLUNAS = "id, nome, preco, quantidade, categoria"

#devolve todos os produtos cadastrados: lista de (id, nome, preco, quantidade, categoria)
def consultar_produtos():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(f"SELECT {COLUNAS} FROM produtos ORDER BY id")
    produtos = cursor.fetchall()

    conexao.close()
    return produtos


#devolve os produtos cujo nome ou categoria contém o texto buscado, ou cujo id é igual a ele
def buscar_produtos(termo):
    conexao = conectar()
    cursor = conexao.cursor()

    padrao = f"%{termo}%"
    cursor.execute(f"""
        SELECT {COLUNAS} FROM produtos
        WHERE nome LIKE ? OR categoria LIKE ? OR CAST(id AS TEXT) = ?
        ORDER BY id
    """, (padrao, padrao, termo))
    produtos = cursor.fetchall()

    conexao.close()
    return produtos