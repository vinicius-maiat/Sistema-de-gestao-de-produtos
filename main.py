#Pegue a função criar_tabela que está dentro de banco.py
from banco import criar_tabela

#importa a função "cadastrar_produto", craida em "cadastro.py"
from cadastro import cadastrar_produto

criar_tabela()

print("Banco de dados criado com sucesso!")

#executa
cadastrar_produto()