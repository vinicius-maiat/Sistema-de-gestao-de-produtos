from banco import conectar


def excluir_produto(id_produto):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "DELETE FROM produtos WHERE id = ?",
        (id_produto,)
    )

    conexao.commit()

    if cursor.rowcount == 0:
        conexao.close()
        return False

    conexao.close()
    return True