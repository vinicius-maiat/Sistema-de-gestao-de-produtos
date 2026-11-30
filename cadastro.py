#função para conectar com o banco
from banco import conectar

def cadastrar_produto(nome, preco, quantidade, categoria):
    #Cadastra um produto no banco (os dados já chegam validados pela tela)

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
