import sqlite3

# Passa o nome do banco e também a tabela que você deseja buscar

def ler_banco(nome, tabela):
    conexao = sqlite3.connect(f'src/database/{nome}.db')
    cursor = sqlite3.Cursor(conexao)
    conexao.row_factory = sqlite3.Row

    try:
        cursor = conexao.execute(f'''SELECT * FROM {tabela}''')
        linhas = cursor.fetchall()

    except sqlite3.OperationalError:
        linhas = {}

    conexao.close()

    return linhas