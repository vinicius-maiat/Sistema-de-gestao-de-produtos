# Validação dos dados digitados pelo usuário (RF06)

import math


def validar_produto(nome, preco, quantidade, categoria):
    """Confere os dados de um produto, se entrou certo ou errado.

    verificação de dados, retorna (dados, None) se estiver tudo certo, onde dados é a tupla
    (nome, preco, quantidade, categoria) já convertida para os tipos certos.
    Se houver problema, retorna (None, "mensagem explicando o erro").
    """
    nome = nome.strip()
    categoria = categoria.strip()

    if not nome:
        return None, "Informe o nome do produto."
    if len(nome) > 100:
        return None, "O nome pode ter no máximo 100 caracteres."

    if not categoria:
        return None, "Informe a categoria do produto."
    if len(categoria) > 50:
        return None, "A categoria pode ter no máximo 50 caracteres."

    # aceita vírgula ou ponto como separador decimal (12,50 ou 12.50)
    try:
        preco_convertido = float(str(preco).strip().replace(",", "."))
    except ValueError:
        return None, "Preço inválido. Use apenas números, por exemplo: 12,50."
    if not math.isfinite(preco_convertido):
        return None, "Preço inválido. Use apenas números, por exemplo: 12,50."
    if preco_convertido <= 0:
        return None, "O preço deve ser maior que zero."

    try:
        quantidade_convertida = int(str(quantidade).strip())
    except ValueError:
        return None, "Quantidade inválida. Use apenas números inteiros, por exemplo: 10."
    if quantidade_convertida < 0:
        return None, "A quantidade não pode ser negativa."

    return (nome, round(preco_convertido, 2), quantidade_convertida, categoria), None
