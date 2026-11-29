#função para conectar com o banco
from banco import conectar

def cadastrar_produto():
    print("\n\nCADASTRO DE PRODUTO")

    #o id é criado automaticamente pelo banco, não precisa ser informado
    nome = input("Nome do produto: ")
    preco = float(input("Preço do produto: "))
    quantidade = int(input("Quantidade do produto: "))
    categoria = input("Categoria do produto: ")

    conexao = conectar()
    cursor = conexao.cursor()

    #inserindo os dados no bannco
    #"?" são parâmetros que recebem os valores informados
    cursor.execute("""
        INSERT INTO produtos (nome, preco, quantidade, categoria)
        VALUES (?, ?, ?, ?)
    """, (nome, preco, quantidade, categoria))

    #salvando as informações
    conexao.commit() #confirma e salva as alterações
    conexao.close() #encerra a conexão

    print("\nProduto cadastrado com sucesso!")
