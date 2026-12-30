import sqlite3
from pathlib import Path

ROOT_PATH = Path(__file__).parent

conexao = sqlite3.connect(ROOT_PATH / "meu_banco.db")

cursor = conexao.cursor()

cursor.row_factory = sqlite3.Row

try:
    cursor.execute("INSERT INTO clientes (nome, email) VALUES (?,?)", ("Teste 1", "teste1@gmail.com"))
    cursor.execute("INSERT INTO clientes (id, nome, email) VALUES (?,?,?)", (11, "Teste 1", "teste1@gmail.com"))
    cursor.execute("DELETE FROM clientes WHERE id = (?)", (11,))
    conexao.commit()
except Exception as e:
    print(f"Ocorreu um erro: {e}")
    conexao.rollback()