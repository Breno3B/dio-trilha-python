import sqlite3
from pathlib import Path

ROOT_PATH = Path(__file__).parent

conexao = sqlite3.connect(ROOT_PATH / "meu_banco.db")

cursor = conexao.cursor()

cursor.row_factory = sqlite3.Row

# Wrong way (permite SQL injection)
# id_cliente = input("Informe o ID do cliente desejado: ")
# cursor.execute(f"SELECT * FROM clientes WHERE id = {id_cliente}")
# clientes = cursor.fetchall()
# for cliente in clientes:
#     print(dict(cliente))

# Right way (NÃO permite SQL injection)
id_cliente = input("Informe o ID do cliente desejado: ")
cursor.execute("SELECT * FROM clientes WHERE id = ?", (id_cliente,))
clientes = cursor.fetchall()
for cliente in clientes:
    print(dict(cliente))