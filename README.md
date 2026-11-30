<div align="center">

<img src="imagens/logo.png" alt="Logomarca do Verdurão do Zé" width="220">

# Verdurão do Zé: Sistema de Gestão de Produtos

CRUD completo em **Python**, com interface gráfica em **Tkinter** e armazenamento em **SQLite**.

</div>

---

## Sumário

1. [Descrição e objetivo](#1-descrição-e-objetivo)
2. [Problema que o sistema resolve](#2-problema-que-o-sistema-resolve)
3. [Integrantes da equipe](#3-integrantes-da-equipe)
4. [Tecnologias utilizadas](#4-tecnologias-utilizadas)
5. [Funcionalidades implementadas](#5-funcionalidades-implementadas)
6. [Instalação e execução](#6-instalação-e-execução)
7. [Armazenamento dos dados](#7-armazenamento-dos-dados)
8. [Exemplos de utilização](#8-exemplos-de-utilização)
9. [Capturas de tela](#9-capturas-de-tela)
10. [Estrutura do projeto](#10-estrutura-do-projeto)
11. [Identidade visual](#11-identidade-visual)
12. [Como testar](#12-como-testar)
13. [Desenvolvimento no GitHub](#13-desenvolvimento-no-github)
14. [Possíveis melhorias](#14-possíveis-melhorias)

---

## 1. Descrição e objetivo

O **Verdurão do Zé** é um sistema de gerenciamento de produtos para uma hortifruti (frutas, verduras, legumes e grãos). Ele permite **cadastrar, consultar, atualizar e excluir** produtos do estoque por meio de uma interface gráfica simples e colorida, com os dados guardados em um banco de dados local.

O projeto foi desenvolvido como trabalho final da disciplina **Linguagem de Programação** (professor Allanyo Santos) e implementa as quatro operações fundamentais de um CRUD:

| Operação | Significado | No sistema |
|---|---|---|
| **C**reate | Criar | Cadastrar um novo produto |
| **R**ead | Ler | Listar e buscar produtos |
| **U**pdate | Atualizar | Editar os dados de um produto |
| **D**elete | Excluir | Remover um produto, com confirmação |

## 2. Problema que o sistema resolve

Pequenos comércios de alimentos, como feiras e hortifrutis, muitas vezes controlam o estoque em cadernos ou de cabeça. Isso causa:

- produtos que acabam sem ninguém perceber;
- preços desatualizados ou anotados em lugares diferentes;
- falta de uma visão geral de quanto dinheiro está parado em estoque.

O sistema centraliza essas informações em um só lugar. O comerciante vê todos os produtos, o preço e a quantidade de cada um, o **valor total em estoque** e um **destaque automático** para os itens com pouca quantidade, o que ajuda a decidir o que precisa ser reposto.

## 3. Integrantes da equipe

| Nome |
|---|
| Ingrid Gabrielly Pereira Matias |
| Vinicius Maia Torres de Andrade |

## 4. Tecnologias utilizadas

| Tecnologia | Uso no projeto |
|---|---|
| **Python 3.8 ou superior** | Linguagem principal |
| **Tkinter** (biblioteca padrão) | Interface gráfica (janela, formulário, tabela e menu) |
| **SQLite** (módulo `sqlite3`, biblioteca padrão) | Banco de dados e persistência |
| **Git e GitHub** | Versionamento e entrega |
| **VS Code** | Ambiente de desenvolvimento |

O projeto **não usa bibliotecas externas**: tudo vem com o Python. Não é preciso instalar nada com `pip`.

## 5. Funcionalidades implementadas

### Requisitos do projeto

| Código | Requisito | Como foi atendido |
|---|---|---|
| RF01 | Cadastro (Create) | Formulário com nome, categoria, preço e quantidade; botão **Cadastrar** |
| RF02 | Consulta (Read) | Tabela com todos os produtos e busca por nome, categoria ou ID |
| RF03 | Atualização (Update) | Ao clicar num produto, os dados vão para o formulário; botão **Atualizar** salva as mudanças |
| RF04 | Exclusão (Delete) | Botão **Excluir** com janela de confirmação antes de apagar |
| RF05 | Menu de navegação | Barra de menu (**Arquivo**, **Produtos**, **Ajuda**) e botões de ação na tela |
| RF06 | Validação de dados | Todos os campos são conferidos antes de salvar (veja a tabela abaixo) |
| RF07 | Persistência | Dados salvos em SQLite; continuam disponíveis depois de fechar o programa |

### Validações (RF06)

| Campo | Regra | Exemplo de mensagem |
|---|---|---|
| Nome | Obrigatório, até 100 caracteres | "Informe o nome do produto." |
| Categoria | Obrigatória, até 50 caracteres | "Informe a categoria do produto." |
| Preço | Número maior que zero; aceita vírgula ou ponto (`12,50` ou `12.50`) | "Preço inválido. Use apenas números, por exemplo: 12,50." |
| Quantidade | Número inteiro, zero ou maior | "A quantidade não pode ser negativa." |

Além das validações de campos, o sistema trata:

- tentativa de **atualizar ou excluir sem selecionar** um produto (aviso na tela);
- produto que **já não existe mais** no banco (mensagem de erro e a lista é recarregada);
- **erros do banco de dados** (`sqlite3.Error`), exibidos em uma janela de erro em vez de fechar o programa.

### Recursos extras

- **Busca ao vivo:** a lista é filtrada a cada letra digitada, por nome, categoria ou ID.
- **Alerta de estoque baixo:** produtos com **5 unidades ou menos** ficam destacados em laranja.
- **Valor total em estoque** e **contador de produtos** no rodapé da janela.
- **Atalho Enter:** nos campos do formulário, cadastra (ou atualiza, se houver um produto selecionado).
- **Mensagem de lista vazia**, orientando o usuário a cadastrar o primeiro produto.
- **Migração automática do banco:** bancos criados em versões antigas do projeto (sem a coluna `categoria`) são atualizados sozinhos, sem perder dados.

## 6. Instalação e execução

### Pré-requisitos

- **Python 3.8 ou superior** ([python.org](https://www.python.org/downloads/)).
  - No Windows, mantenha marcada a opção **tcl/tk and IDLE** durante a instalação, pois é ela que inclui o Tkinter.
  - No Linux (Debian/Ubuntu), se necessário: `sudo apt install python3-tk`
- **Git** (opcional, apenas para clonar o repositório).

Para conferir se o Python está instalado:

```bash
python --version
```

### Passo a passo

**1. Baixe o projeto**

```bash
git clone https://github.com/vinicius-maiat/Sistema-de-gestao-de-produtos.git
cd Sistema-de-gestao-de-produtos
```

Também é possível baixar o `.zip` pelo botão **Code > Download ZIP** no GitHub e extrair a pasta.

**2. Execute o sistema**

```bash
python main.py
```

Se `python` não for reconhecido, tente `py main.py` (Windows) ou `python3 main.py` (Linux e macOS).

**3. Use o sistema**

A janela abre sozinha. Na primeira execução, o arquivo do banco de dados (`banco.db`) é criado automaticamente, então não é preciso configurar nada.

> Execute sempre o **`main.py`**. É ele que prepara o banco de dados antes de abrir a tela.

### Problemas comuns

| Sintoma | Solução |
|---|---|
| `No module named 'tkinter'` | Reinstale o Python com a opção **tcl/tk** (Windows) ou instale `python3-tk` (Linux) |
| `No module named 'banco'` | O terminal está na pasta errada; entre na pasta do projeto com `cd` |
| Janela sem a logo | Verifique se existe o arquivo `imagens/logo.png` |
| `database is locked` | Feche as outras janelas do programa que estejam abertas |

## 7. Armazenamento dos dados

Os dados ficam em um banco **SQLite**, no arquivo `banco.db`, na mesma pasta do código. O SQLite é um banco de dados contido em um único arquivo, que não precisa de servidor nem de instalação, e o módulo `sqlite3` já faz parte do Python.

### Estrutura da tabela `produtos`

| Coluna | Tipo | Restrições | Descrição |
|---|---|---|---|
| `id` | INTEGER | Chave primária, autoincremento | Identificador único, gerado pelo banco |
| `nome` | TEXT | Obrigatório | Nome do produto |
| `preco` | REAL | Obrigatório | Preço unitário em reais |
| `quantidade` | INTEGER | Obrigatório | Quantidade em estoque |
| `categoria` | TEXT | Opcional no banco | Categoria (ex.: Frutas, Verduras, Grãos) |

```sql
CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    preco REAL NOT NULL,
    quantidade INTEGER NOT NULL,
    categoria TEXT
)
```

### Integridade e segurança dos dados

- **Consultas parametrizadas:** todos os comandos SQL usam `?` para receber os valores, o que evita *SQL Injection* e erros com aspas e caracteres especiais.
- **Validação antes de gravar:** os dados só chegam ao banco depois de passar por `validacoes.py`.
- **Confirmação de operações:** cada alteração só é gravada após `commit()`, e as conexões são sempre fechadas.
- **Caminho fixo do banco:** o arquivo `banco.db` é localizado a partir da pasta do código, então o sistema funciona não importa de onde seja executado.
- **Migração automática:** ao iniciar, o sistema verifica se a coluna `categoria` existe e a adiciona caso o banco seja de uma versão antiga.

> O `banco.db` está listado no `.gitignore`, então cada computador cria o seu próprio banco na primeira execução. Isso evita que dados de teste de uma pessoa sobrescrevam os de outra.

## 8. Exemplos de utilização

### Cadastrar um produto

1. No formulário à esquerda, preencha:
   - **Nome:** `Banana prata`
   - **Categoria:** `Frutas`
   - **Preço (R$):** `6,50`
   - **Quantidade:** `40`
2. Clique em **Cadastrar** (ou aperte **Enter**).
3. O produto aparece na tabela e a mensagem "Produto cadastrado com sucesso!" é exibida.

### Consultar e buscar

- A tabela mostra todos os produtos, com ID, nome, categoria, preço e quantidade.
- Digite no campo **Buscar** para filtrar. Por exemplo, `fru` mostra os produtos da categoria Frutas, e `3` mostra o produto de ID 3.
- Linhas em **laranja** indicam estoque baixo (5 unidades ou menos).

### Atualizar um produto

1. Clique no produto desejado na tabela. Os dados vão para o formulário e o título muda para "Editando o produto N".
2. Altere o que for necessário, por exemplo o preço de `6,50` para `7,00`.
3. Clique em **Atualizar**.

### Excluir um produto

1. Clique no produto na tabela.
2. Clique em **Excluir**.
3. Confirme na janela "Deseja realmente excluir...?". Se escolher **Não**, nada é apagado.

### Limpar o formulário

Clique em **Limpar campos** (ou use **Produtos > Novo produto** no menu) para sair do modo de edição e voltar ao modo de cadastro.

## 9. Capturas de tela

### Tela inicial

![Tela inicial](imagens/tela-inicial.png)

### Cadastro de produto

![Cadastro](imagens/cadastro.png)

### Edição de produto

![Edição](imagens/edicao.png)

### Validação de dados

![Validação](imagens/validacao.png)

## 10. Estrutura do projeto

```
Sistema-de-gestao-de-produtos/
├── main.py              # Ponto de entrada: prepara o banco e abre a tela
├── interface.py         # Tela (Tkinter): formulário, tabela, menu e cores
├── banco.py             # Conexão com o SQLite, criação e migração da tabela
├── cadastro.py          # Create: cadastrar_produto()
├── consultas.py         # Read: consultar_produtos() e buscar_produtos()
├── atualizacoes.py      # Update: atualizar_produto()
├── exclusoes.py         # Delete: excluir_produto()
├── validacoes.py        # Validação dos dados digitados
├── banco.db             # Banco de dados (criado automaticamente)
├── imagens/
│   ├── logo.png         # Logomarca exibida no cabeçalho
│   └── *.png            # Capturas de tela usadas neste README
├── .gitignore
└── README.md
```

### Como as partes se conectam

```
 interface.py  ──►  validacoes.py   (confere os dados digitados)
      │
      ├──────────►  cadastro.py     ┐
      ├──────────►  consultas.py    │
      ├──────────►  atualizacoes.py ├──►  banco.py  ──►  banco.db
      └──────────►  exclusoes.py    ┘
```

A **lógica do CRUD fica separada da interface**. A tela só desenha os componentes e chama as funções dos outros arquivos, o que deixa o código mais organizado e fácil de testar.

## 11. Identidade visual

A interface usa as cores da logomarca do Verdurão do Zé:

| Cor | Código | Uso na interface |
|---|---|---|
| Verde escuro | `#063B18` | Cor principal: textos, faixa do cabeçalho, cabeçalho da tabela e rodapé |
| Verde folha | `#4D8B25` | Botão Cadastrar e destaques |
| Verde limão | `#A8C936` | Linha selecionada e valor total no rodapé |
| Creme | `#FFF6DF` | Fundo da janela e campos de formulário |
| Laranja | `#F28C00` | Botão Atualizar e alerta de estoque baixo |
| Vermelho | `#D71920` | Botão Excluir e mensagens de erro |
| Marrom | `#9B4B32` | Botão Limpar e detalhes |
| Branco | `#FFFFFF` | Cartões, tabela e cabeçalho |

## 12. Como testar

Roteiro usado pela equipe para validar o sistema:

- [x] Cadastrar produto com todos os campos válidos
- [x] Cadastrar com preço usando vírgula (`12,50`)
- [x] Tentar cadastrar com nome vazio, categoria vazia, preço inválido, negativo ou zero, e quantidade decimal ou negativa (todos devem ser recusados)
- [x] Buscar por nome, categoria e ID, e por algo que não existe
- [x] Conferir o destaque laranja para estoque baixo
- [x] Selecionar um produto, alterar os dados e atualizar
- [x] Tentar atualizar e excluir sem selecionar nada
- [x] Excluir com confirmação e cancelar a exclusão
- [x] **Fechar e abrir o programa para conferir se os dados permanecem**
- [x] Testar os itens do menu e o atalho Enter

## 13. Desenvolvimento no GitHub

O desenvolvimento foi registrado com commits a cada etapa do projeto (estrutura inicial, banco de dados, cadastro, consulta, atualização, exclusão, interface gráfica, validações, documentação). Para ver o histórico completo:

```bash
git log --oneline
```

Ou pela aba **Commits** do repositório no GitHub.

## 14. Possíveis melhorias

- Ordenar a tabela ao clicar nos títulos das colunas.
- Campo de data de validade, com alerta para produtos perto de vencer.
- Relatórios e exportação para CSV.
- Registro de vendas e entradas de estoque.
- Tela de login para controlar quem pode alterar os dados.

---

<div align="center">

Projeto desenvolvido para a disciplina **Linguagem de Programação**.

Ingrid Gabrielly Pereira Matias e Vinicius Maia Torres de Andrade

</div>