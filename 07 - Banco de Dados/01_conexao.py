import sqlite3
from pathlib import Path

ROOT_PATH = Path(__file__).parent

conexao = sqlite3.connect(ROOT_PATH / "meu_banco.db")

cursor = conexao.cursor()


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
    for cliente in clientes:
        cursor.execute("INSERT INTO clientes (nome, email) VALUES (?, ?)", cliente)
    conexao.commit()


# criar_tabela(conexao, cursor)

# inserir_cliente(conexao, cursor)

# atualizar_cliente(conexao, cursor, 1, "Breno", "breno@gmail.com")

# remover_cliente(conexao, cursor, 1)

inserir_varios_clientes(conexao, cursor, lista_clientes)
