from banco import conectar


def atualizar_produto(id_produto, nome, preco, quantidade, categoria):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        UPDATE produtos
        SET nome = ?, preco = ?, quantidade = ?, categoria = ?
        WHERE id = ?
    """, (nome, preco, quantidade, categoria, id_produto))
    conexao.commit()

    if cursor.rowcount == 0:
        conexao.close()
        return False

    conexao.close()
    return True