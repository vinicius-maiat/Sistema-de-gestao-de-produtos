#importa a função de conexão com o banco
from banco import conectar

#consulta os produtos cadastrados
def consultar_produtos():
    print("\n\nCONSULTA DE PRODUTOS")

    conexao = conectar()
    cursor = conexao.cursor()

    #executa o comando para buscar todos os produtos
    cursor.execute("SELECT * FROM produtos")

    #recupera todos os registros encontrados
    produtos = cursor.fetchall()

    #verifica se existem produtos cadastrados
    if produtos:
        for produto in produtos:
            print(f"\nID: {produto[0]}")
            print(f"Nome: {produto[1]}")
            print(f"Preço: R$ {produto[2]:.2f}")
            print(f"Quantidade: {produto[3]}")
            print(f"Categoria: {produto[4]}")
    else:
        print("Nenhum produto cadastrado.")
    #encerra conexão
    conexao.close()