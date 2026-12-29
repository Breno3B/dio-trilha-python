import sqlite3
from pathlib import Path

ROOT_PATH = Path(__file__).parent

conn = sqlite3.connect(ROOT_PATH / 'meu_banco.db')

cursor = conn.cursor()

cursor.execute("CREATE TABLE if NOT EXISTS clientes (id INTEGER PRIMARY KEY AUTOINCREMENT, nome VARCHAR(100), email VARCHAR(150))")

clientes = [
    ("Guilherme", "gui@gmail.com"),
    ("Maria", "maria@gmail.com"),
    ("José", "jose@gmail.com")
]

for cliente in clientes:
    cursor.execute("INSERT INTO clientes (nome, email) VALUES (?, ?)", cliente)

conn.commit()
