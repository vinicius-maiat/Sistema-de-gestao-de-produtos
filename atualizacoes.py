from banco import conectar


def atualizar_produto(id_produto, nome, preco, quantidade):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        UPDATE produtos
        SET nome = ?, preco = ?, quantidade = ?
        WHERE id = ?
    """, (nome, preco, quantidade, id_produto))

    conexao.commit()

    if cursor.rowcount == 0:
        conexao.close()
        return False

    conexao.close()
    return True