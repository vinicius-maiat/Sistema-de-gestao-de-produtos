# Tela do sistema (Tkinter), com a identidade visual do Verdurão do Zé.
# Toda a lógica do CRUD continua nos outros arquivos: aqui só desenhamos a tela
# e chamamos as funções de cadastro.py, consultas.py, atualizacoes.py e exclusoes.py.

import os
import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk

from atualizacoes import atualizar_produto
from cadastro import cadastrar_produto
from consultas import buscar_produtos, consultar_produtos
from exclusoes import excluir_produto
from validacoes import validar_produto

# ---------------------------------------------------------------------------
# Paleta de cores (a mesma da logomarca)
# ---------------------------------------------------------------------------
VERDE_ESCURO = "#063B18"  # cor principal
VERDE_FOLHA = "#4D8B25"   # elementos secundários e destaques
VERDE_LIMAO = "#A8C936"   # detalhes e indicadores
CREME = "#FFF6DF"         # fundos e áreas de conteúdo
LARANJA = "#F28C00"       # ações de destaque e alertas
VERMELHO = "#D71920"      # exclusões e mensagens de erro
MARROM = "#9B4B32"        # detalhes decorativos
BRANCO = "#FFFFFF"        # cartões, tabelas e campos de formulário

# tons auxiliares derivados da paleta
BORDA = "#E6DBB8"         # contorno suave dos cartões
ESTOQUE_BAIXO = "#FAD39B" # fundo das linhas com estoque baixo (tom do laranja)

# ---------------------------------------------------------------------------
# Configurações gerais
# ---------------------------------------------------------------------------
PASTA = os.path.dirname(os.path.abspath(__file__))
LIMITE_ESTOQUE_BAIXO = 5  # produtos com essa quantidade ou menos ficam destacados

FONTE = ("Segoe UI", 10)
FONTE_NEGRITO = ("Segoe UI", 10, "bold")
FONTE_TITULO = ("Segoe UI", 14, "bold")
FONTE_CABECALHO = ("Segoe UI", 22, "bold")


def moeda(valor):
    """Formata um número como moeda brasileira: 1234.5 -> R$ 1.234,50"""
    texto = f"{valor:,.2f}"
    return "R$ " + texto.replace(",", "X").replace(".", ",").replace("X", ".")


def escurecer(cor, fator=0.85):
    """Devolve a mesma cor um pouco mais escura (usada no efeito ao passar o mouse)."""
    r, g, b = (int(cor[i:i + 2], 16) for i in (1, 3, 5))
    return f"#{int(r * fator):02x}{int(g * fator):02x}{int(b * fator):02x}"


class Botao(tk.Label):
    """Botão colorido. Usamos Label porque o botão nativo ignora cores em alguns sistemas."""

    def __init__(self, pai, texto, cor, comando):
        super().__init__(pai, text=texto, bg=cor, fg=BRANCO, font=FONTE_NEGRITO,
                         pady=9, cursor="hand2")
        self._cor = cor
        self._cor_hover = escurecer(cor)
        self.bind("<Enter>", lambda _e: self.config(bg=self._cor_hover))
        self.bind("<Leave>", lambda _e: self.config(bg=self._cor))
        self.bind("<Button-1>", lambda _e: comando())


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Verdurão do Zé - Gestão de Produtos")
        self.configure(bg=CREME)
        self.minsize(960, 620)

        # produto que está selecionado na tabela (None = nenhum, ou seja, modo cadastro)
        self.id_selecionado = None
        self.nome_selecionado = ""
        self.produtos = {}  # id -> (id, nome, preco, quantidade, categoria)

        self.var_nome = tk.StringVar()
        self.var_categoria = tk.StringVar()
        self.var_preco = tk.StringVar()
        self.var_quantidade = tk.StringVar()
        self.var_busca = tk.StringVar()

        self._configurar_estilo()
        self._criar_menu()
        self._criar_cabecalho()
        self._criar_rodape()
        self._criar_corpo()

        self.atualizar_tabela()
        self._centralizar(1060, 680)

    # ------------------------------------------------------------------
    # Construção da tela
    # ------------------------------------------------------------------
    def _configurar_estilo(self):
        estilo = ttk.Style(self)
        estilo.theme_use("clam")
        estilo.configure("Treeview", background=BRANCO, fieldbackground=BRANCO,
                         foreground=VERDE_ESCURO, rowheight=30, borderwidth=0, font=FONTE)
        estilo.configure("Treeview.Heading", background=VERDE_ESCURO, foreground=CREME,
                         font=FONTE_NEGRITO, relief="flat", padding=(8, 8))
        estilo.map("Treeview.Heading", background=[("active", VERDE_FOLHA)])
        estilo.map("Treeview", background=[("selected", VERDE_LIMAO)],
                   foreground=[("selected", VERDE_ESCURO)])
        estilo.configure("Vertical.TScrollbar", background=VERDE_FOLHA, troughcolor=CREME,
                         bordercolor=CREME, arrowcolor=BRANCO, relief="flat")

    def _criar_menu(self):
        """Menu de navegação (RF05)."""
        barra = tk.Menu(self)

        arquivo = tk.Menu(barra, tearoff=0)
        arquivo.add_command(label="Atualizar lista", command=self.atualizar_tabela)
        arquivo.add_separator()
        arquivo.add_command(label="Sair", command=self.destroy)
        barra.add_cascade(label="Arquivo", menu=arquivo)

        produtos = tk.Menu(barra, tearoff=0)
        produtos.add_command(label="Novo produto (limpar campos)", command=self.limpar)
        produtos.add_command(label="Cadastrar", command=self.cadastrar)
        produtos.add_command(label="Atualizar selecionado", command=self.atualizar)
        produtos.add_command(label="Excluir selecionado", command=self.excluir)
        barra.add_cascade(label="Produtos", menu=produtos)

        ajuda = tk.Menu(barra, tearoff=0)
        ajuda.add_command(label="Sobre", command=self._mostrar_sobre)
        barra.add_cascade(label="Ajuda", menu=ajuda)

        self.config(menu=barra)

    def _criar_cabecalho(self):
        cabecalho = tk.Frame(self, bg=BRANCO)
        cabecalho.pack(fill="x")

        # a logo fica em imagens/logo.png; se o arquivo não existir, mostramos só o texto
        try:
            self.logo = tk.PhotoImage(file=os.path.join(PASTA, "imagens", "logo.png"))
            tk.Label(cabecalho, image=self.logo, bg=BRANCO).pack(side="left", padx=(24, 12), pady=8)
        except tk.TclError:
            self.logo = None

        textos = tk.Frame(cabecalho, bg=BRANCO)
        textos.pack(side="left", pady=8, padx=(0 if self.logo else 24, 0))
        tk.Label(textos, text="Gestão de Produtos", bg=BRANCO, fg=VERDE_ESCURO,
                 font=FONTE_CABECALHO).pack(anchor="w")
        tk.Label(textos, text="Cadastre, consulte, atualize e exclua os produtos do estoque.",
                 bg=BRANCO, fg=VERDE_FOLHA, font=FONTE).pack(anchor="w")

        # faixa verde sob o cabeçalho
        tk.Frame(self, bg=VERDE_ESCURO, height=6).pack(fill="x")

    def _criar_rodape(self):
        rodape = tk.Frame(self, bg=VERDE_ESCURO)
        rodape.pack(side="bottom", fill="x")
        self.lbl_resumo = tk.Label(rodape, bg=VERDE_ESCURO, fg=CREME, font=FONTE, anchor="w")
        self.lbl_resumo.pack(side="left", padx=20, pady=6)
        self.lbl_total = tk.Label(rodape, bg=VERDE_ESCURO, fg=VERDE_LIMAO, font=FONTE_NEGRITO,
                                  anchor="e")
        self.lbl_total.pack(side="right", padx=20, pady=6)

    def _criar_corpo(self):
        corpo = tk.Frame(self, bg=CREME)
        corpo.pack(fill="both", expand=True, padx=20, pady=16)
        corpo.columnconfigure(1, weight=1)
        corpo.rowconfigure(0, weight=1)

        self._criar_formulario(corpo)
        self._criar_listagem(corpo)

    def _cartao(self, pai):
        return tk.Frame(pai, bg=BRANCO, highlightbackground=BORDA, highlightthickness=1)

    def _criar_formulario(self, pai):
        cartao = self._cartao(pai)
        cartao.grid(row=0, column=0, sticky="ns", padx=(0, 16))
        interno = tk.Frame(cartao, bg=BRANCO)
        interno.pack(fill="both", expand=True, padx=18, pady=16)

        self.lbl_modo = tk.Label(interno, text="Novo produto", bg=BRANCO, fg=VERDE_ESCURO,
                                 font=FONTE_TITULO, anchor="w")
        self.lbl_modo.pack(fill="x")
        self.lbl_dica = tk.Label(interno, bg=BRANCO, fg=VERDE_FOLHA, font=FONTE, anchor="w",
                                 justify="left", wraplength=250)
        self.lbl_dica.pack(fill="x")

        campos = [
            ("Nome", self.var_nome),
            ("Preço (R$)", self.var_preco),
            ("Quantidade", self.var_quantidade),
        ]

        for i, (rotulo, variavel) in enumerate(campos):
            tk.Label(interno, text=rotulo, bg=BRANCO, fg=VERDE_ESCURO,
                    font=FONTE_NEGRITO, anchor="w").pack(fill="x", pady=(12, 3))

            entrada = tk.Entry(interno, textvariable=variavel, font=FONTE, width=30,
                            bg=CREME, fg=VERDE_ESCURO, insertbackground=VERDE_ESCURO,
                            relief="flat", highlightthickness=1,
                            highlightbackground=BORDA, highlightcolor=VERDE_FOLHA)

            entrada.pack(fill="x", ipady=6)
            entrada.bind("<Return>", lambda _e: self._salvar_com_enter())

            if i == 0:
                self.entrada_nome = entrada

        # Campo de categoria
        tk.Label(interno, text="Categoria", bg=BRANCO, fg=VERDE_ESCURO,
                font=FONTE_NEGRITO, anchor="w").pack(fill="x", pady=(12, 3))

        self.categoria_combo = ttk.Combobox(
            interno,
            textvariable=self.var_categoria,
            values=[
                "Fruta",
                "Verdura",
                "Legume",
                "Tempero",
                "Bebida",
                "Outros"
            ],
            state="readonly",
            font=FONTE,
            width=28
        )

        self.categoria_combo.pack(fill="x", ipady=6)
        self.categoria_combo.bind("<Return>", lambda _e: self._salvar_com_enter())

        Botao(interno, "Cadastrar", VERDE_FOLHA, self.cadastrar).pack(fill="x", pady=(22, 5))
        Botao(interno, "Atualizar", LARANJA, self.atualizar).pack(fill="x", pady=5)
        Botao(interno, "Excluir", VERMELHO, self.excluir).pack(fill="x", pady=5)
        Botao(interno, "Limpar campos", MARROM, self.limpar).pack(fill="x", pady=5)

        self.lbl_feedback = tk.Label(interno, bg=BRANCO, fg=VERDE_FOLHA, font=FONTE_NEGRITO,
                                     anchor="w", justify="left", wraplength=250)
        self.lbl_feedback.pack(fill="x", pady=(10, 0))

        self._modo_cadastro()

    def _criar_listagem(self, pai):
        cartao = self._cartao(pai)
        cartao.grid(row=0, column=1, sticky="nsew")
        interno = tk.Frame(cartao, bg=BRANCO)
        interno.pack(fill="both", expand=True, padx=16, pady=14)

        # linha de cima: título e busca
        topo = tk.Frame(interno, bg=BRANCO)
        topo.pack(fill="x", pady=(0, 10))
        tk.Label(topo, text="Produtos cadastrados", bg=BRANCO, fg=VERDE_ESCURO,
                 font=FONTE_TITULO).pack(side="left")
        entrada_busca = tk.Entry(topo, textvariable=self.var_busca, font=FONTE, width=26,
                                 bg=CREME, fg=VERDE_ESCURO, insertbackground=VERDE_ESCURO,
                                 relief="flat", highlightthickness=1,
                                 highlightbackground=BORDA, highlightcolor=VERDE_FOLHA)
        entrada_busca.pack(side="right", ipady=5)
        tk.Label(topo, text="Buscar por nome, categoria ou ID:", bg=BRANCO, fg=VERDE_ESCURO,
                 font=FONTE).pack(side="right", padx=(0, 8))
        # a lista é filtrada a cada letra digitada
        self.var_busca.trace_add("write", lambda *_: self.atualizar_tabela())

        # legenda embaixo (criada antes da tabela para ficar fixa no rodapé do cartão)
        legenda = tk.Frame(interno, bg=BRANCO)
        legenda.pack(side="bottom", fill="x", pady=(8, 0))
        tk.Label(legenda, text="  ", bg=ESTOQUE_BAIXO).pack(side="left")
        tk.Label(legenda, text=f"Estoque baixo ({LIMITE_ESTOQUE_BAIXO} unidades ou menos)",
                 bg=BRANCO, fg=MARROM, font=FONTE).pack(side="left", padx=6)

        # tabela com barra de rolagem
        area = tk.Frame(interno, bg=BRANCO)
        area.pack(fill="both", expand=True)

        colunas = ("id", "nome", "categoria", "preco", "quantidade")
        self.tabela = ttk.Treeview(area, columns=colunas, show="headings", selectmode="browse")
        configuracao = [
            ("id", "ID", 60, "center"),
            ("nome", "Nome", 240, "w"),
            ("categoria", "Categoria", 150, "w"),
            ("preco", "Preço", 120, "e"),
            ("quantidade", "Quantidade", 100, "e"),
        ]
        for coluna, titulo, largura, alinhamento in configuracao:
            self.tabela.heading(coluna, text=titulo)
            self.tabela.column(coluna, width=largura, anchor=alinhamento)

        self.tabela.tag_configure("par", background=BRANCO)
        self.tabela.tag_configure("impar", background=CREME)
        self.tabela.tag_configure("baixo", background=ESTOQUE_BAIXO, foreground=MARROM)

        rolagem = ttk.Scrollbar(area, orient="vertical", command=self.tabela.yview)
        self.tabela.configure(yscrollcommand=rolagem.set)
        self.tabela.pack(side="left", fill="both", expand=True)
        rolagem.pack(side="right", fill="y")
        self.tabela.bind("<<TreeviewSelect>>", self.selecionar)

        # aviso exibido sobre a tabela quando não há nada para mostrar
        self.lbl_vazio = tk.Label(self.tabela, bg=BRANCO, fg=VERDE_FOLHA, font=FONTE_TITULO,
                                  justify="center")

    def _centralizar(self, largura, altura):
        self.update_idletasks()
        x = max(0, (self.winfo_screenwidth() - largura) // 2)
        y = max(0, (self.winfo_screenheight() - altura) // 2 - 20)
        self.geometry(f"{largura}x{altura}+{x}+{y}")

    # ------------------------------------------------------------------
    # Estados do formulário
    # ------------------------------------------------------------------
    def _modo_cadastro(self):
        self.lbl_modo.config(text="Novo produto")
        self.lbl_dica.config(text="Preencha os campos e clique em Cadastrar.")

    def _modo_edicao(self, id_produto):
        self.lbl_modo.config(text=f"Editando o produto {id_produto}")
        self.lbl_dica.config(text="Altere os campos e clique em Atualizar, "
                                  "ou clique em Excluir para remover.")

    def feedback(self, texto, erro=False):
        self.lbl_feedback.config(text=texto, fg=VERMELHO if erro else VERDE_FOLHA)

    # ------------------------------------------------------------------
    # Leitura (Read)
    # ------------------------------------------------------------------
    def atualizar_tabela(self):
        termo = self.var_busca.get().strip()
        try:
            produtos = buscar_produtos(termo) if termo else consultar_produtos()
        except sqlite3.Error as erro:
            messagebox.showerror("Erro no banco de dados",
                                 f"Não foi possível ler os produtos.\n\n{erro}")
            return

        self.tabela.delete(*self.tabela.get_children())
        self.produtos = {}
        valor_total = 0.0

        for posicao, produto in enumerate(produtos):
            id_produto, nome, preco, quantidade, categoria = produto
            self.produtos[id_produto] = produto
            if quantidade <= LIMITE_ESTOQUE_BAIXO:
                tag = "baixo"
            else:
                tag = "par" if posicao % 2 == 0 else "impar"
            self.tabela.insert("", "end", iid=str(id_produto), tags=(tag,),
                               values=(id_produto, nome, categoria or "-",
                                       moeda(preco), quantidade))
            valor_total += preco * quantidade

        if produtos:
            self.lbl_vazio.place_forget()
        elif termo:
            self.lbl_vazio.config(text="Nenhum produto encontrado para essa busca.")
            self.lbl_vazio.place(relx=0.5, rely=0.4, anchor="center")
        else:
            self.lbl_vazio.config(text="Nenhum produto cadastrado ainda.\n"
                                       "Use o formulário ao lado para cadastrar o primeiro.")
            self.lbl_vazio.place(relx=0.5, rely=0.4, anchor="center")

        self.lbl_resumo.config(text=f"{len(produtos)} produto(s) na lista")
        self.lbl_total.config(text=f"Valor total em estoque: {moeda(valor_total)}")

    def selecionar(self, _evento=None):
        """Ao clicar numa linha da tabela, os dados vão para o formulário."""
        selecao = self.tabela.selection()
        if not selecao:
            return
        id_produto, nome, preco, quantidade, categoria = self.produtos[int(selecao[0])]

        self.id_selecionado = id_produto
        self.nome_selecionado = nome
        self.var_nome.set(nome)
        self.var_categoria.set(categoria or "")
        self.var_preco.set(f"{preco:.2f}".replace(".", ","))
        self.var_quantidade.set(str(quantidade))
        self.feedback("")
        self._modo_edicao(id_produto)

    # ------------------------------------------------------------------
    # Cadastro (Create)
    # ------------------------------------------------------------------
    def cadastrar(self):
        dados = self._ler_formulario()
        if dados is None:
            return
        try:
            cadastrar_produto(*dados)
        except sqlite3.Error as erro:
            self._erro_banco(erro)
            return

        self.limpar()
        self.atualizar_tabela()
        self.feedback("Produto cadastrado com sucesso!")

    # ------------------------------------------------------------------
    # Atualização (Update)
    # ------------------------------------------------------------------
    def atualizar(self):
        if self.id_selecionado is None:
            messagebox.showinfo("Selecione um produto",
                                "Clique em um produto da tabela para atualizá-lo.")
            return
        dados = self._ler_formulario()
        if dados is None:
            return
        try:
            encontrado = atualizar_produto(self.id_selecionado, *dados)
        except sqlite3.Error as erro:
            self._erro_banco(erro)
            return

        if not encontrado:
            messagebox.showerror("Produto não encontrado",
                                 "Esse produto não existe mais. A lista será atualizada.")
            self.limpar()
            self.atualizar_tabela()
            return

        self.limpar()
        self.atualizar_tabela()
        self.feedback("Produto atualizado com sucesso!")

    # ------------------------------------------------------------------
    # Exclusão (Delete)
    # ------------------------------------------------------------------
    def excluir(self):
        if self.id_selecionado is None:
            messagebox.showinfo("Selecione um produto",
                                "Clique em um produto da tabela para excluí-lo.")
            return

        confirmou = messagebox.askyesno(
            "Confirmar exclusão",
            f'Deseja realmente excluir "{self.nome_selecionado}"?\n'
            "Essa ação não pode ser desfeita.",
            icon="warning")
        if not confirmou:
            return

        try:
            removido = excluir_produto(self.id_selecionado)
        except sqlite3.Error as erro:
            self._erro_banco(erro)
            return

        if not removido:
            messagebox.showerror("Produto não encontrado", "Esse produto já foi excluído.")

        self.limpar()
        self.atualizar_tabela()
        if removido:
            self.feedback("Produto excluído com sucesso!")

    # ------------------------------------------------------------------
    # Auxiliares
    # ------------------------------------------------------------------
    def _ler_formulario(self):
        """Valida os campos. Devolve (nome, preco, quantidade, categoria) ou None se houver erro."""
        dados, erro = validar_produto(self.var_nome.get(), self.var_preco.get(),
                                      self.var_quantidade.get(), self.var_categoria.get())
        if erro:
            messagebox.showwarning("Confira os dados", erro)
            return None
        return dados

    def _salvar_com_enter(self):
        if self.id_selecionado is None:
            self.cadastrar()
        else:
            self.atualizar()

    def _erro_banco(self, erro):
        messagebox.showerror("Erro no banco de dados",
                             f"Não foi possível concluir a operação.\n\n{erro}")

    def limpar(self):
        """Esvazia o formulário e volta para o modo de cadastro."""
        self.var_nome.set("")
        self.var_categoria.set("")
        self.var_preco.set("")
        self.var_quantidade.set("")
        self.id_selecionado = None
        self.nome_selecionado = ""
        self.tabela.selection_remove(self.tabela.selection())
        self.feedback("")
        self._modo_cadastro()
        self.entrada_nome.focus_set()

    def _mostrar_sobre(self):
        messagebox.showinfo(
            "Sobre",
            "Verdurão do Zé - Gestão de Produtos\n\n"
            "Projeto CRUD da disciplina de Linguagem de Programação.\n"
            "Feito com Python, Tkinter e SQLite.")


def iniciar():
    App().mainloop()