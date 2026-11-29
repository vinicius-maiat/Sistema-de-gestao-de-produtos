#Pegue a função criar_tabela que está dentro de banco.py
from banco import criar_tabela

#importa a função "cadastrar_produto", craida em "cadastro.py"
from cadastro import cadastrar_produto

#importa a função "consultar_produto", craida em "consultas.py"
from consultas import consultar_produtos

criar_tabela()

print("Banco de dados criado com sucesso!")

cadastrar_produto()

consultar_produtos()

