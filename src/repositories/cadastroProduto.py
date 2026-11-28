from domain import Produto
from repositories import criarBancoDeDados
import sqlite3

class CadastroProduto:
    def __init__(self, produto: Produto, nome_banco:str):
        self.produto = produto
        self.nome_banco = nome_banco
        self.nome, self.preco = self.produto.retorna_atributos()

    def cadastrar_produto(self):
        # lembrar de ver o nome do banco
        conexao = sqlite3.connect(f'src/database/{self.nome_banco}.db')
        cursor = sqlite3.Cursor(conexao)
        cursor.execute(f'''INSERT INTO produtos (nome, preco) VALUES (
                        "{self.nome}", "{self.preco}"
                        )''')
        conexao.commit()





