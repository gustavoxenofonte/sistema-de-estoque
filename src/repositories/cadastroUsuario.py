from domain import Usuario
from repositories import criarBancoDeDados
import sqlite3

class CadastroUsuario:
    def __init__(self, usuario: Usuario):
        self.usuario = usuario
        self.username, self.email, self.hash = self.usuario.retorna_atributos() 

    def cadastrar_usuario(self):
        # lembrar de ver o nome do banco
        conexao = sqlite3.connect('src/database/banco.db')
        cursor = sqlite3.Cursor(conexao)

        cursor.execute(f'''INSERT INTO usuarios (username, email, hash) VALUES (
                        "{self.username}",
                        "{self.email}",
                        "{self.hash}"
                        )''')

        conexao.commit()