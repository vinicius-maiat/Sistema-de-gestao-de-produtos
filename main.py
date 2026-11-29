#Pegue a função criar_tabela que está dentro de banco.py
from banco import criar_tabela

#importa a função "cadastrar_produto", craida em "cadastro.py"
from cadastro import cadastrar_produto

#importa a função "consultar_produto", craida em "consultas.py"
from consultas import consultar_produtos

#importa a função "atualizar_produto()", craida em "atualizacoes.py"
from atualizacoes import atualizar_produto

#importa a função "excluir_produto()()", craida em "exclusoes.py"
from exclusoes import excluir_produto


criar_tabela()

print("Banco de dados criado com sucesso!")

cadastrar_produto()

consultar_produtos()

id_produto = int(input("\nDigite o ID do produto que deseja atualizar: "))
nome = input("Digite o novo nome: ")
preco = float(input("Digite o novo preço: "))
quantidade = int(input("Digite a nova quantidade: "))
categoria = input("Digite a nova categoria: ")

atualizar_produto(id_produto, nome, preco, quantidade, categoria)

id_exclusao = int(input("\nDigite o ID do produto que deseja excluir: "))
excluir_produto(id_exclusao)