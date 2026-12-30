import sqlite3
from pathlib import Path

ROOT_PATH = Path(__file__).parent

conexao = sqlite3.connect(ROOT_PATH / "meu_banco.db")

cursor = conexao.cursor()

cursor.row_factory = sqlite3.Row



def criar_tabela(conexao, cursor):
    cursor.execute(
        "CREATE TABLE if NOT EXISTS clientes (id INTEGER PRIMARY KEY AUTOINCREMENT, nome VARCHAR(100), email VARCHAR(150))"
    )
    conexao.commit()


lista_clientes = [
    ("Guilherme", "gui@gmail.com",),
    ("Maria", "maria@gmail.com",),
    ("José", "jose@gmail.com",),
]


def inserir_cliente(conexao, cursor, nome, email):
    data = ( nome, email,)
    cursor.execute("INSERT INTO clientes (nome, email) VALUES (?, ?)", data)
    conexao.commit()


def atualizar_cliente(conexao, cursor, id_cliente, novo_nome, novo_email):
    cursor.execute(
        "UPDATE clientes SET nome = ?, email = ? WHERE id = ?",
        (novo_nome, novo_email, id_cliente),
    )
    conexao.commit()


def remover_cliente(conexao, cursor, id_cliente):
    data = (id_cliente,)
    cursor.execute("DELETE FROM clientes WHERE id = ?", data)
    conexao.commit()


def inserir_varios_clientes(conexao, cursor, clientes):
    cursor.executemany("INSERT INTO clientes (nome, email) VALUES (?, ?)", clientes)
    conexao.commit()

def remover_todos_clientes(conexao, cursor):
    cursor.execute("DELETE FROM clientes")
    conexao.commit()

def recuperar_cliente(cursor, id):
    cursor.execute("SELECT * FROM clientes WHERE id = ?", (id,))
    return cursor.fetchone()

def recuperar_todos_clientes(cursor):
    cursor.execute("SELECT * FROM clientes ORDER BY nome")
    return cursor.fetchall()

criar_tabela(conexao, cursor)

# inserir_cliente(conexao, cursor, "Breno Rodrigues", "breno@gmail.com")

# atualizar_cliente(conexao, cursor, 10, "Breno", "brenorm@gmail.com")

# remover_cliente(conexao, cursor, 10)

# inserir_varios_clientes(conexao, cursor, lista_clientes)

# remover_todos_clientes(conexao, cursor)

cliente = recuperar_cliente(cursor, 11)
print(cliente["id"])

clientes = recuperar_todos_clientes(cursor)
print(clientes[0]["nome"])