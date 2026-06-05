import sqlite3

class BancoDeDados:
    def __init__(self):
        self.nome_banco = 'adrenaline.db'
        self.conexao = None
        self.cursor = None
        self.conectar()
        self.criar_tabela()
        self.inserir_produtos_exemplo()

    def conectar(self):
        try:
            self.conexao = sqlite3.connect(self.nome_banco)
            self.cursor = self.conexao.cursor()
        except Exception as e:
            print(f"Erro ao conectar: {e}")

    def criar_tabela(self):
        try:
            sql = """
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                preco REAL NOT NULL,
                quantidade INTEGER NOT NULL,
                descricao TEXT
            )
            """
            self.cursor.execute(sql)
            self.conexao.commit()
        except Exception as e:
            print(f"Erro criar tabela: {e}")

    def inserir_produtos_exemplo(self):
        """Insere produtos de academia se a tabela estiver vazia"""
        self.cursor.execute("SELECT COUNT(*) FROM produtos")
        count = self.cursor.fetchone()[0]
        
        if count == 0:
            exemplos = [
                ("Whey Protein 900g", 129.90, 15, "Chocolate - 24g proteína"),
                ("Creatina 300g", 89.90, 20, "Monohidratada - sem sabor"),
                ("Barra de Proteína", 7.50, 50, "Cookies & Cream - 15g proteína"),
                ("Pré-Treino 300g", 99.90, 10, "Tropical - 300mg cafeína"),
                ("Caneleira 2kg", 45.90, 8, "Par - ajustável"),
                ("Garrafa 2L", 35.90, 25, "Azul marinho - com marcador"),
                ("BCAA 120 caps", 49.90, 12, "2:1:1 - zero açúcar"),
                ("Luva de academia", 59.90, 7, "Tamanho M - preta"),
                ("Pasta de amendoim", 24.90, 30, "Integral - 500g"),
                ("Shaker", 19.90, 40, "500ml - rosa")
            ]
            for nome, preco, qtd, desc in exemplos:
                self.inserir_produto(nome, preco, qtd, desc)
            print("✅ Produtos Adrenaline carregados!")

    def inserir_produto(self, nome, preco, quantidade, descricao=""):
        try:
            sql = "INSERT INTO produtos (nome, preco, quantidade, descricao) VALUES (?, ?, ?, ?)"
            self.cursor.execute(sql, (nome, preco, quantidade, descricao))
            self.conexao.commit()
            return self.cursor.lastrowid
        except Exception as e:
            print(f"Erro inserir: {e}")
            return None

    def listar_todos(self):
        try:
            self.cursor.execute("SELECT * FROM produtos")
            return self.cursor.fetchall()
        except Exception as e:
            print(f"Erro listar: {e}")
            return []

    def buscar_por_id(self, id_produto):
        try:
            self.cursor.execute("SELECT * FROM produtos WHERE id = ?", (id_produto,))
            return self.cursor.fetchone()
        except Exception as e:
            print(f"Erro busca ID: {e}")
            return None

    def buscar_por_nome(self, nome):
        try:
            self.cursor.execute("SELECT * FROM produtos WHERE nome LIKE ?", (f"%{nome}%",))
            return self.cursor.fetchall()
        except Exception as e:
            print(f"Erro busca nome: {e}")
            return []

    def fechar(self):
        if self.conexao:
            self.conexao.close()