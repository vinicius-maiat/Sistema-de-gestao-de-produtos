#Pegue a função criar_tabela que está dentro de banco.py
from banco import criar_tabela

#importa a função "iniciar", criada em "interface.py" (abre a tela do sistema)
from interface import iniciar


if __name__ == "__main__":
    #garante que o banco e a tabela existem antes de abrir a tela
    criar_tabela()
    iniciar()